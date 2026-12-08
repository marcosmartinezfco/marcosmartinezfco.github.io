import shutil
import uuid
from pathlib import Path

import numpy as np
from video_style import PAUSE, WORDS_PER_SECOND, line_seconds, off_palette, voiced_seconds
from voice_track import clip_key, load_settings, write_wav


def test_line_never_shorter_than_reading_minimum() -> None:
    line = " ".join(["word"] * 40)
    assert line_seconds(line) >= 40 / WORDS_PER_SECOND + PAUSE


def test_pauses_add_time() -> None:
    assert line_seconds("one, two, three") > line_seconds("one two three")


def test_line_seconds_are_whole_frames() -> None:
    assert (line_seconds("A short line.") * 60) % 1 == 0


def test_palette_colours_pass() -> None:
    assert off_palette('Text("x", color=PEACH); Dot(color="#FFB98A")') == []


def test_off_palette_names_hex_and_manim_colours() -> None:
    assert off_palette('Dot(color="#123456"); Text("y", color=YELLOW_C); Line(color=BLUE)') == [
        "#123456",
        "BLUE",
        "YELLOW_C",
    ]


def test_voiced_lines_take_their_clip_length(tmp_path: Path) -> None:
    course = f"course-{uuid.uuid4().hex}"
    lesson = tmp_path / course / "lesson"
    lesson.mkdir(parents=True)
    cache = Path("/tmp") / course / "lesson" / "clips"  # noqa: S108 -- where voice.py caches clips
    cache.mkdir(parents=True)
    settings = load_settings()
    lines = ["A voiced line.", "A line with no clip yet."]
    write_wav(
        cache / f"{clip_key(lines[0], settings.seed + 1, settings)}.wav", np.zeros(36_000, np.float32), 24_000
    )
    try:
        assert voiced_seconds(lesson, lines) == [1.5, None]
    finally:
        shutil.rmtree(cache.parent.parent)
