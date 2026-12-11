# Bare Metal API

The cloud API reference is at [docs.gcore.com/api-reference/cloud](https://docs.gcore.com/api-reference/cloud.md). Calls need a project ID and a region ID: [cloud/projects](https://docs.gcore.com/api-reference/cloud/projects/list-projects.md), [regions](https://docs.gcore.com/api-reference/cloud/regions/list-regions.md).

| Task | Documentation |
| --- | --- |
| Order, list, rebuild, rename or delete a server | [Bare Metal](https://docs.gcore.com/api-reference/cloud/bare-metal/list-bare-metal-servers.md) |
| Choose an image, including a custom one | [Images](https://docs.gcore.com/api-reference/cloud/images/list-images.md) |
| Find the login key | [SSH keys](https://docs.gcore.com/api-reference/cloud/ssh-keys/list-ssh-keys.md) |
| Check quota before ordering | [Quotas](https://docs.gcore.com/api-reference/cloud/quotas/get-all-quotas.md) |
| Follow an operation | [Tasks](https://docs.gcore.com/api-reference/cloud/tasks/list-tasks.md) |

The create guide's REST section lists flavors first and says to pick one whose `capacity` is above zero, then create the public port and the server: [Create a Bare Metal server](https://docs.gcore.com/cloud/bare-metal-servers/create-a-bare-metal-server.md). Manage operations (power, rebuild, rename, delete) with Python SDK, Go SDK and curl examples: [Manage a Bare Metal server](https://docs.gcore.com/cloud/bare-metal-servers/manage-a-bare-metal-server.md).

Write operations return a task ID to poll: [Asynchronous operations](https://docs.gcore.com/developer-tools/rest-api/async-operations.md). Lists are paginated: [Pagination](https://docs.gcore.com/developer-tools/rest-api/pagination.md).
