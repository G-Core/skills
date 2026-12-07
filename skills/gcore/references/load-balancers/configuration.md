# Load Balancers configuration

Terraform resources (provider v2), in dependency order. The [Terraform section of the creation guide](https://docs.gcore.com/cloud/networking/create-and-configure-a-load-balancer.md) shows them together.

| Resource | Use |
| --- | --- |
| [`gcore_cloud_load_balancer`](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/cloud_load_balancer.md) | The balancer and its VIP. |
| [`gcore_cloud_load_balancer_listener`](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/cloud_load_balancer_listener.md) | Protocol and port; needs the balancer. Terminated HTTPS takes a secret. |
| [`gcore_cloud_load_balancer_pool`](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/cloud_load_balancer_pool.md) | Backend group; needs the balancer or a listener. |
| [`gcore_cloud_load_balancer_pool_member`](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/cloud_load_balancer_pool_member.md) | One backend address and port; needs the pool. |
| [`gcore_cloud_load_balancer_pool_health_monitor`](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/cloud_load_balancer_pool_health_monitor.md) | Health check for a pool. |

A public address uses the `gcore_cloud_floating_ip` or reserved IP resources from [networking](../networking/README.md); an HTTPS certificate uses `gcore_cloud_secret` from [secrets-manager](../secrets-manager/README.md).

## Decisions before creating

- Flavor, network, and L2 or L3 connectivity to members: [Create and configure a load balancer](https://docs.gcore.com/cloud/networking/create-and-configure-a-load-balancer.md).
- Public or private VIP, and whether to keep the VIP address across recreation with a reserved IP: [Reserved IP](https://docs.gcore.com/cloud/networking/ip-address/create-and-configure-a-reserved-ip-address.md).
- Protocol per listener (TCP, UDP, HTTP, Terminated HTTPS): [Manage load balancers](https://docs.gcore.com/cloud/networking/load-balancers/manage-load-balancers.md).
- Logging and monitoring: [Logging](https://docs.gcore.com/cloud/networking/load-balancers/logging-for-load-balancers.md), [Monitoring](https://docs.gcore.com/cloud/networking/load-balancers/monitoring-for-load-balancers.md).
