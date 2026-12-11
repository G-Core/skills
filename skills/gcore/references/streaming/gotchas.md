# Video Streaming gotchas

Read the linked page before applying a fix.

| Symptom or decision | What to do, and where it is documented |
| --- | --- |
| Transcoding fails with a second ingest | A stream key accepts one ingest connection and one protocol at a time. [Primary, backup and global ingest](https://docs.gcore.com/streaming/live-streaming/primary-backup.md) |
| Resetting a push token | Affects active broadcasting; restart the encoder with the new URL. [Primary, backup and global ingest](https://docs.gcore.com/streaming/live-streaming/primary-backup.md) |
| Deleting or disabling a live stream | Delete is irreversible; disable it to keep settings. [Delete or disable a live stream](https://docs.gcore.com/streaming/live-streaming/delete-live-stream.md) |
| Hitting or counting the live-stream limit | It counts streams receiving video, not created ones. [Create a live stream](https://docs.gcore.com/streaming/live-streaming/create-a-live-stream.md) |
| Deciding when a video can be played | Playback starts at status viewable; ready means all renditions exist. [Video lifecycle and statuses](https://docs.gcore.com/streaming/video-hosting/vod-status.md) |
| Video ends in an error status and reprocessing fails again | A source file whose parameters change mid-file causes this. [VOD issues](https://docs.gcore.com/streaming/faq/vod-issues.md) |
| Setting up webhooks | Ask support to set them up; each event is sent once without retry. [Webhooks](https://docs.gcore.com/streaming/extra-features/get-webhooks-from-the-streaming-platform.md) |
| Linking a custom CDN resource to Streaming | Cannot be undone. [Custom CDN resources](https://docs.gcore.com/streaming/interaction-with-cdn/custom-cdn-resource.md) |
| Trying the trial again | Usable once per account; cannot be restarted. [Tariffs](https://docs.gcore.com/streaming/billing/overview-of-tariffs.md) |
| Separating dev and prod environments | One account is one shared workspace; use separate accounts or client_user_id labels. [Account planning](https://docs.gcore.com/streaming/getting-started/dev_environment.md) |
| Keeping original live recordings | Originals are kept for a limited time only. [Record live streams](https://docs.gcore.com/streaming/live-streaming/record-your-live-streams-and-save-them-as-videos.md) |
| SRT push ingest drops frames or buffers | Check SRT statistics for packet loss and retransmissions; if they show loss, tune the encoder latency within the guide's range. [SRT](https://docs.gcore.com/streaming/live-streaming/protocols/srt.md) |
| A live recording is split into several videos | Interruptions longer than one minute split it; shorter ones, including a switch between primary and backup ingest, stay in one video. [Record live streams](https://docs.gcore.com/streaming/live-streaming/record-your-live-streams-and-save-them-as-videos.md) |
| CMAF live playback returns 404 | Read the `X-Err-Code` response header; 1000 means no stream is ingested or transcoding produces no output. [HTTP status codes](https://docs.gcore.com/streaming/faq/http-status-codes.md) |
