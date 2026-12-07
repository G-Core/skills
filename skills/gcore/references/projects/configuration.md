# Projects configuration

Terraform provider v2: [`gcore_cloud_project`](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/cloud_project.md). It needs no region. Create it first; other Cloud resources take its ID as `project_id`. Users, roles and quota requests have no Terraform resource here; use the portal or the API ([api.md](./api.md)).

Decide before creating:

- Project layout (teams, billing units, environments): [Create and manage projects](https://docs.gcore.com/cloud/getting-started/projects/create-a-project.md).
- Which role each person gets: [User roles and rights](https://docs.gcore.com/cloud/getting-started/projects/users/user-roles-and-rights.md).
- How to invite or change access: [Add users to a project](https://docs.gcore.com/cloud/getting-started/projects/users/add-a-new-user-to-your-project.md), [Manage user access](https://docs.gcore.com/cloud/getting-started/projects/users/manage-user-access-to-your-project.md).
- Quota in each region you will use: [Manage resource quotas](https://docs.gcore.com/cloud/getting-started/request-a-quota-increase.md).
- Cost visibility per project: [Cost reports](https://docs.gcore.com/cloud/getting-started/view-statistics-on-expenses.md).
