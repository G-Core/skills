# Volumes API

The cloud API reference is at [docs.gcore.com/api-reference/cloud](https://docs.gcore.com/api-reference/cloud.md). Calls need a project ID and a region ID: [cloud/projects](https://docs.gcore.com/api-reference/cloud/projects/list-projects.md), [regions](https://docs.gcore.com/api-reference/cloud/regions/list-regions.md).

| Task | Page |
| --- | --- |
| Create, attach, resize, retype, detach, delete a volume | Volumes: [create](https://docs.gcore.com/api-reference/cloud/volumes/create-volume.md), [list](https://docs.gcore.com/api-reference/cloud/volumes/list-volumes.md) |
| Copy a volume | [Snapshots](https://docs.gcore.com/api-reference/cloud/snapshots/list-snapshots.md) |
| Take snapshots on a schedule | [Snapshot schedules](https://docs.gcore.com/api-reference/cloud/snapshot-schedules/list-snapshot-policies.md) |
| Follow an operation | [Tasks](https://docs.gcore.com/api-reference/cloud/tasks/list-tasks.md) |

Examples with Python SDK, Go SDK and curl are in the guides: [Create a volume](https://docs.gcore.com/cloud/virtual-instances/volumes/create-a-volume.md), [Manage a volume](https://docs.gcore.com/cloud/virtual-instances/volumes/manage-a-volume.md), [Take a snapshot](https://docs.gcore.com/cloud/virtual-instances/snapshots/take-a-snapshot-of-your-file-system.md).

Write operations return a task ID; the volume guide says to poll the task until `state` is `FINISHED`. See [Asynchronous operations](https://docs.gcore.com/developer-tools/rest-api/async-operations.md). Lists are paginated: [Pagination](https://docs.gcore.com/developer-tools/rest-api/pagination.md).
