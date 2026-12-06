## ADDED Requirements

### Requirement: Credentials from the Keychain
`tools/youtube.py` SHALL read the OAuth client id and secret from the Mac's login Keychain items `youtube-oauth-client-id` and `youtube-oauth-client-secret`, and SHALL store the refresh token from the one browser login in the Keychain item `youtube-oauth-refresh-token`. No credential SHALL be written to a file or to the repository.

#### Scenario: First login
- **WHEN** `uv run python tools/youtube.py login` runs and the owner approves in the browser
- **THEN** the refresh token is in the Keychain and no token file exists

#### Scenario: Missing client
- **WHEN** a Keychain item is missing
- **THEN** the tool stops and names the item

### Requirement: Upload settings
Each video SHALL be uploaded unlisted and embeddable, so it plays in the lesson page but is not listed on the channel or in search, category Education, with `containsSyntheticMedia` true, the title `Quant interviews NN · <lesson title>` (NN the step number), and a description holding the lesson summary, the lesson page URL and a line saying the narration is AI-generated. English captions SHALL be uploaded from the lesson's `.srt`. Only Marcos SHALL make a video public.

#### Scenario: Uploaded video
- **WHEN** a lesson is uploaded
- **THEN** the video is unlisted and embeddable, has English captions and its description links the lesson page

### Requirement: Course playlist
The videos SHALL be in one playlist named after the course, ordered by study order.

#### Scenario: Step uploaded out of order
- **WHEN** step 5 is uploaded before step 4
- **THEN** the playlist still lists step 4's video before step 5's once both exist

### Requirement: Resumable record
`courses/<course-id>/videos.yaml` SHALL record, per lesson, the video id and whether its captions and playlist entry are done. A rerun SHALL only do the steps not yet recorded, and SHALL stop cleanly when the daily quota is spent, saying so.

#### Scenario: Quota spent
- **WHEN** the API answers that the quota is exceeded
- **THEN** the tool saves the record, says to run again tomorrow and exits without error

#### Scenario: Rerun
- **WHEN** the tool runs again for a lesson whose video is recorded but whose captions are not
- **THEN** it uploads only the captions

### Requirement: Lesson updated after upload
When a lesson's video, captions and playlist entry are all done, the tool SHALL write the video id to `youtube` and the length to `duration` in its `lesson.yaml`, and delete the lesson's media folder.

#### Scenario: Page shows the video
- **WHEN** a lesson's upload completes and the site builds
- **THEN** the lesson page shows the YouTube embed instead of "video coming soon"
