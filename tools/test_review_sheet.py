from review_sheet import FRAMES_PER_SHEET, frame_time, pages
from voice_track import Line


def test_frame_is_taken_just_before_the_line_ends() -> None:
    assert frame_time(Line(1, 2.0, 6.0, "A line.")) == 5.85


def test_frame_never_before_the_line_starts() -> None:
    assert frame_time(Line(1, 2.0, 2.1, "Hi.")) == 2.0


def test_lines_split_into_sheets() -> None:
    lines = [Line(i, i, i + 1, "x") for i in range(1, FRAMES_PER_SHEET + 3)]
    sheets = pages(lines)
    assert [len(sheet) for sheet in sheets] == [FRAMES_PER_SHEET, 2]
