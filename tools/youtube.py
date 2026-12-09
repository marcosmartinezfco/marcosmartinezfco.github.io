"""Upload voiced lesson videos to YouTube, unlisted, one playlist per course (`youtube-upload` spec).

    uv run python tools/youtube.py login                                       # once per Mac
    uv run python tools/youtube.py upload courses/quant-interviews/probability ...

Credentials live only in the login Keychain. `courses/<course>/videos.yaml` records what is done,
so a rerun after the daily quota only does what is left. A finished lesson gets `youtube` and
`duration` in its `lesson.yaml`, and its media folder in `/tmp` is deleted. A new voiced take of a
finished lesson replaces its video: the old one is deleted once the new one is complete. So is the
video of a lesson listed under `moved` in `course.yaml`, once its target's video is complete.
"""

import getpass
import shutil
import subprocess
import sys
import time
from collections.abc import Callable, Sequence
from pathlib import Path
from typing import Any

import yaml
from googleapiclient.errors import HttpError

from voice import media_dir, video_seconds

SITE = "https://marcosmartinezfco.xyz"
CLIENT_ID, CLIENT_SECRET = "youtube-oauth-client-id", "youtube-oauth-client-secret"
REFRESH_TOKEN = "youtube-oauth-refresh-token"  # noqa: S105 - a Keychain item name, not a secret
TOKEN_URI = "https://oauth2.googleapis.com/token"  # noqa: S105 - Google's public endpoint
SCOPES = ["https://www.googleapis.com/auth/youtube.force-ssl"]  # upload, playlists and captions
PRIVACY = "unlisted"  # plays on the site, off the channel and search; Marcos makes it public
EDUCATION = "27"  # YouTube's category id for Education
NOTE = "The narration is AI-generated from my own script, in a voice I designed."
QUOTA = ("quotaExceeded", "uploadLimitExceeded", "dailyLimitExceeded")
PASSING = {409, 500, 502, 503, 504}  # YouTube errors that go away on their own
WAIT = 30  # seconds before trying a passing error again
GONE = 404  # a video deleted already, by hand or by an earlier run
# YouTube refuses < and > in descriptions; the full-width signs read the same
ANGLES = str.maketrans({"<": "\N{FULLWIDTH LESS-THAN SIGN}", ">": "\N{FULLWIDTH GREATER-THAN SIGN}"})

Media = Callable[[Path], Any]


class UploadError(Exception):
    """The tool cannot go on; the message says why."""


class QuotaExceededError(Exception):
    """A YouTube daily limit is spent; the message is the reason YouTube gave."""


def keychain(item: str) -> str:
    found = subprocess.run(  # noqa: S603 - fixed command
        ["/usr/bin/security", "find-generic-password", "-s", item, "-w"],
        capture_output=True,
        text=True,
        check=False,
    )
    if found.returncode:
        raise UploadError(f"Keychain item {item} is missing")
    return found.stdout.strip()


def run(request: Any, tries: int = 4) -> dict[str, Any]:
    """Execute one API request, retrying passing errors; a spent quota becomes QuotaExceededError."""
    for attempt in range(tries):
        try:
            result: dict[str, Any] = request.execute()
        except HttpError as e:
            reason = next((word for word in QUOTA if word in str(e.content)), None)
            if reason:
                raise QuotaExceededError(reason) from e
            if e.resp.status not in PASSING or attempt == tries - 1:
                raise
            time.sleep(WAIT * (attempt + 1))
        else:
            return result
    raise AssertionError("unreachable")


def minutes(seconds: float) -> str:
    whole = round(seconds)
    return f"{whole // 60}:{whole % 60:02d}"


def set_video(lesson_dir: Path, video: str, duration: str) -> None:
    """Write `youtube` and `duration` into `lesson.yaml`, keeping the rest of the file as it is."""
    path = lesson_dir / "lesson.yaml"
    kept = [line for line in path.read_text().splitlines() if not line.startswith(("youtube:", "duration:"))]
    path.write_text("\n".join([*kept, f"youtube: {video}", f"duration: '{duration}'"]) + "\n")


