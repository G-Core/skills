# Networking gotchas

Read the linked page before applying a fix.

| Symptom or decision | What to do, and where it is documented |
| --- | --- |
| Changing or picking a subnet CIDR | It cannot be changed after creation, and must not overlap other subnets in the same network. [Subnets](https://docs.gcore.com/cloud/networking/create-and-manage-a-subnetwork.md) |
| Changing DHCP on an IPv6 subnet | DHCP can only be set at creation; changing it means recreating the subnet. [Subnets](https://docs.gcore.com/cloud/networking/create-and-manage-a-subnetwork.md) |
| Deleting a subnet | Not while any IP in it is in use, for example by a VM or load balancer port. [Subnets](https://docs.gcore.com/cloud/networking/create-and-manage-a-subnetwork.md) |
| Changing or disabling a subnet gateway | Can break the link between a private IP and its floating IP. [Subnets](https://docs.gcore.com/cloud/networking/create-and-manage-a-subnetwork.md) |
| Floating IP on an instance port is rejected | Needs a router with an external gateway connecting the subnet. [Floating IP](https://docs.gcore.com/cloud/networking/ip-address/create-and-configure-a-floating-ip-address.md) |
| Floating IP for sustained high traffic | Not recommended. [Floating IP](https://docs.gcore.com/cloud/networking/ip-address/create-and-configure-a-floating-ip-address.md) |
| Keeping a public IP after its interface is deleted | The IP is released; convert it to a reserved IP first to keep it. [IP types](https://docs.gcore.com/cloud/networking/ip-address/difference-between-virtual-floating-and-reserved-ip-addresses.md) |
| Reassigning or deleting a reserved IP | Detach it from every resource first. [Reserved IP](https://docs.gcore.com/cloud/networking/ip-address/create-and-configure-a-reserved-ip-address.md) |
| Static routes, detaching a subnet, deleting a router | A route's next hop must lie in an attached subnet; clear the routes before detaching that subnet or deleting the router. [Router](https://docs.gcore.com/cloud/networking/create-and-manage-a-router.md) |
| Security groups on Bare Metal; group members cannot connect | Security groups are not supported for Bare Metal servers, and members of one group no longer reach each other unless a rule allows it. [Security groups](https://docs.gcore.com/cloud/networking/add-and-configure-a-firewall.md) |
| Changing a load balancer's network interfaces | Not possible after creation. [Networks](https://docs.gcore.com/cloud/networking/create-and-manage-a-network.md) |
