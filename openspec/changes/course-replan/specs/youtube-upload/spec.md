## ADDED Requirements

### Requirement: Moved lesson's video deleted
When `course.yaml` lists a lesson under `moved` and `videos.yaml` still records a video for it, the upload tool SHALL delete that video from YouTube and remove its record on the first run after the target lesson's video is fully up (video, playlist entry and captions), and not before. If the target has no video yet, the old video SHALL stay.

#### Scenario: Old lesson moved to a new one
- **WHEN** `counting` is listed under `moved` to `story-counting`, `story-counting`'s video is fully up, and the upload tool runs
- **THEN** `counting`'s video is deleted from YouTube and its entry leaves `videos.yaml`

#### Scenario: Target not up yet
- **WHEN** a moved lesson's target has no finished video
- **THEN** the old video and its record stay
