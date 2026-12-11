# Load Balancers

Distribute TCP, UDP or HTTP(S) traffic across VM, Bare Metal or other backends, with health checks and TLS termination. A balancer is built from a listener, a pool and pool members. TLS certificates come from [Secrets Manager](../secrets/README.md). Inside Managed Kubernetes, Services create balancers for you: see [cloud/managed-kubernetes](../managed-kubernetes/README.md). For addresses and networks see [cloud/networks](../networks/README.md).

## Start here

- [Create and configure a load balancer](https://docs.gcore.com/cloud/networking/create-and-configure-a-load-balancer.md): the full flow, portal and REST API.
- [api.md](api.md): endpoint groups and the order of calls.
- [configuration.md](configuration.md): Terraform resources, dependencies, decisions.
- [patterns.md](patterns.md): common setups.
- [gotchas.md](gotchas.md): restrictions and disruptive operations.
- [Edge Cloud docs index](https://docs.gcore.com/cloud/llms.txt): section Load balancers.
