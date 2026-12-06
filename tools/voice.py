"""Voice a lesson's approved silent render with the locked voice (`voice-track` spec). Mac only.

    uv run python tools/voice.py courses/quant-interviews/probability

Reads the newest 4K render and its `.srt` under `/tmp/<course>/<lesson>/videos/`, clones one clip
per subtitle line (cached in `clips/`), checks every clip fits its slot, and writes
`/tmp/<course>/<lesson>/voiced.mp4` with the `.srt` beside it. Exit code 0 when written, 1 when a
clip overflows (each one is named) or anything else fails.
"""

import os
import shutil
import sys
from fractions import Fraction
from pathlib import Path
from typing import Any

import av
import numpy as np
from voice_track import (
    Audio,
    Line,
    VoiceSettings,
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

MEDIA_ROOT = Path("/tmp")  # noqa: S108 - renders live outside the repo by design (`lesson-video` spec)
FINAL_HEIGHT = 2160
CHUNK = 1024  # samples per audio frame handed to the AAC encoder


def media_dir(lesson_dir: Path) -> Path:
    return MEDIA_ROOT / lesson_dir.resolve().parent.name / lesson_dir.name


def final_render(lesson_dir: Path) -> Path:
    """The newest 4K render of the lesson's scene."""
    renders = sorted(media_dir(lesson_dir).glob(f"videos/*/{FINAL_HEIGHT}p*/*.mp4"), key=os.path.getmtime)
    if not renders:
        raise FileNotFoundError(f"no {FINAL_HEIGHT}p render of {lesson_dir.name}: render it with -qk first")
    return renders[-1]


def load_model(settings: VoiceSettings) -> Any:
    """The cloning model, from the local cache only."""
    os.environ["HF_HUB_OFFLINE"] = "1"  # before huggingface_hub is imported: no network
    from huggingface_hub import snapshot_download  # noqa: PLC0415 - Mac-only, heavy
    from mlx_audio.tts.utils import load_model as load  # noqa: PLC0415

    # mlx-audio fetched only the files the model needs; README and .gitattributes may be missing.
    path = snapshot_download(
        settings.model,
        revision=settings.revision,
        local_files_only=True,
        ignore_patterns=["*.md", ".gitattributes"],
    )
    return load(Path(path))


def clips_for(lines: list[Line], settings: VoiceSettings, cache: Path) -> tuple[list[Audio], int]:
    """One clip per line, from the cache when its key is there; the model loads only if needed."""
    model: Any = None
    clips: list[Audio] = []
    rates: set[int] = set()
    for line in lines:
        seed = settings.seed + line.index
        wav = cache / f"{clip_key(line.text, seed, settings)}.wav"
        if not wav.is_file():
            model = model or load_model(settings)
            write_wav(wav, generate(model, line.text, seed, settings), model.sample_rate)
        audio, rate = read_wav(wav)
        clips.append(audio)
        rates.add(rate)
    if len(rates) != 1:
        raise ValueError(f"clips have different sample rates {sorted(rates)}: clear {cache}")
    return clips, rates.pop()


def generate(model: Any, text: str, seed: int, settings: VoiceSettings) -> Audio:
    import mlx.core as mx  # noqa: PLC0415 - Mac-only

    mx.random.seed(seed)
    results = model.generate(
        text=text,
        ref_audio=str(settings.reference_audio),
        ref_text=settings.reference_text,
        lang_code=settings.language.lower(),
    )
    return np.concatenate([np.array(r.audio).reshape(-1) for r in results]).astype(np.float32)


def video_seconds(path: Path) -> float:
    with av.open(str(path)) as container:
        if container.duration is None:
            raise ValueError(f"{path}: cannot tell how long the video is")
        return float(container.duration) / av.time_base


def join(video: Path, track: Audio, sample_rate: int, out: Path) -> None:
    """An MP4 with the video's packets copied as they are and the track encoded as AAC."""
    part = out.with_name(out.name + ".part.mp4")
    with av.open(str(video)) as source, av.open(str(part), "w", options={"movflags": "+faststart"}) as target:
        in_video = source.streams.video[0]
        out_video = target.add_stream_from_template(in_video)
        out_audio = target.add_stream("aac", rate=sample_rate, layout="mono")
        for packet in source.demux(in_video):
            if packet.dts is not None:
                packet.stream = out_video
                target.mux(packet)
        for begin in range(0, len(track), CHUNK):
            chunk = np.ascontiguousarray(track[begin : begin + CHUNK].reshape(1, -1))
            frame = av.AudioFrame.from_ndarray(chunk, format="fltp", layout="mono")
            frame.sample_rate, frame.pts, frame.time_base = sample_rate, begin, Fraction(1, sample_rate)
            target.mux(out_audio.encode(frame))
        target.mux(out_audio.encode(None))
    part.replace(out)


def voice(lesson_dir: Path) -> int:
    render = final_render(lesson_dir)
    srt = render.with_suffix(".srt")
    lines = parse_srt(srt)
    check_text(lesson_dir.name, lines, script_lines(lesson_dir))
    settings = load_settings()
    clips, rate = clips_for(lines, settings, media_dir(lesson_dir) / "clips")
    seconds = video_seconds(render)
    overflows = check_fit(lines, [len(clip) / rate for clip in clips], seconds)
    for o in overflows:
        print(f"{lesson_dir.name}: line {o.line} is {o.over_s:.2f} s too long for its slot: {o.text}")
    if overflows:
        return 1
    out = media_dir(lesson_dir) / "voiced.mp4"
    join(render, assemble_track(lines, clips, rate, seconds), rate, out)
    shutil.copyfile(srt, out.with_suffix(".srt"))
    print(f"{lesson_dir.name}: wrote {out}")
    return 0


if __name__ == "__main__":
    sys.exit(voice(Path(sys.argv[1])))
