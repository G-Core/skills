# Volumes API

The cloud API reference is at [docs.gcore.com/api-reference/cloud](https://docs.gcore.com/api-reference/cloud.md). Calls need a project ID and a region ID: [projects](https://docs.gcore.com/api-reference/cloud/projects/list-projects.md), [regions](https://docs.gcore.com/api-reference/cloud/regions/list-regions.md).

| Task | Documentation |
| --- | --- |
| Create, attach, resize, retype, detach, delete a volume | Volumes: [create](https://docs.gcore.com/api-reference/cloud/volumes/create-volume.md), [list](https://docs.gcore.com/api-reference/cloud/volumes/list-volumes.md), [attach](https://docs.gcore.com/api-reference/cloud/volumes/attach-volume.md), [extend](https://docs.gcore.com/api-reference/cloud/volumes/extend-volume.md), [change type](https://docs.gcore.com/api-reference/cloud/volumes/change-volume-type.md), [detach](https://docs.gcore.com/api-reference/cloud/volumes/detach-volume.md), [delete](https://docs.gcore.com/api-reference/cloud/volumes/delete-volume.md) |
| Copy a volume | [Create a snapshot](https://docs.gcore.com/api-reference/cloud/snapshots/create-snapshot.md), then [create a volume](https://docs.gcore.com/api-reference/cloud/volumes/create-volume.md) from it |
| Take snapshots on a schedule | [Snapshot schedules](https://docs.gcore.com/api-reference/cloud/snapshot-schedules/list-snapshot-policies.md) |
| Follow an operation | [Tasks](https://docs.gcore.com/api-reference/cloud/tasks/list-tasks.md) |

Examples with Python SDK, Go SDK and curl are in the guides: [Create a volume](https://docs.gcore.com/cloud/virtual-instances/volumes/create-a-volume.md), [Manage a volume](https://docs.gcore.com/cloud/virtual-instances/volumes/manage-a-volume.md), [Take a snapshot](https://docs.gcore.com/cloud/virtual-instances/snapshots/take-a-snapshot-of-your-file-system.md).

Write operations return a task ID; the volume guide says to poll the task until `state` is `FINISHED`. See [Asynchronous operations](https://docs.gcore.com/developer-tools/rest-api/async-operations.md). Lists are paginated: [Pagination](https://docs.gcore.com/developer-tools/rest-api/pagination.md).
