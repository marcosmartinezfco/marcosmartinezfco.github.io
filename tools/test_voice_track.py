from pathlib import Path

import numpy as np
import pytest
from voice_track import (
    Line,
    VoiceError,
    assemble_track,
    check_fit,
    check_text,
    clip_key,
    load_settings,
    parse_srt,
    read_wav,
    script_lines,
    write_wav,
)

SRT = """1
00:00:00,000 --> 00:00:02,500
First line.

2
00:00:02,500 --> 00:00:05,000
Second line,
wrapped.
"""


def test_parse_srt_joins_wrapped_text(tmp_path: Path) -> None:
    srt = tmp_path / "scene.srt"
    srt.write_text(SRT)
    assert parse_srt(srt) == [
        Line(1, 0.0, 2.5, "First line."),
        Line(2, 2.5, 5.0, "Second line, wrapped."),
    ]


def test_script_lines_reads_only_lines_under_sections(tmp_path: Path) -> None:
    (tmp_path / "script.md").write_text(
        "# Title\n\nA note that is not spoken.\n\n## 1. The question\n\nOne.\nTwo.\n\n## 2. Next\n\nThree.\n"
    )
    assert script_lines(tmp_path) == ["One.", "Two.", "Three."]


def test_check_text_names_the_line_that_differs() -> None:
    cues = [Line(1, 0, 1, "One."), Line(2, 1, 2, "Two!")]
    with pytest.raises(VoiceError, match="line 2 differs"):
        check_text("demo", cues, ["One.", "Two."])


def test_check_text_counts_lines() -> None:
    with pytest.raises(VoiceError, match=r"1 lines but script\.md has 2"):
        check_text("demo", [Line(1, 0, 1, "One.")], ["One.", "Two."])


def test_check_fit_reports_overflowing_clip() -> None:
    lines = [Line(1, 0.0, 2.0, "a"), Line(2, 2.0, 4.0, "b")]
    overflows = check_fit(lines, [1.5, 2.5], video_seconds=4.0)
    assert [(o.line, round(o.over_s, 2)) for o in overflows] == [(2, 0.5)]


def test_check_fit_uses_next_start_as_slot_end() -> None:
    lines = [Line(1, 0.0, 1.0, "a"), Line(2, 3.0, 4.0, "b")]
    assert check_fit(lines, [2.9, 1.0], video_seconds=4.0) == []


def test_assemble_track_places_clips_at_line_starts() -> None:
    lines = [Line(1, 0.0, 1.0, "a"), Line(2, 0.5, 1.0, "b")]
    clips = [np.ones(2, dtype=np.float32), np.full(2, 0.5, dtype=np.float32)]
    track = assemble_track(lines, clips, sample_rate=4, video_seconds=1.0)
    assert track.tolist() == [1.0, 1.0, 0.5, 0.5]


def test_wav_round_trip(tmp_path: Path) -> None:
    audio = np.array([0.0, 0.5, -0.5], dtype=np.float32)
    write_wav(tmp_path / "a.wav", audio, 24000)
    loaded, rate = read_wav(tmp_path / "a.wav")
    assert rate == 24000
    assert np.allclose(loaded, audio, atol=1e-4)


def test_settings_point_at_the_locked_clip() -> None:
    settings = load_settings()
    assert settings.reference_audio.name == "reference.wav"
    assert settings.reference_text.startswith("Imagine a bank")
    assert settings.seed == 1


def test_clip_key_changes_with_text_and_seed() -> None:
    settings = load_settings()
    keys = {clip_key("a", 2, settings), clip_key("b", 2, settings), clip_key("a", 3, settings)}
    assert len(keys) == 3
