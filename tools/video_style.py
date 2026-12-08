"""The shared look and timing of every lesson video (`lesson-video` spec).

A scene subclasses `LessonScene` and calls `say(...)` once per line of its `script.md`: the line
becomes a subtitle, stays on screen long enough to be read and voiced, and the animations passed
play while it is said. Colours come only from this module: the site's palette on Manim's black.
"""

import importlib.util
import inspect
import math
import re
from collections.abc import Iterator
from pathlib import Path
from types import ModuleType

import yaml
from manim import BLACK, Animation, ManimColor, Scene, config
from voice_track import VoiceError, clip_key, load_settings, read_wav, script_lines

INK = ManimColor("#F3EEE8")  # main text
GHOST = ManimColor("#A39790")  # secondary text, axes, labels
PEACH = ManimColor("#FFB98A")  # what is new, the marked result
MINT = ManimColor("#8FD9BE")  # what the learner already has
LAVENDER = ManimColor("#E9A8DA")  # a second series
PINK = ManimColor("#FFB3B6")  # a third series
PLATE = ManimColor("#3D3734")  # quiet grid lines and panels
CORRECT = ManimColor("#2F7A3E")  # right answers only
INCORRECT = ManimColor("#B4373B")  # wrong answers only
PALETTE = frozenset(
    c.to_hex().upper() for c in (INK, GHOST, PEACH, MINT, LAVENDER, PINK, PLATE, CORRECT, INCORRECT)
)
MONO = "Menlo"  # code and printouts

WORDS_PER_SECOND = 2.5  # the slowest a line may be read (spec minimum)
PAUSE = 0.3  # silence after each line
# The narrator's pace, fitted in Derivada on this voice: seconds per word, per pause mark, per line,
# plus a margin for the spread from line to line (1.2 s: lines dense with spelled-out numbers ran
# up to 0.4 s over 0.8 in Part 1). Scripts spell numbers as they are said.
PER_WORD, PER_PAUSE, PER_LINE, MARGIN = 0.25, 0.35, 0.8, 1.2
PAUSE_MARK = re.compile(r"[,:;()—]")
HEX = re.compile(r"#[0-9A-Fa-f]{6}\b")
# Manim's own colour names, which would bypass the palette.
MANIM_COLOUR = re.compile(
    r"\b(?:WHITE|GRAY|GREY|RED|GREEN|BLUE|YELLOW|GOLD|TEAL|MAROON|PURPLE|PINK|ORANGE|LIGHT_\w+|DARK_\w+)"
    r"(?:_[A-E])?\b(?=[^\w(]|$)"
)


def line_seconds(line: str, frame_rate: float = 60) -> float:
    """How long `line` stays on screen: the slower of the reading minimum and the voice's pace,
    plus the pause, in whole frames."""
    words = len(line.split())
    voiced = PER_WORD * words + PER_PAUSE * len(PAUSE_MARK.findall(line)) + PER_LINE + MARGIN
    seconds = max(words / WORDS_PER_SECOND, voiced) + PAUSE
    return round(seconds * frame_rate) / frame_rate


def voiced_seconds(lesson_dir: Path, lines: list[str]) -> list[float | None]:
    """Each line's voice clip length, where `voice.py` has cached the clip; None where it has not.
    A scene rendered after its clips exist is timed to the voice, so no slot waits on silence."""
    cache = Path("/tmp") / lesson_dir.resolve().parent.name / lesson_dir.name / "clips"  # noqa: S108
    try:
        settings = load_settings()
    except OSError, ValueError, VoiceError, yaml.YAMLError:
        return [None] * len(lines)
    lengths: list[float | None] = []
    for i, line in enumerate(lines, start=1):
        wav = cache / f"{clip_key(line, settings.seed + i, settings)}.wav"
        audio, rate = read_wav(wav) if wav.exists() else (None, 0)
        lengths.append(None if audio is None else len(audio) / rate)
    return lengths


def off_palette(source: str) -> list[str]:
    """Colours a scene's source sets that are not in the palette: hex codes and Manim's names."""
    found = [c for c in HEX.findall(source) if c.upper() not in PALETTE]
    names = (m.group(0) for m in MANIM_COLOUR.finditer(source) if m.group(0) != "PINK")
    return found + sorted(set(names))


class LessonScene(Scene):
    """A scene narrated by the `script.md` next to its file, one `say` per line."""

    lines: Iterator[str]
    voiced: Iterator[float | None]

    def setup(self) -> None:
        config.background_color = BLACK
        lesson_dir = Path(inspect.getfile(type(self))).parent
        script = script_lines(lesson_dir)
        self.lines = iter(script)
        self.voiced = iter(voiced_seconds(lesson_dir, script))

    def say(self, *animations: Animation, run_time: float = 1.0, hold: float = 0.0) -> None:
        """Show the next line as a subtitle and play `animations` while it is said; animations
        longer than the line are sped up to fit. `hold` adds seconds for a line whose voice clip
        runs longer than the estimate."""
        line = next(self.lines, None)
        if line is None:
            raise ValueError("the scene says more lines than script.md has")
        clip = next(self.voiced)
        if clip is None:
            seconds = line_seconds(line, config.frame_rate) + hold
        else:
            seconds = math.ceil((clip + PAUSE) * config.frame_rate) / config.frame_rate
        self.add_subcaption(line, duration=seconds)
        played = 0.0
        if animations:
            played = min(run_time, seconds - PAUSE)
            self.play(*animations, run_time=played)
        self.wait(seconds - played + 1e-6)  # the epsilon stops Manim dropping a frame

    def tear_down(self) -> None:
        if next(self.lines, None) is not None:
            raise ValueError("script.md has more lines than the scene says")


def lesson_scene(test_file: str) -> ModuleType:
    """The `scene.py` next to a lesson's test, loaded under a unique name (every lesson has one)."""
    path = Path(test_file).parent / "scene.py"
    spec = importlib.util.spec_from_file_location(f"scene_{path.parent.name.replace('-', '_')}", path)
    if spec is None or spec.loader is None:
        raise ImportError(f"cannot load {path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module
