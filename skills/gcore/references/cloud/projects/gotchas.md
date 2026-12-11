# Projects gotchas

Read the linked page before applying a fix.

| Symptom or decision | What to do, and where it is documented |
| --- | --- |
| Deleting a project | It permanently removes every resource in it. Confirm with the user first; in Terraform, add `lifecycle { prevent_destroy = true }` to the project. [Create and manage projects](https://docs.gcore.com/cloud/getting-started/projects/create-a-project.md) |
| Deleting the default project | It cannot be deleted. [Create and manage projects](https://docs.gcore.com/cloud/getting-started/projects/create-a-project.md) |
| Naming a project | The name has format rules and cannot end with a hyphen. [Create and manage projects](https://docs.gcore.com/cloud/getting-started/projects/create-a-project.md) |
| Inviting a user | Only Client Administrators and Project Administrators can invite users. [Add users to a project](https://docs.gcore.com/cloud/getting-started/projects/users/add-a-new-user-to-your-project.md) |
| A user cannot create, edit or delete resources | Project Observers cannot. [User roles and rights](https://docs.gcore.com/cloud/getting-started/projects/users/user-roles-and-rights.md) |
| Requesting a quota increase | Raising one quota can add a dependent quota to the request; more than a set number of open requests is refused. [Manage resource quotas](https://docs.gcore.com/cloud/getting-started/request-a-quota-increase.md) |
| GPU bare metal has quota headroom but no hardware | Headroom does not mean hardware is available; check flavors first. [Manage resource quotas](https://docs.gcore.com/cloud/getting-started/request-a-quota-increase.md) |
| Cannot create a new resource of a type | When usage equals the limit, no new resource of that type can be created. [Manage resource quotas](https://docs.gcore.com/cloud/getting-started/request-a-quota-increase.md) |
