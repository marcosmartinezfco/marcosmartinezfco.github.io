"""Uploading lesson videos (spec `youtube-upload`), with the YouTube API and the Keychain faked."""

import subprocess
from pathlib import Path
from typing import Any

import pytest
import yaml
import youtube
from googleapiclient.errors import HttpError
from httplib2 import Response

import voice

LESSONS = ["probability", "counting"]
COURSE = {"title": "Quant interviews", "parts": [{"title": "Part 1", "lessons": LESSONS}]}


class Call:
    def __init__(self, result: dict[str, Any], error: Exception | None = None) -> None:
        self.result, self.error = result, error

    def execute(self) -> dict[str, Any]:
        if self.error:
            raise self.error
        return self.result


class Resource:
    """One API resource: records each insert and answers with an id, or with the error it is given."""

    def __init__(self, prefix: str) -> None:
        self.prefix = prefix
        self.bodies: list[dict[str, Any]] = []
        self.error: Exception | None = None
        self.deleted: list[str] = []

    def insert(self, part: str, body: dict[str, Any], media_body: Any = None) -> Call:  # noqa: ARG002
        self.bodies.append(body)
        return Call({"id": f"{self.prefix}{len(self.bodies):08d}"}, self.error)

    def delete(self, id: str) -> Call:  # noqa: A002 - the API's name
        self.deleted.append(id)
        return Call({})


class FakeYouTube:
    def __init__(self) -> None:
        self.video, self.playlist = Resource("vid"), Resource("PL")
        self.item, self.caption = Resource("item"), Resource("cap")

    def videos(self) -> Resource:
        return self.video

    def playlists(self) -> Resource:
        return self.playlist

    def playlistItems(self) -> Resource:  # noqa: N802 - the API's name
        return self.item

    def captions(self) -> Resource:
        return self.caption


def quota() -> HttpError:
    return HttpError(Response({"status": 403}), b'{"error": {"errors": [{"reason": "quotaExceeded"}]}}')


@pytest.fixture
def course(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    folder = tmp_path / "courses/quant-interviews"
    for lesson in LESSONS:
        (folder / lesson).mkdir(parents=True)
        meta = f"title: {lesson.title()}\nsummary: All about {lesson}.\nkind: lesson\nstatus: published\n"
        (folder / lesson / "lesson.yaml").write_text(meta)
    (folder / "course.yaml").write_text(yaml.safe_dump(COURSE))
    monkeypatch.setattr(voice, "MEDIA_ROOT", tmp_path / "media")
    monkeypatch.setattr(youtube, "video_seconds", lambda _: 217.9)
    return folder


def voiced(course: Path, lesson: str) -> Path:
    media = voice.media_dir(course / lesson)
    media.mkdir(parents=True)
    (media / "voiced.mp4").write_bytes(b"mp4")
    (media / "voiced.srt").write_text("1\n00:00:00,000 --> 00:00:01,000\nHi.\n")
    return media


def upload(api: FakeYouTube, course: Path, *lessons: str) -> str:
    return youtube.upload(api, [course / lesson for lesson in lessons], media=lambda path: path)


def test_video_is_unlisted_and_links_the_page(course: Path) -> None:
    voiced(course, "counting")
    api = FakeYouTube()
    upload(api, course, "counting")
    body = api.video.bodies[0]
    assert body["snippet"]["title"] == "Quant interviews 02 · Counting"
    assert body["snippet"]["categoryId"] == youtube.EDUCATION
    assert (
        "https://marcosmartinezfco.xyz/courses/quant-interviews/counting/" in body["snippet"]["description"]
    )
    assert youtube.NOTE in body["snippet"]["description"]
    assert body["status"]["privacyStatus"] == "unlisted"
    assert body["status"]["containsSyntheticMedia"] is True
    assert body["status"]["embeddable"] is True
    assert api.caption.bodies[0]["snippet"]["language"] == "en"


def test_playlist_keeps_study_order(course: Path) -> None:
    voiced(course, "counting")
    voiced(course, "probability")
    api = FakeYouTube()
    upload(api, course, "counting")
    upload(api, course, "probability")
    assert [b["snippet"]["position"] for b in api.item.bodies] == [0, 0]  # step 1 goes in front
    assert len(api.playlist.bodies) == 1


def test_quota_stop_saves_the_record(course: Path) -> None:
    media = voiced(course, "probability")
    api = FakeYouTube()
    api.caption.error = quota()
    assert "tomorrow" in upload(api, course, "probability")
    record = yaml.safe_load((course / "videos.yaml").read_text())
    assert record["lessons"]["probability"]["video"] == "vid00000001"
    assert "captions" not in record["lessons"]["probability"]
    assert media.exists()


def test_rerun_only_does_what_is_left(course: Path) -> None:
    voiced(course, "probability")
    api = FakeYouTube()
    api.caption.error = quota()
    upload(api, course, "probability")
    api.caption.error = None
    upload(api, course, "probability")
    assert (len(api.video.bodies), len(api.item.bodies), len(api.caption.bodies)) == (1, 1, 2)


def test_finished_lesson_gets_its_video_and_media_go(course: Path) -> None:
    media = voiced(course, "probability")
    upload(FakeYouTube(), course, "probability")
    meta = yaml.safe_load((course / "probability/lesson.yaml").read_text())
    assert (meta["youtube"], meta["duration"]) == ("vid00000001", "3:38")
    assert meta["summary"] == "All about probability."
    assert not media.exists()


def test_not_voiced_lesson_is_named(course: Path) -> None:
    assert "counting" in upload(FakeYouTube(), course, "counting")


def test_missing_keychain_item_is_named(monkeypatch: pytest.MonkeyPatch) -> None:
    missing = subprocess.CompletedProcess([], 44, "", "")
    monkeypatch.setattr(youtube.subprocess, "run", lambda *_, **__: missing)
    with pytest.raises(youtube.UploadError, match="youtube-oauth-client-id"):
        youtube.keychain("youtube-oauth-client-id")


def test_passing_error_is_retried(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(youtube, "WAIT", 0)
    calls = iter([HttpError(Response({"status": 503}), b"busy"), None])

    class Flaky:
        def execute(self) -> dict[str, Any]:
            error = next(calls)
            if error:
                raise error
            return {"id": "ok"}

    assert youtube.run(Flaky()) == {"id": "ok"}


def test_new_take_replaces_the_old_video(course: Path) -> None:
    voiced(course, "probability")
    voiced(course, "counting")
    api = FakeYouTube()
    upload(api, course, "probability", "counting")
    media = voiced(course, "probability")
    upload(api, course, "probability")
    record = yaml.safe_load((course / "videos.yaml").read_text())
    assert record["lessons"]["probability"]["video"] == "vid00000003"
    assert "replaces" not in record["lessons"]["probability"]
    assert api.video.deleted == ["vid00000001"]
    assert api.item.bodies[-1]["snippet"]["position"] == 0  # back in front of step 2
    assert yaml.safe_load((course / "probability/lesson.yaml").read_text())["youtube"] == "vid00000003"
    assert not media.exists()


def test_old_video_kept_until_the_new_one_is_complete(course: Path) -> None:
    voiced(course, "probability")
    api = FakeYouTube()
    upload(api, course, "probability")
    voiced(course, "probability")
    api.caption.error = quota()
    upload(api, course, "probability")
    assert api.video.deleted == []
    record = yaml.safe_load((course / "videos.yaml").read_text())
    assert record["lessons"]["probability"]["replaces"] == "vid00000001"
