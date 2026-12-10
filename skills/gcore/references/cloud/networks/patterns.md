# Networking patterns

| Goal | Combine | Read |
| --- | --- | --- |
| Private VMs that can reach the internet | Network, subnet, router with external gateway and SNAT | [Create and manage a router](https://docs.gcore.com/cloud/networking/create-and-manage-a-router.md) |
| Public address for a VM on a private subnet | Router with external gateway, then a floating IP on the instance port | [Create and configure a floating IP address](https://docs.gcore.com/cloud/networking/ip-address/create-and-configure-a-floating-ip-address.md) |
| Address that survives deleting the instance or load balancer | Reserved fixed IP, attached by port | [Create and configure a reserved IP address](https://docs.gcore.com/cloud/networking/ip-address/create-and-configure-a-reserved-ip-address.md) |
| Failover between VMs | Virtual IP shared by several ports, with a failover daemon | [Create and configure a virtual IP address](https://docs.gcore.com/cloud/networking/ip-address/create-and-configure-a-virtual-ip-vip-address.md) |
| Allow an extra address on a port | Allowed address pair | [Configure an allowed address pair](https://docs.gcore.com/cloud/networking/ip-address/configure-an-allowed-address-pair.md) |
| Restrict inbound traffic to VMs | Security group with rules, attached to the port | [Add and configure a security group](https://docs.gcore.com/cloud/networking/add-and-configure-a-firewall.md) |
| Allowlist outbound traffic at a third party | Egress address list | [Cloud egress IP addresses](https://docs.gcore.com/cloud/networking/cloud-egress-ip-addresses.md) |
