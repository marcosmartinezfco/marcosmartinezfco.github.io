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
`courses/<course-id>/videos.yaml` SHALL record, per lesson, the video id, whether its captions and playlist entry are done, and while a new take is going up, the old video id under `replaces`. A rerun SHALL only do the steps not yet recorded, and SHALL stop cleanly when the daily quota is spent, saying so.

#### Scenario: Quota spent
- **WHEN** the API answers that the quota is exceeded
- **THEN** the tool saves the record, names the limit YouTube gave, says to run again tomorrow and exits without error

#### Scenario: Rerun
- **WHEN** the tool runs again for a lesson whose video is recorded but whose captions are not
- **THEN** it uploads only the captions

### Requirement: New take replaces the old video
A voiced take of a lesson that already has a finished video SHALL be uploaded afresh, keeping the old video id under `replaces` until the new video, its playlist entry and captions are all up. Then the tool SHALL remove the old video's playlist entry and delete the old video, treating a video already gone as deleted. A quota stop at any point SHALL leave the old video live until its replacement is complete, and a rerun SHALL only do what is left.

#### Scenario: Replaced
- **WHEN** a finished lesson has a new voiced take and the tool runs
- **THEN** the new video takes the old one's place in the playlist, and the old video and its playlist entry are gone

#### Scenario: Quota before the new take is complete
- **WHEN** the quota runs out before the new take's captions are up
- **THEN** the old video stays live and `replaces` keeps its id

#### Scenario: Quota during the delete
- **WHEN** the quota runs out while deleting the old video, and the tool runs again
- **THEN** the rerun deletes the old video and uploads nothing new

#### Scenario: Replaced out of study order
- **WHEN** step 3 is replaced and then step 1
- **THEN** the playlist lists steps 1, 2, 3 in order with no deleted entries

### Requirement: Lesson updated after upload
When a lesson's video, captions and playlist entry are all done, the tool SHALL write the video id to `youtube` and the length to `duration` in its `lesson.yaml`, and delete the lesson's media folder.

#### Scenario: Page shows the video
- **WHEN** a lesson's upload completes and the site builds
- **THEN** the lesson page shows the YouTube embed instead of "video coming soon"
