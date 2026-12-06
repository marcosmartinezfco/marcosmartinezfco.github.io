from video_style import PAUSE, WORDS_PER_SECOND, line_seconds, off_palette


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
