# Video Streaming API

The [Streaming API reference](https://docs.gcore.com/api-reference/streaming.md) groups endpoints by task. Requests need an [API token](https://docs.gcore.com/account-settings/api-tokens.md); the [REST API overview](https://docs.gcore.com/developer-tools/rest-api/overview.md) lists the base URL. The [API tutorial](https://docs.gcore.com/streaming/api/streaming-platform-api-tutorial.md) walks through an integration.

| Task | Documentation |
| --- | --- |
| Create a live stream, record it, clear the DVR window, cut a clip | Streams: [create](https://docs.gcore.com/api-reference/streaming/streams/create-live-stream.md), [list](https://docs.gcore.com/api-reference/streaming/streams/get-all-live-streams.md) |
| Forward the ingest elsewhere | [Restreams](https://docs.gcore.com/api-reference/streaming/restreams/get-all-restreams.md) |
| Place a graphic on the live picture | [Overlays](https://docs.gcore.com/api-reference/streaming/overlays/get-all-overlays.md) |
| Upload a video, read processing state | Videos: [create](https://docs.gcore.com/api-reference/streaming/videos/create-video.md), [list](https://docs.gcore.com/api-reference/streaming/videos/get-list-of-videos.md) |
| Organize videos, add subtitles, order playlists | [Directories](https://docs.gcore.com/api-reference/streaming/directories/get-list-of-directories.md), [subtitles](https://docs.gcore.com/api-reference/streaming/subtitles/get-all-subtitles.md), [playlists](https://docs.gcore.com/api-reference/streaming/playlists/get-all-playlists.md) |
| Configure the built-in player | [Players](https://docs.gcore.com/api-reference/streaming/players/get-all-players.md) |
| Set the transcoding ladder | [Quality sets](https://docs.gcore.com/api-reference/streaming/qualitysets/get-all-quality-sets.md) |
| Run AI processing tasks | [AI](https://docs.gcore.com/api-reference/streaming/ai/get-list-of-ai-tasks.md) |
| Read viewers, watch time, usage | [Statistics](https://docs.gcore.com/api-reference/streaming/statistics/get-unique-viewers-via-cdn.md) |

The broadcasts group is deprecated, per the tutorial: avoid it in new work. For upload calls see [Upload via API](https://docs.gcore.com/streaming/video-hosting/upload-video-via-api.md). List endpoints are paginated: [Pagination](https://docs.gcore.com/developer-tools/rest-api/pagination.md).
