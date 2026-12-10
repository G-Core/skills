# Networking API

Every cloud call needs an [API token](https://docs.gcore.com/account-settings/api-tokens.md), a [project ID](https://docs.gcore.com/api-reference/cloud/projects/list-projects.md) and a [region ID](https://docs.gcore.com/api-reference/cloud/regions/list-regions.md). Write calls return a task ID, so read [Asynchronous operations and task polling](https://docs.gcore.com/developer-tools/rest-api/async-operations.md) before chaining calls. List endpoints are paginated: [Pagination](https://docs.gcore.com/developer-tools/rest-api/pagination.md).

| Task | Documentation |
| --- | --- |
| Networks and subnets | [Networks](https://docs.gcore.com/api-reference/cloud/networks.md), [create network](https://docs.gcore.com/api-reference/cloud/networks/create-network.md), [create subnet](https://docs.gcore.com/api-reference/cloud/networks/create-subnet.md) |
| Routers | [Routers](https://docs.gcore.com/api-reference/cloud/routers.md) |
| Ports, allowed address pairs | [Ports](https://docs.gcore.com/api-reference/cloud/ports.md) |
| Reserved and virtual IPs | [Reserved IPs](https://docs.gcore.com/api-reference/cloud/reserved-ips.md) |
| Floating IPs | [Floating IPs](https://docs.gcore.com/api-reference/cloud/floating-ips.md), [update (reassign)](https://docs.gcore.com/api-reference/cloud/floating-ips/update-floating-ip.md) |
| Security groups and rules | [Security groups](https://docs.gcore.com/api-reference/cloud/security-groups.md), [create group](https://docs.gcore.com/api-reference/cloud/security-groups/create-security-group.md), [create rule](https://docs.gcore.com/api-reference/cloud/security-groups/create-security-group-rule.md) |

Each guide has a REST API section with a step-by-step flow, for example [Create and manage a router](https://docs.gcore.com/cloud/networking/create-and-manage-a-router.md) and [Add and configure a security group](https://docs.gcore.com/cloud/networking/add-and-configure-a-firewall.md).
