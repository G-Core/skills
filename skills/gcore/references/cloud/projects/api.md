# Projects API

The cloud API reference is at [docs.gcore.com/api-reference/cloud](https://docs.gcore.com/api-reference/cloud.md). Most Cloud calls need a project and a region.

| Task | Documentation |
| --- | --- |
| Create, list, update, delete projects | Projects: [create](https://docs.gcore.com/api-reference/cloud/projects/create-project.md), [list](https://docs.gcore.com/api-reference/cloud/projects/list-projects.md), [update](https://docs.gcore.com/api-reference/cloud/projects/update-project.md), [delete](https://docs.gcore.com/api-reference/cloud/projects/delete-project.md) |
| Find region IDs | [Regions](https://docs.gcore.com/api-reference/cloud/regions/list-regions.md) |
| Read limits and requests to raise them | [Quotas](https://docs.gcore.com/api-reference/cloud/quotas/get-all-quotas.md) |
| See who has which role | [User role assignments](https://docs.gcore.com/api-reference/cloud/user-role-assignments/list-role-assignments.md) |
| Read an audit log of changes | [User actions](https://docs.gcore.com/api-reference/cloud/user-actions/list-user-actions.md) |
| Follow an asynchronous operation | [Tasks](https://docs.gcore.com/api-reference/cloud/tasks/list-tasks.md) |

Projects are account-level, so no region is needed to create or manage them; an update takes effect immediately with no task to poll. Both points are in [Create and manage projects](https://docs.gcore.com/cloud/getting-started/projects/create-a-project.md).

Quota checks need the region ID and the account client ID: [Manage resource quotas](https://docs.gcore.com/cloud/getting-started/request-a-quota-increase.md). Authentication: [Authenticate to the Gcore API](https://docs.gcore.com/developer-tools/rest-api/authentication.md). Lists are paginated: [Pagination](https://docs.gcore.com/developer-tools/rest-api/pagination.md).
