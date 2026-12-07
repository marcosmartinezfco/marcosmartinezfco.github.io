"""Review sheets for a lesson's silent render: one frame per subtitle, the line printed under it.

    uv run python tools/review_sheet.py courses/quant-interviews/probability

Reads the newest low-quality render and its `.srt` under `/tmp/<course>/<lesson>/videos/` and writes
`review-1.png`, `review-2.png`, … beside them. Each frame is taken just before its line ends, so it
shows what the picture looks like when the line has been said: reviewers check that the picture
matches the words, line by line.
"""

import sys
import textwrap
from pathlib import Path

import av
from PIL import Image, ImageDraw, ImageFont
from voice_track import Line, parse_srt

from voice import media_dir

FRAMES_PER_SHEET = 12
COLUMNS = 3
BEFORE_END = 0.15  # seconds before the line ends
TILE_WIDTH = 640
CAPTION_HEIGHT = 70
CAPTION_CHARACTERS = 68  # fits the tile at the default font's size 16


def frame_time(line: Line) -> float:
    return max(line.start, round(line.end - BEFORE_END, 3))


def pages(lines: list[Line]) -> list[list[Line]]:
    return [lines[i : i + FRAMES_PER_SHEET] for i in range(0, len(lines), FRAMES_PER_SHEET)]


def grab(video: Path, times: list[float]) -> list[Image.Image]:
    """The frame shown at each time, in order; a time past the end gets the last frame."""
    frames: list[Image.Image] = []
    last = None
    with av.open(str(video)) as container:
        for frame in container.decode(video=0):
            last = frame
            while len(frames) < len(times) and frame.time is not None and frame.time >= times[len(frames)]:
                frames.append(frame.to_image())
            if len(frames) == len(times):
                break
    if last is not None:
        frames += [last.to_image()] * (len(times) - len(frames))
    return frames


def tile(frame: Image.Image, line: Line) -> Image.Image:
    """The frame with its line number and words under it, wrapped to the tile's width."""
    picture = frame.resize((TILE_WIDTH, TILE_WIDTH * frame.height // frame.width))
    out = Image.new("RGB", (TILE_WIDTH, picture.height + CAPTION_HEIGHT), "white")
    out.paste(picture)
    draw = ImageDraw.Draw(out)
    font = ImageFont.load_default(size=16)
    text = textwrap.fill(f"{line.index}. {line.text}", width=CAPTION_CHARACTERS)
    draw.multiline_text((10, picture.height + 6), text, fill="black", font=font, spacing=2)
    return out


def review_sheets(lesson_dir: Path) -> list[Path]:
    video = max(media_dir(lesson_dir).glob("videos/*/480p*/*.mp4"), key=lambda p: p.stat().st_mtime)
    written = []
    for number, sheet in enumerate(pages(parse_srt(video.with_suffix(".srt"))), start=1):
        frames = grab(video, [frame_time(line) for line in sheet])
        tiles = [tile(frame, line) for frame, line in zip(frames, sheet, strict=True)]
        rows = -(-len(tiles) // COLUMNS)
        canvas = Image.new("RGB", (COLUMNS * TILE_WIDTH, rows * tiles[0].height), "white")
        for i, part in enumerate(tiles):
            canvas.paste(part, ((i % COLUMNS) * TILE_WIDTH, (i // COLUMNS) * tiles[0].height))
        path = video.parent / f"review-{number}.png"
        canvas.save(path)
        written.append(path)
    return written


if __name__ == "__main__":
    for path in review_sheets(Path(sys.argv[1])):
        sys.stdout.write(f"{path}\n")