class Course:
    """One course's videos: its study order, playlist and record file."""

    def __init__(self, api: Any, folder: Path, media: Media) -> None:
        self.api, self.folder, self.media = api, folder, media
        meta = yaml.safe_load((folder / "course.yaml").read_text())
        self.title: str = meta["title"]
        self.moved: dict[str, str] = meta.get("moved") or {}
        self.order: list[str] = [lesson for part in meta["parts"] for lesson in part["lessons"]]
        path = folder / "videos.yaml"
        record = yaml.safe_load(path.read_text()) if path.exists() else {}
        self.record: dict[str, Any] = {
            "playlist": record.get("playlist"),
            "lessons": record.get("lessons") or {},
        }

    def save(self) -> None:
        (self.folder / "videos.yaml").write_text(
            yaml.safe_dump(self.record, sort_keys=False, allow_unicode=True)
        )

    def body(self, lesson: str) -> dict[str, Any]:
        meta = yaml.safe_load((self.folder / lesson / "lesson.yaml").read_text())
        page = f"{SITE}/courses/{self.folder.name}/{lesson}/"
        step = self.order.index(lesson) + 1
        description = f"{meta['summary']}\n\nLesson, demos and notebook: {page}\n\n{NOTE}"
        return {
            "snippet": {
                "title": f"{self.title} {step:02d} · {meta['title']}",
                "description": description.translate(ANGLES),
                "categoryId": EDUCATION,
                "defaultLanguage": "en",
                "defaultAudioLanguage": "en",
            },
            "status": {
                "privacyStatus": PRIVACY,
                "embeddable": True,  # the lesson page plays it
                "selfDeclaredMadeForKids": False,
                "containsSyntheticMedia": True,
            },
        }

    def playlist(self) -> str:
        if not self.record["playlist"]:
            body = {
                "snippet": {"title": self.title, "description": NOTE},
                "status": {"privacyStatus": PRIVACY},
            }
            self.record["playlist"] = run(self.api.playlists().insert(part="snippet,status", body=body))["id"]
            self.save()
        return str(self.record["playlist"])

    def items(self, video: str | None = None) -> list[dict[str, Any]]:
        """The playlist's items as YouTube has them, in order; only one video's if `video` is given."""
        query: dict[str, Any] = {"part": "snippet", "playlistId": self.playlist(), "maxResults": 50}
        if video:
            query["videoId"] = video
        found: list[dict[str, Any]] = []
        while True:
            page = run(self.api.playlistItems().list(**query))
            found += page["items"]
            if "nextPageToken" not in page:
                return found
            query["pageToken"] = page["nextPageToken"]

    def position(self, lesson: str) -> int:
        """Where the lesson goes in the playlist: after the items of earlier steps."""
        earlier = set(self.order[: self.order.index(lesson)])
        owner = {
            video: name
            for name, entry in self.record["lessons"].items()
            for video in (entry.get("video"), entry.get("replaces"))
            if video
        }
        return sum(owner.get(item["snippet"]["resourceId"]["videoId"]) in earlier for item in self.items())

    def remove(self, video: str) -> None:
        """Take a replaced video out of the playlist and delete it; one already gone counts as deleted."""
        try:
            for item in self.items(video):
                run(self.api.playlistItems().delete(id=item["id"]))
            run(self.api.videos().delete(id=video))
        except HttpError as e:
            if e.resp.status != GONE:
                raise

    def finish(self, lesson: str) -> None:
        """Do whatever is left for one lesson: video, playlist entry, captions; then update and clean."""
        entry = self.record["lessons"].setdefault(lesson, {})
        media = media_dir(self.folder / lesson)
        if "video" not in entry:
            video = self.api.videos().insert(
                part="snippet,status", body=self.body(lesson), media_body=self.media(media / "voiced.mp4")
            )
            entry["video"] = run(video)["id"]
            entry["duration"] = minutes(video_seconds(media / "voiced.mp4"))
            self.save()
        if not entry.get("playlist"):
            resource = {"kind": "youtube#video", "videoId": entry["video"]}
            snippet = {
                "playlistId": self.playlist(),
                "resourceId": resource,
                "position": self.position(lesson),
            }
            run(self.api.playlistItems().insert(part="snippet", body={"snippet": snippet}))
            entry["playlist"] = True
            self.save()
        if not entry.get("captions"):
            snippet = {"videoId": entry["video"], "language": "en", "name": "English"}
            captions = self.api.captions().insert(
                part="snippet", body={"snippet": snippet}, media_body=self.media(media / "voiced.srt")
            )
            run(captions)
            entry["captions"] = True
            self.save()
        set_video(self.folder / lesson, entry["video"], entry["duration"])
        if "replaces" in entry:  # the new version is fully up: the old one goes
            self.remove(entry["replaces"])
            del entry["replaces"]
            self.save()
        shutil.rmtree(media, ignore_errors=True)

    def start_replacing(self, lesson: str) -> None:
        """A new voiced take of a finished lesson: upload it afresh, remembering the old video to delete."""
        old = self.record["lessons"][lesson]
        self.record["lessons"][lesson] = {"replaces": old["video"]}
        self.save()

    def retire_moved(self) -> None:
        """Delete the video of each moved lesson whose target's video is fully up; then drop its record."""
        for old, target in self.moved.items():
            new = self.record["lessons"].get(target, {})
            if old in self.record["lessons"] and new.get("captions") and "replaces" not in new:
                entry = self.record["lessons"][old]
                for video in filter(None, (entry.get("video"), entry.get("replaces"))):
                    self.remove(video)
                del self.record["lessons"][old]
                self.save()


