# Virtual Machines API

The cloud API reference is at [docs.gcore.com/api-reference/cloud](https://docs.gcore.com/api-reference/cloud.md). Most calls need a project ID and a region ID; list them with [cloud/projects](https://docs.gcore.com/api-reference/cloud/projects/list-projects.md) and [regions](https://docs.gcore.com/api-reference/cloud/regions/list-regions.md).

| Task | Documentation |
| --- | --- |
| Create, resize, or change interfaces of an instance | Instances: [create](https://docs.gcore.com/api-reference/cloud/instances/create-instance.md), [list](https://docs.gcore.com/api-reference/cloud/instances/list-instances.md), [resize](https://docs.gcore.com/api-reference/cloud/instances/resize-instance.md), [attach interface](https://docs.gcore.com/api-reference/cloud/instances/attach-interface.md) |
| Pick the boot image | [Images](https://docs.gcore.com/api-reference/cloud/images/list-images.md) |
| Store the login key | [SSH keys](https://docs.gcore.com/api-reference/cloud/ssh-keys/list-ssh-keys.md) |
| Spread or co-locate VMs | [Placement groups](https://docs.gcore.com/api-reference/cloud/placement-groups/list-placement-groups.md) |
| Follow a write operation | [Tasks](https://docs.gcore.com/api-reference/cloud/tasks/list-tasks.md) |
| Check `status` and `vm_state` | [Check the operational status](https://docs.gcore.com/cloud/virtual-instances/check-the-operational-status-of-your-instance.md) |

Write operations return a task ID. Poll the task until it finishes, then read the new resource ID: [Asynchronous operations](https://docs.gcore.com/developer-tools/rest-api/async-operations.md). List endpoints are paginated: [Pagination](https://docs.gcore.com/developer-tools/rest-api/pagination.md). Authentication: [Authenticate to the Gcore API](https://docs.gcore.com/developer-tools/rest-api/authentication.md).

The create-instance guide lists images and flavors first, then creates the instance, and gives Python SDK, Go SDK and curl: [Create a virtual instance](https://docs.gcore.com/cloud/virtual-instances/create-an-instance.md). Basic VMs use region-less endpoints; see [Types of Virtual Machines](https://docs.gcore.com/cloud/virtual-instances/types-of-virtual-machines.md).
