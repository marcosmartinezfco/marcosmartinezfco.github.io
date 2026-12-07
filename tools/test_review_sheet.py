from pathlib import Path

import av
from PIL import Image
from review_sheet import FRAMES_PER_SHEET, frame_time, grab, pages
from voice_track import Line


def test_frame_is_taken_just_before_the_line_ends() -> None:
    assert frame_time(Line(1, 2.0, 6.0, "A line.")) == 5.85


def test_frame_never_before_the_line_starts() -> None:
    assert frame_time(Line(1, 2.0, 2.1, "Hi.")) == 2.0


def test_lines_split_into_sheets() -> None:
    lines = [Line(i, i, i + 1, "x") for i in range(1, FRAMES_PER_SHEET + 3)]
    sheets = pages(lines)
    assert [len(sheet) for sheet in sheets] == [FRAMES_PER_SHEET, 2]


def test_line_past_the_video_end_gets_the_last_frame(tmp_path: Path) -> None:
    video = tmp_path / "short.mp4"
    with av.open(str(video), "w") as container:
        stream = container.add_stream("libx264", rate=15)
        stream.width, stream.height, stream.pix_fmt = 64, 64, "yuv420p"
        for value in (0, 255):
            image = Image.new("RGB", (64, 64), (value, value, value))
            for packet in stream.encode(av.VideoFrame.from_image(image)):
                container.mux(packet)
        for packet in stream.encode():
            container.mux(packet)
    frames = grab(video, [0.0, 5.0])
    assert len(frames) == 2
    assert frames[1].tobytes() != frames[0].tobytes()  # the white last frame, not the black first
