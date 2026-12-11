# Object Storage API

The [Storage API reference](https://docs.gcore.com/api-reference/storage.md) groups endpoints by task. Requests need an [API token](https://docs.gcore.com/account-settings/api-tokens.md); the [REST API overview](https://docs.gcore.com/developer-tools/rest-api/overview.md) lists the base URL. Object upload and download use the S3 protocol, not this API: see [Connect AWS CLI, S3cmd and SDK](https://docs.gcore.com/storage/manage-object-storage/configure-aws-sli-s3cmd-and-aws-javascript-sdk/connect-aws-cli-s3cmd-and-aws-sdk.md).

| Task | Documentation |
| --- | --- |
| Create S3 storage, make a bucket, issue an access key | S3-compatible storage: [create](https://docs.gcore.com/api-reference/storage/s3-compatible-storage/create-s3-compatible-storage.md), [list](https://docs.gcore.com/api-reference/storage/s3-compatible-storage/list-s3-compatible-storages.md) |
| Set CORS, a lifecycle rule, public access on a bucket | [Update a bucket](https://docs.gcore.com/api-reference/storage/s3-compatible-storage/update-bucket.md) |
| Create SFTP storage | SFTP storage: [create](https://docs.gcore.com/api-reference/storage/sftp-storage/create-sftp-storage.md), [list](https://docs.gcore.com/api-reference/storage/sftp-storage/list-sftp-storages.md) |
| Add an SSH key for SFTP sign-in | SSH keys: [add](https://docs.gcore.com/api-reference/storage/sshkeys/create-ssh-key.md), [list](https://docs.gcore.com/api-reference/storage/sshkeys/list-ssh-keys.md) |
| See where a storage can be placed | [Locations](https://docs.gcore.com/api-reference/storage/storage-locations/list-locations.md) |
| Alert on usage, file count or traffic | [Notifications](https://docs.gcore.com/api-reference/storage/notifications/list-events.md) |
| Read usage over time | [Statistics](https://docs.gcore.com/api-reference/storage/storage-statistics/storage-usage-series.md) |

The S3 endpoint and region name depend on the location: [S3 service URLs](https://docs.gcore.com/storage/manage-object-storage/s3-service-urls-and-default-region-names.md). List endpoints are paginated; see [Pagination](https://docs.gcore.com/developer-tools/rest-api/pagination.md).
