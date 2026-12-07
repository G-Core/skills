# Managed Kubernetes

Managed clusters with worker node pools on virtual machines or Bare Metal, autoscaling and Gcore-integrated load balancers and storage. See [About Gcore Managed Kubernetes](https://docs.gcore.com/cloud/kubernetes/about-gcore-kubernetes.md) for what Gcore runs and what you run. Cluster networking uses [networking](../networking/README.md), Services of type LoadBalancer create [load balancers](../load-balancers/README.md), and shared volumes use [file shares](../file-shares/README.md).

## Start here

- [Create a Kubernetes cluster](https://docs.gcore.com/cloud/kubernetes/clusters/create-a-kubernetes-cluster.md): pools, CNI, networking, portal and REST API.
- [api.md](./api.md): endpoint groups for clusters, pools and kubeconfig.
- [configuration.md](./configuration.md): the Terraform resource and decisions that cannot be changed later.
- [patterns.md](./patterns.md): common setups.
- [gotchas.md](./gotchas.md): immutable settings and upgrade rules.
- [Edge Cloud docs index](https://docs.gcore.com/cloud/llms.txt): sections Managed Kubernetes, Clusters, Connect, Autoscaling.
