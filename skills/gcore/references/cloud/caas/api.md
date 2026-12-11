# Container as a Service API

The REST API sections of [Create a container](https://docs.gcore.com/cloud/caas/create-a-container.md) and [Manage containers](https://docs.gcore.com/cloud/caas/manage-containers.md) give the full flow. Calls need an API token, a project ID and a region ID.

| Task | Documentation |
| --- | --- |
| Choose a flavor | [List flavors](https://docs.gcore.com/api-reference/cloud/container-as-a-service/list-container-flavors.md) |
| Create a container | [Create a container](https://docs.gcore.com/api-reference/cloud/container-as-a-service/create-container.md) |
| Read status, endpoint, ready pods | [Get a container](https://docs.gcore.com/api-reference/cloud/container-as-a-service/get-container.md) |
| Change settings, stop or start | [Update a container](https://docs.gcore.com/api-reference/cloud/container-as-a-service/update-container.md) |
| Read logs | [Get logs](https://docs.gcore.com/api-reference/cloud/container-as-a-service/get-container-logs.md) |
| Store registry credentials for a private image | [Create a pull secret](https://docs.gcore.com/api-reference/cloud/container-as-a-service/create-pull-secret.md), [list pull secrets](https://docs.gcore.com/api-reference/cloud/container-as-a-service/list-pull-secrets.md) |
| Follow a create, update or delete | [Get a task](https://docs.gcore.com/api-reference/cloud/tasks/get-task.md) |

Create, update and delete return a task ID; poll it until it finishes ([Create a container](https://docs.gcore.com/cloud/caas/create-a-container.md)). Without access, requests fail with "the region does not offer containers" ([About container as a service](https://docs.gcore.com/cloud/caas.md)).
