# Load Balancers API

Calls need an API token, a project ID and a region ID, and write calls return a task ID: see [Asynchronous operations and task polling](https://docs.gcore.com/developer-tools/rest-api/async-operations.md). The REST API section of [Create and configure a load balancer](https://docs.gcore.com/cloud/networking/create-and-configure-a-load-balancer.md) walks the whole sequence.

| Task | Documentation |
| --- | --- |
| Overview of all endpoints | [Load balancers API](https://docs.gcore.com/api-reference/cloud/load-balancers.md) |
| Pick a flavor in the region | [List flavors](https://docs.gcore.com/api-reference/cloud/load-balancers/list-load-balancer-flavors.md) |
| Create the balancer | [Create load balancer](https://docs.gcore.com/api-reference/cloud/load-balancers/create-load-balancer.md) |
| Add a listener | [Create listener](https://docs.gcore.com/api-reference/cloud/load-balancers/create-load-balancer-listener.md) |
| Add a pool | [Create pool](https://docs.gcore.com/api-reference/cloud/load-balancers/create-load-balancer-pool.md) |
| Add backends | [Create pool member](https://docs.gcore.com/api-reference/cloud/load-balancers/create-load-balancer-pool-member.md) |
| Health checks | [Create health monitor](https://docs.gcore.com/api-reference/cloud/load-balancers/create-load-balancer-pool-health-monitor.md) |
| Resize or fail over | [Resize](https://docs.gcore.com/api-reference/cloud/load-balancers/resize-load-balancer.md), [failover](https://docs.gcore.com/api-reference/cloud/load-balancers/failover-load-balancer.md) |
| Status and metrics | [Get status](https://docs.gcore.com/api-reference/cloud/load-balancers/get-load-balancer-status.md), [get metrics](https://docs.gcore.com/api-reference/cloud/load-balancers/get-load-balancer-metrics.md) |
| Shared pools, bulk pool changes | The guides say these are available through the API only: [Manage load balancers](https://docs.gcore.com/cloud/networking/load-balancers/manage-load-balancers.md) |
