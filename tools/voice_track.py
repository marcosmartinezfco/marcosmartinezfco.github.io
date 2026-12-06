"""The voice track logic of the `voice-track` spec, testable without the model or the video.

Subtitles come from the `.srt` Manim writes; every line of a lesson's `script.md` under a `##`
heading is one subtitle and one clip. Each clip starts at its subtitle's start time and must end
before the next subtitle starts. Clips are cached as 16-bit mono wav files keyed by everything that
changes their sound. Ported from Derivada's `lessons/voice.py`.
"""

import hashlib
import json
import os
import re
import wave
from collections.abc import Sequence
from dataclasses import dataclass
from pathlib import Path

import numpy as np
import yaml
from numpy.typing import NDArray

type Audio = NDArray[np.float32]

REPO_ROOT = Path(__file__).resolve().parent.parent
SETTINGS_PATH = REPO_ROOT / "voice" / "settings.yaml"
TIMESTAMP = re.compile(r"(\d+):(\d\d):(\d\d)[,.](\d{1,3})")
PCM_MAX = 32767
PCM_BYTES = 2  # 16-bit samples


class VoiceError(Exception):
    """Settings, reference clip or a subtitle/script mismatch."""


@dataclass(frozen=True)
class Line:
    """One subtitle; times in seconds, `index` from 1."""

    index: int
    start: float
    end: float
    text: str


@dataclass(frozen=True)
class Overflow:
    """A clip longer than its slot."""

    line: int
    text: str
    clip_s: float
    slot_s: float

    @property
    def over_s(self) -> float:
        return self.clip_s - self.slot_s


@dataclass(frozen=True)
class VoiceSettings:
    language: str
    model: str
    revision: str
    reference_audio: Path
    reference_text: str
    seed: int


def _seconds(stamp: str) -> float:
    match = TIMESTAMP.fullmatch(stamp.strip())
    if match is None:
        raise ValueError(f"not a subtitle time: {stamp!r}")
    hours, minutes, secs, millis = match.groups()
    return int(hours) * 3600 + int(minutes) * 60 + int(secs) + int(millis.ljust(3, "0")) / 1000


def parse_srt(path: Path) -> list[Line]:
    """One `Line` per cue; a cue's wrapped text is joined with spaces."""
    text = path.read_text(encoding="utf-8-sig").replace("\r\n", "\n")
    lines: list[Line] = []
    for block in re.split(r"\n\s*\n", text.strip()):
        rows = [row.strip() for row in block.split("\n") if row.strip()]
        if rows and "-->" not in rows[0]:
            rows = rows[1:]  # the cue number
        if not rows or "-->" not in rows[0]:
            raise ValueError(f"{path}: cue without a time line: {block!r}")
        start, end = rows[0].split("-->")
        lines.append(Line(len(lines) + 1, _seconds(start), _seconds(end), " ".join(rows[1:])))
    return lines


def script_lines(lesson_dir: Path) -> list[str]:
    """The narration of `script.md`: every non-blank line under a `##` heading, in order."""
    lines: list[str] = []
    spoken = False
    for raw in (lesson_dir / "script.md").read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if line.startswith("#"):
            spoken = line.startswith("## ")
        elif line and spoken:
            lines.append(line)
    return lines


def check_text(lesson: str, cues: Sequence[Line], expected: Sequence[str]) -> None:
    """The subtitles must be the script, line for line, up to whitespace."""
    if len(cues) != len(expected):
        raise VoiceError(
            f"{lesson}: the subtitles have {len(cues)} lines but script.md has {len(expected)}: "
            "render the lesson again"
        )
    for cue, line in zip(cues, expected, strict=True):
        if cue.text.split() != line.split():
            raise VoiceError(f"{lesson}: line {cue.index} differs from script.md: render the lesson again")


def check_fit(lines: Sequence[Line], clip_seconds: Sequence[float], video_seconds: float) -> list[Overflow]:
    """Every clip that does not end before the next line starts (or the video ends)."""
    ends = [line.start for line in lines[1:]] + [video_seconds]
    return [
        Overflow(line.index, line.text, clip_s, end - line.start)
        for line, clip_s, end in zip(lines, clip_seconds, ends, strict=True)
        if clip_s > end - line.start
    ]


def assemble_track(
    lines: Sequence[Line], clips: Sequence[Audio], sample_rate: int, video_seconds: float
) -> Audio:
    """A mono track of exactly the video's length, each clip at its line's start."""
    track = np.zeros(round(video_seconds * sample_rate), dtype=np.float32)
    for line, clip in zip(lines, clips, strict=True):
        begin = round(line.start * sample_rate)
        if begin + len(clip) > len(track):
            raise ValueError(f"line {line.index} runs past the end of the video")
        track[begin : begin + len(clip)] += clip
    return track


def _field(data: object, name: str) -> object:
    if not isinstance(data, dict) or data.get(name) is None or data.get(name) == "":
        raise VoiceError(f"voice settings: missing field `{name}`")
    return data[name]


def load_settings(path: Path = SETTINGS_PATH) -> VoiceSettings:
    """The locked voice from `voice/settings.yaml`; `VoiceError` names what is missing."""
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    clone = _field(data, "clone")
    audio = REPO_ROOT / str(_field(clone, "reference_audio"))
    text = REPO_ROOT / str(_field(clone, "reference_text"))
    if not audio.is_file() or not text.is_file():
        raise VoiceError(f"the reference clip {audio} and its text {text} must both exist")
    return VoiceSettings(
        language=str(_field(data, "language")),
        model=str(_field(clone, "model")),
        revision=str(_field(clone, "revision")),
        reference_audio=audio,
        reference_text=text.read_text(encoding="utf-8").strip(),
        seed=int(str(_field(clone, "seed"))),
    )


def clip_key(text: str, seed: int, settings: VoiceSettings) -> str:
    """Cache key: everything that changes the sound of a clip."""
    payload = json.dumps(
        {
            "text": text,
            "seed": seed,
            "model": settings.model,
            "revision": settings.revision,
            "reference": hashlib.sha256(settings.reference_audio.read_bytes()).hexdigest(),
            "reference_text": settings.reference_text,
            "language": settings.language,
        },
        sort_keys=True,
    )
    return hashlib.sha256(payload.encode()).hexdigest()[:16]


def write_wav(path: Path, audio: Audio, sample_rate: int) -> None:
    """16-bit PCM mono, written to a temporary file and then renamed."""
    path.parent.mkdir(parents=True, exist_ok=True)
    pcm = (np.clip(audio, -1.0, 1.0) * PCM_MAX).round().astype("<i2")
    temp = path.with_name(f".{path.name}.{os.getpid()}.tmp")
    with wave.open(str(temp), "wb") as wav:
        wav.setnchannels(1)
        wav.setsampwidth(PCM_BYTES)
        wav.setframerate(sample_rate)
        wav.writeframes(pcm.tobytes())
    temp.replace(path)


def read_wav(path: Path) -> tuple[Audio, int]:
    """A clip and its sample rate; `ValueError` if it is not whole 16-bit mono PCM."""
    with wave.open(str(path), "rb") as wav:
        rate, frames = wav.getframerate(), wav.getnframes()
        if frames <= 0 or wav.getsampwidth() != PCM_BYTES or wav.getnchannels() != 1:
            raise ValueError(f"{path}: not a 16-bit mono clip")
        raw = wav.readframes(frames)
    return (np.frombuffer(raw, dtype="<i2") / PCM_MAX).astype(np.float32), rate
