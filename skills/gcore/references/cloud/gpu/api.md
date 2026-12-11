# GPU Cloud API

GPU clusters are in the [Edge Cloud API reference](https://docs.gcore.com/api-reference/cloud.md). Calls need a project and a region, plus an [API token](https://docs.gcore.com/account-settings/api-tokens.md).

| Task | Documentation |
| --- | --- |
| Virtual GPU clusters, disks and images | [GPU Virtual](https://docs.gcore.com/api-reference/cloud/gpu-virtual/list-virtual-gpu-clusters.md) |
| Bare metal GPU clusters | [GPU Bare Metal](https://docs.gcore.com/api-reference/cloud/gpu-bare-metal/list-bare-metal-gpu-clusters.md) |
| Check GPU prices | [Pricing](https://docs.gcore.com/api-reference/cloud/pricing/list-gpu-prices.md) |
| Check regions and quotas | [Regions](https://docs.gcore.com/api-reference/cloud/regions/list-regions.md) and [Quotas](https://docs.gcore.com/api-reference/cloud/quotas/get-all-quotas.md) |
| Follow a started operation | [Tasks](https://docs.gcore.com/api-reference/cloud/tasks/list-tasks.md) |

Most write operations are asynchronous and return task IDs to poll; see [Asynchronous operations](https://docs.gcore.com/developer-tools/rest-api/async-operations.md) and the note in [Manage a Bare Metal GPU cluster](https://docs.gcore.com/edge-ai/ai-infrastructure/manage-a-bare-metal-gpu-cluster.md). List calls take `limit` and `offset` ([Pagination](https://docs.gcore.com/developer-tools/rest-api/pagination.md)). Spot capacity is checked through an availability call first: [Spot Bare Metal GPU](https://docs.gcore.com/edge-ai/ai-infrastructure/spot-bare-metal-gpu.md).
