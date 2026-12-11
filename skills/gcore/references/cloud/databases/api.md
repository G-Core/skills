# Managed PostgreSQL API

The create-to-connect flow, with Python SDK and curl examples, is in the REST API section of [Manage a PostgreSQL server](https://docs.gcore.com/cloud/managed-database-postgresql/manage-postgresql-servers.md). It needs an API token, a project ID and a region ID.

| Task | Documentation |
| --- | --- |
| List or inspect clusters (host and connection string) | [List clusters](https://docs.gcore.com/api-reference/cloud/managed-postgresql/list-postgresql-clusters.md), [get a cluster](https://docs.gcore.com/api-reference/cloud/managed-postgresql/get-postgresql-cluster.md) |
| Create a cluster | [Create a cluster](https://docs.gcore.com/api-reference/cloud/managed-postgresql/create-postgresql-cluster.md) |
| Change version or settings | [Update a cluster](https://docs.gcore.com/api-reference/cloud/managed-postgresql/update-postgresql-cluster.md) |
| Read or reset a user password | [Get credentials](https://docs.gcore.com/api-reference/cloud/managed-postgresql/get-postgresql-user-credentials.md), [regenerate credentials](https://docs.gcore.com/api-reference/cloud/managed-postgresql/regenerate-postgresql-user-credentials.md) |
| Delete a cluster | [Delete a cluster](https://docs.gcore.com/api-reference/cloud/managed-postgresql/delete-postgresql-cluster.md) |
| Follow a create, update or delete | [Get a task](https://docs.gcore.com/api-reference/cloud/tasks/get-task.md) |

Create, update and delete return task IDs; poll the task until it reports it has finished, as the guide shows. The guide also describes a one-time activation call per project and region that must precede the first cluster.