def upload(api: Any, lesson_dirs: Sequence[Path], media: Media) -> str:
    """Finish each lesson in study order; stop cleanly at the daily quota. Returns what happened."""
    course = Course(api, lesson_dirs[0].resolve().parent, media)
    done, missing = [], []
    for lesson in sorted((d.name for d in lesson_dirs), key=course.order.index):
        entry = course.record["lessons"].get(lesson, {})
        voiced = (media_dir(course.folder / lesson) / "voiced.mp4").is_file()
        if "video" not in entry and not voiced:
            missing.append(lesson)
            continue
        if voiced and entry.get("captions") and "replaces" not in entry:  # a new take of a finished lesson
            course.start_replacing(lesson)
        try:
            course.finish(lesson)
        except QuotaExceededError as e:
            course.save()
            spent = f"YouTube's daily limit ({e}) is spent at {lesson}: run again tomorrow"
            return f"{spent}. Done: {', '.join(done) or 'none'}"
        done.append(lesson)
    try:
        course.retire_moved()
    except QuotaExceededError as e:
        course.save()
        return f"YouTube's daily limit ({e}) is spent while deleting moved videos: run again tomorrow"
    note = f"; not voiced yet: {', '.join(missing)}" if missing else ""
    return f"uploaded: {', '.join(done) or 'none'}{note}"


def credentials(login: bool) -> Any:
    """Refresh with the Keychain token; on `login`, ask in the browser and store the new token."""
    from google.oauth2.credentials import Credentials  # noqa: PLC0415 - only when talking to YouTube
    from google_auth_oauthlib.flow import InstalledAppFlow  # noqa: PLC0415

    client = {"client_id": keychain(CLIENT_ID), "client_secret": keychain(CLIENT_SECRET)}
    if login:
        config = {
            "installed": {
                **client,
                "auth_uri": "https://accounts.google.com/o/oauth2/auth",
                "token_uri": TOKEN_URI,
            }
        }
        creds = InstalledAppFlow.from_client_config(config, SCOPES).run_local_server(port=0, prompt="consent")
        store = [
            "/usr/bin/security",
            "add-generic-password",
            "-U",
            "-a",
            getpass.getuser(),
            "-s",
            REFRESH_TOKEN,
        ]
        subprocess.run([*store, "-w", creds.refresh_token], check=True)  # noqa: S603 - fixed command
        return creds
    return Credentials(
        None, refresh_token=keychain(REFRESH_TOKEN), token_uri=TOKEN_URI, scopes=SCOPES, **client
    )


def main(argv: Sequence[str]) -> int:
    from googleapiclient.discovery import build  # noqa: PLC0415 - only when talking to YouTube
    from googleapiclient.http import MediaFileUpload  # noqa: PLC0415

    step, *lessons = argv
    try:
        api = build("youtube", "v3", credentials=credentials(login=step == "login"))
    except UploadError as e:
        sys.stderr.write(f"{e}\n")
        return 1
    if step == "login":
        sys.stdout.write(f"refresh token saved in the Keychain as {REFRESH_TOKEN}\n")
        return 0
    media: Media = lambda path: MediaFileUpload(str(path), resumable=path.suffix == ".mp4")  # noqa: E731
    sys.stdout.write(upload(api, [Path(lesson) for lesson in lessons], media) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
