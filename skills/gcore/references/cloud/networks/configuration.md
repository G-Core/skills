# Networking configuration

Terraform resources (provider v2). Create them in this order: network, subnet, router, then addresses and security groups.

| Resource | Use |
| --- | --- |
| [`gcore_cloud_network`](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/cloud_network.md) | The network. |
| [`gcore_cloud_network_subnet`](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/cloud_network_subnet.md) | Address range, DHCP, DNS, host routes, gateway. |
| [`gcore_cloud_network_router`](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/cloud_network_router.md) | External gateway, subnet interfaces, static routes. |
| [`gcore_cloud_reserved_fixed_ip`](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/cloud_reserved_fixed_ip.md) | Static address that outlives its instance; also used as a VIP. |
| [`gcore_cloud_floating_ip`](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/cloud_floating_ip.md) | Public address mapped to a private port. |
| [`gcore_cloud_security_group`](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/cloud_security_group.md) | Firewall group. |
| [`gcore_cloud_security_group_rule`](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/cloud_security_group_rule.md) | One rule in a group. |

## Decisions before creating

- Network type (private, public, dedicated): [Create and manage a network](https://docs.gcore.com/cloud/networking/create-and-manage-a-network.md).
- Subnet CIDR, DHCP, gateway: [Create and manage a subnet](https://docs.gcore.com/cloud/networking/create-and-manage-a-subnetwork.md).
- Whether the subnet needs internet access through a router with SNAT: [Create and manage a router](https://docs.gcore.com/cloud/networking/create-and-manage-a-router.md).
- Floating, reserved or virtual IP: [Difference between the address types](https://docs.gcore.com/cloud/networking/ip-address/difference-between-virtual-floating-and-reserved-ip-addresses.md).
- BYOIP for your own public range: [Bring Your Own IP](https://docs.gcore.com/cloud/networking/byoip.md).
