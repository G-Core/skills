# Managed Kubernetes gotchas

Read the linked page before applying a fix.

| Symptom or decision | What to do, and where it is documented |
| --- | --- |
| Changing the CNI provider of an existing cluster | It cannot be changed after the cluster is created. [Create](https://docs.gcore.com/cloud/kubernetes/clusters/create-a-kubernetes-cluster.md) |
| Nodes unreachable; network interface order | Interfaces are assigned in order at creation and the order cannot change; a wrong order can make nodes unreachable. [Create](https://docs.gcore.com/cloud/kubernetes/clusters/create-a-kubernetes-cluster.md) |
| Choosing the cluster CIDR | It must avoid the ranges reserved for internal use. [Create](https://docs.gcore.com/cloud/kubernetes/clusters/create-a-kubernetes-cluster.md) |
| Enabling IPv6 dual-stack | It needs at least one pool with a public IPv4 address. [Create](https://docs.gcore.com/cloud/kubernetes/clusters/create-a-kubernetes-cluster.md) |
| Changing advanced pool settings or a pool's public IPv4 option | They cannot change after creation; create a new pool. [Pool](https://docs.gcore.com/cloud/kubernetes/clusters/autoscaling/create-a-new-pool-in-cluster.md) |
| Upgrading a cluster; API unstable during upgrade | Upgrades go one minor version at a time with a rolling node replacement; API access may be unstable for several minutes. [Upgrade](https://docs.gcore.com/cloud/kubernetes/clusters/upgrade.md) |
| Downgrading a cluster | Downgrade is only one patch version down. [Upgrade](https://docs.gcore.com/cloud/kubernetes/clusters/upgrade.md) |
| Storing data on Bare Metal worker nodes | Nodes can be deleted and recreated; keep data in a storage service. [Bare Metal](https://docs.gcore.com/cloud/kubernetes/bare-metal-kubernetes.md) |
| Changing a load balancer's type annotation | It cannot be changed after creation. [Annotations](https://docs.gcore.com/cloud/networking/load-balancers/use-annotations-for-load-balancers.md) |
| Stale file handle errors after resizing a mounted NFS share | Resizing a mounted share causes them; scale workloads down first. [Resize](https://docs.gcore.com/cloud/file-shares/resize-file-shares-for-kubernetes.md) |
| Choosing VAST storage | It is only offered in GPU regions. [Create](https://docs.gcore.com/cloud/kubernetes/clusters/create-a-kubernetes-cluster.md) |
| A node is stuck in Not Ready | Check conditions and kubelet logs. [Troubleshooting](https://docs.gcore.com/cloud/kubernetes/troubleshooting-not-ready-state.md) |
| Relying on cluster data surviving an account suspension | After suspension, nodes, their local data and attached volumes can be deleted without further notice; keep backups outside the account. [Data deletion](https://docs.gcore.com/account-settings/billing/data-deletion.md) |
| Deleting a LoadBalancer Service that has a floating IP | The IP is kept unless `loadbalancer.gcore.com/floating-ip-cleanup` is `true` on the Service before deletion; set it only for an IP you mean to release. [Annotations](https://docs.gcore.com/cloud/networking/load-balancers/use-annotations-for-load-balancers.md) |
| Load balancer listener or pool timeout stays after its annotation is removed | The previously set value persists; set the timeout you want explicitly on the Service. [Annotations](https://docs.gcore.com/cloud/networking/load-balancers/use-annotations-for-load-balancers.md) |
