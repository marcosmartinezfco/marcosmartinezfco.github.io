## ADDED Requirements

### Requirement: Locked voice clip
`voice/` SHALL hold the course voice: `reference.wav` (16-bit PCM, about 11 s), `reference.txt` (its exact words) and `settings.yaml` (the Base model id and revision, the seed, and how the clip was designed). The clip SHALL be the `s2-precise` voice Marcos designed with Qwen3-TTS VoiceDesign. Only Marcos SHALL replace it, and replacing it SHALL list the uploaded videos to voice again.

#### Scenario: Clip committed
- **WHEN** the repository is checked out
- **THEN** `voice/reference.wav`, `voice/reference.txt` and `voice/settings.yaml` exist

### Requirement: Clone per line
`tools/voice.py` SHALL voice a lesson by cloning `voice/reference.wav` with the Base model in `settings.yaml`, one clip per subtitle line, with seed equal to the settings seed plus the line number, on the Mac with MLX. It SHALL NOT re-create the voice from its description.

#### Scenario: Same line, same audio
- **WHEN** the same line is voiced twice on the same Mac with the same settings
- **THEN** both clips are identical

### Requirement: Clips placed on the subtitles
Each clip SHALL start at its subtitle's start time in the lesson's `.srt`, and the voice track SHALL be joined to the silent video without re-timing the animation. Slots follow the cached clips (see `lesson-video`, Line timing), so a scene rendered after its clips exist always fits them. A clip longer than its subtitle's slot SHALL fail the step and name the line; clips SHALL NOT be sped up or cut.

#### Scenario: Clip overflows
- **WHEN** a line's clip is longer than its slot
- **THEN** the voice step stops, names the lesson and the line, and writes no voiced video

#### Scenario: Voiced video
- **WHEN** every clip fits its slot
- **THEN** the voiced MP4 has the silent video's length and each line starts at its subtitle's time

### Requirement: Clips checked by a recogniser
Every clip SHALL be transcribed by a local speech recogniser (`mlx-whisper`, model and revision pinned in `tools/voice.py`) and compared with its line, numbers compared by value however they are written. A clip SHALL fail when any number differs, when the words differ by more than one, plus one per 20 words, or when the recogniser is unsure of any word (a mumbled or garbled word). A failing clip SHALL be generated again with other seeds, up to three takes, keeping the best; a clip that still fails SHALL be named with what was heard, so it can be listened to, and SHALL NOT be tried again until it is accepted by ear or cleared. A clip that passes SHALL be marked so it is not checked again.

#### Scenario: Garbled clip
- **WHEN** a clip skips or garbles words of its line
- **THEN** it is generated again with another seed, and the best take is kept

#### Scenario: Numbers written as digits
- **WHEN** the recogniser writes "3.5" for "three and a half"
- **THEN** the clip passes

#### Scenario: Wrong or mumbled number
- **WHEN** a clip says "four point six" for "four point six seven", or mumbles a number so the recogniser is unsure of it
- **THEN** it is generated again with another seed

### Requirement: Voice tools stay off CI
The voice model (`mlx-audio`) SHALL sit in a dependency group that installs only on Apple Silicon Macs, so CI never installs it, and the logic of the voice tools (reading the `.srt`, slot checks, placement) SHALL be tested in CI without the model. Manim is a development dependency, installed in CI so scene tests can import their scenes.

#### Scenario: CI install
- **WHEN** CI runs `uv sync` on Linux
- **THEN** `mlx-audio` is not installed and the voice tests pass
