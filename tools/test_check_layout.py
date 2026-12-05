from check_layout import problems


def test_allowed_layout_passes() -> None:
    files = [
        "README.md",
        "courses/quant/course.yaml",
        "site/src/pages/index.astro",
        "voice/reference.wav",
        ".github/workflows/ci.yml",
    ]
    assert problems(files) == []


def test_unknown_top_level_entry_is_named() -> None:
    assert problems(["scratch.txt", "misc/notes.md"]) == [
        "scratch.txt: not an allowed top-level entry (see openspec/specs/repo-layout)",
        "misc: not an allowed top-level entry (see openspec/specs/repo-layout)",
    ]


def test_rendered_video_is_rejected_anywhere() -> None:
    assert problems(["courses/quant/odds/odds.mp4"]) == [
        "courses/quant/odds/odds.mp4: rendered media must not be committed",
    ]


def test_audio_is_allowed_only_in_voice() -> None:
    assert problems(["voice/reference.wav", "courses/quant/odds/line.wav"]) == [
        "courses/quant/odds/line.wav: rendered media must not be committed",
    ]


def test_build_output_and_dependencies_are_rejected() -> None:
    assert problems(["site/dist/index.html", "site/node_modules/x/index.js", "tools/__pycache__/a.pyc"]) == [
        "site/dist/index.html: generated output must not be committed",
        "site/node_modules/x/index.js: generated output must not be committed",
        "tools/__pycache__/a.pyc: generated output must not be committed",
    ]
