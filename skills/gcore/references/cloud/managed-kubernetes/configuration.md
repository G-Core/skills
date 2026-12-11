# Managed Kubernetes configuration

Terraform: [`gcore_cloud_k8s_cluster`](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/cloud_k8s_cluster.md) is the only resource. Pools, CNI, OIDC and add-ons are nested blocks of it, not separate resources. It needs an existing network, subnet and SSH key: create them first with the resources in [cloud/networks](../networks/README.md).

## Decisions before creating

- Kubernetes version: list the valid ones first. [Create a Kubernetes cluster](https://docs.gcore.com/cloud/kubernetes/clusters/create-a-kubernetes-cluster.md)
- CNI provider (Cilium or Calico), pod and service ranges, IPv6 dual-stack. [Create a Kubernetes cluster](https://docs.gcore.com/cloud/kubernetes/clusters/create-a-kubernetes-cluster.md)
- Order of network interfaces. [Create a Kubernetes cluster](https://docs.gcore.com/cloud/kubernetes/clusters/create-a-kubernetes-cluster.md)
- Pool type, VM or Bare Metal. [Bare Metal Kubernetes](https://docs.gcore.com/cloud/kubernetes/bare-metal-kubernetes.md)
- Pool minimum and maximum nodes, taints, labels, public IPv4, kubelet settings. [Create and configure a pool](https://docs.gcore.com/cloud/kubernetes/clusters/autoscaling/create-a-new-pool-in-cluster.md)
- Autoscaler expander and timing. [Advanced cluster autoscaler settings](https://docs.gcore.com/cloud/kubernetes/clusters/autoscaling/advanced-cluster-autoscaler-settings.md)
- OIDC authentication. [Secure Kubernetes cluster with OpenID Connect](https://docs.gcore.com/cloud/kubernetes/clusters/secure-cluster-with-oidc.md)
- Storage: [Configure NFS storage](https://docs.gcore.com/cloud/kubernetes/storage/configure-nfs-csi-driver-for-kubernetes.md) or [Create a PVC and bind to a pod](https://docs.gcore.com/cloud/kubernetes/storage/create-a-pvc-and-bind-it-to-a-pod.md).
