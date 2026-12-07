# Load Balancers gotchas

Read the linked page before applying a fix.

| Symptom or decision | What to do, and where it is documented |
| --- | --- |
| Choosing the flavor on create | Use the flavor name, not the ID; flavors differ per region. [Create](https://docs.gcore.com/cloud/networking/create-and-configure-a-load-balancer.md) |
| Changing the network of a balancer | Interfaces cannot be changed; recreate it. [Network](https://docs.gcore.com/cloud/networking/create-and-manage-a-network.md) |
| VM or Bare Metal members | Must be in the load balancer's region. [Create](https://docs.gcore.com/cloud/networking/create-and-configure-a-load-balancer.md) |
| Members show `NO_MONITOR`, never removed when unhealthy | Happens without a health monitor. [Create](https://docs.gcore.com/cloud/networking/create-and-configure-a-load-balancer.md) |
| Changing the health monitor type | Cannot be changed once created. [Terraform](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/cloud_load_balancer_pool_health_monitor.md) |
| Attaching a pool to a Prometheus listener | Not possible. [Create](https://docs.gcore.com/cloud/networking/create-and-configure-a-load-balancer.md) |
| PROXY protocol on a pool fails connections | It needs a TCP listener and a backend that parses it. [Create](https://docs.gcore.com/cloud/networking/create-and-configure-a-load-balancer.md) |
| Second listener on the same port | Listeners cannot share a protocol family and port; HTTP 80 conflicts with TCP 80. [Manage](https://docs.gcore.com/cloud/networking/load-balancers/manage-load-balancers.md) |
| Changing flavor or running failover | Drops current connections. [Manage](https://docs.gcore.com/cloud/networking/load-balancers/manage-load-balancers.md) |
| Deleting a listener with a shared pool | With the default-pool delete option, the pool is deleted for other listeners. [Create](https://docs.gcore.com/cloud/networking/create-and-configure-a-load-balancer.md) |
| Deleting a secret used by a listener | Cannot be deleted; delete listener first. [Certificates](https://docs.gcore.com/cloud/networking/load-balancers/add-certificates-to-load-balancer.md) |
| mTLS between clients and the balancer | Not supported. [mTLS](https://docs.gcore.com/cloud/networking/load-balancers/configure-mtls-authentication.md) |
| Renaming the logging namespace | Cannot be changed after creation. [Logs](https://docs.gcore.com/cloud/networking/load-balancers/logging-for-load-balancers.md) |
