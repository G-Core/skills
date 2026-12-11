# Managed Kubernetes patterns

| Goal | Combine | Read |
| --- | --- | --- |
| First cluster | Network, subnet, SSH key, cluster with one pool, kubeconfig | [Create a Kubernetes cluster](https://docs.gcore.com/cloud/kubernetes/clusters/create-a-kubernetes-cluster.md), [Install kubectl and connect](https://docs.gcore.com/cloud/kubernetes/clusters/connect/install-kubectl-and-connect-to-a-kubernetes-cluster.md) |
| Scale with load | Pool minimum and maximum nodes, expander settings | [About autoscaling](https://docs.gcore.com/cloud/kubernetes/clusters/autoscaling/about-autoscaling.md), [Change autoscaling limits](https://docs.gcore.com/cloud/kubernetes/clusters/autoscaling/change-autoscaling-limits.md) |
| GPU workloads that scale | GPU pool, NVIDIA GPU Operator, KEDA | [Configure GPU autoscaling](https://docs.gcore.com/cloud/kubernetes/clusters/autoscaling/configure-gpu-autoscaling-for-kubernetes.md) |
| Expose a Service | LoadBalancer Service with annotations | [Use annotations for load balancers](https://docs.gcore.com/cloud/networking/load-balancers/use-annotations-for-load-balancers.md) |
| Ingress | nginx Ingress controller | [About networking in Kubernetes](https://docs.gcore.com/cloud/kubernetes/networking/about-networking-in-kubernetes.md), [Install nginx Ingress controller](https://docs.gcore.com/cloud/kubernetes/networking/install-and-set-up-the-nginx-ingress-controller.md) |
| Shared ReadWriteMany storage | File share and NFS StorageClass | [Configure NFS storage](https://docs.gcore.com/cloud/kubernetes/storage/configure-nfs-csi-driver-for-kubernetes.md) |
| Limited-access users | Namespace-scoped ServiceAccount and kubeconfig | [Add users with limited rights](https://docs.gcore.com/cloud/kubernetes/clusters/add-users-with-limited-rights-to-a-kubernetes-cluster.md) |
