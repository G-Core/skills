# Load Balancers patterns

| Goal | Combine | Read |
| --- | --- | --- |
| Plain HTTP across several VMs | Balancer, HTTP listener, pool, members, health monitor | [Create and configure a load balancer](https://docs.gcore.com/cloud/networking/create-and-configure-a-load-balancer.md) |
| HTTPS with TLS termination | Secret holding the certificate, Terminated HTTPS listener | [Configure secrets for HTTPS load balancer](https://docs.gcore.com/cloud/secrets-manager/upload-a-pkcs12-file.md) |
| Several domains on one listener | Several secrets with SNI | [Add TLS certificates to a load balancer](https://docs.gcore.com/cloud/networking/load-balancers/add-certificates-to-load-balancer.md) |
| TLS to the backends | Server and CA certificates | [Configure mutual TLS authentication](https://docs.gcore.com/cloud/networking/load-balancers/configure-mtls-authentication.md) |
| Stable public address | Balancer plus a floating or reserved IP | [Floating IP](https://docs.gcore.com/cloud/networking/ip-address/create-and-configure-a-floating-ip-address.md) |
| Balancer for a Kubernetes Service | Service annotations | [Use annotations for load balancers](https://docs.gcore.com/cloud/networking/load-balancers/use-annotations-for-load-balancers.md) |
| Metrics and access logs | Prometheus listener, logging | [Monitoring for load balancers](https://docs.gcore.com/cloud/networking/load-balancers/monitoring-for-load-balancers.md) |
