"""Render a lesson's scene with subtitles, outside the repo (`lesson-video` spec).

    uv run python tools/render.py courses/quant-interviews/probability          # quick, 480p
    uv run python tools/render.py courses/quant-interviews/probability --final  # 4K, 60 fps

Media go to `/tmp/<course>/<lesson>/`; the video and its `.srt` are under `videos/scene/`.
"""

import os
import subprocess
import sys
from pathlib import Path

from voice import media_dir

TOOLS = Path(__file__).resolve().parent


def render(lesson_dir: Path, final: bool) -> int:
    command = [
        sys.executable,
        "-m",
        "manim",
        "-qk" if final else "-ql",
        "--media_dir",
        str(media_dir(lesson_dir)),
        str(lesson_dir / "scene.py"),
        "--write_all",
    ]
    env = {**os.environ, "PYTHONPATH": str(TOOLS)}
    return subprocess.run(command, env=env, check=False).returncode  # noqa: S603 - fixed command


if __name__ == "__main__":
    sys.exit(render(Path(sys.argv[1]), final="--final" in sys.argv[2:]))
