# File shares

Shared NFS storage mounted by several VMs, Bare Metal servers or Kubernetes pods at once. See [About file shares](https://docs.gcore.com/cloud/file-shares/about-file-shares.md) for how it differs from object storage. For one disk per instance use [Volumes](../volumes/README.md); for Kubernetes persistent volumes with ReadWriteMany see [Managed Kubernetes](../k8s/README.md). Network setup is in [cloud/networks](../networks/README.md).

## Start here

- [Configuring file shares](https://docs.gcore.com/cloud/file-shares/configure-file-shares.md): Standard NFS and VAST shares, access, mounting, resizing.
- [api.md](api.md): endpoint groups for shares and access rules.
- [configuration.md](configuration.md): Terraform resources and decisions.
- [patterns.md](patterns.md): common setups.
- [gotchas.md](gotchas.md): type, network and resize restrictions.
- [Edge Cloud docs index](https://docs.gcore.com/cloud/llms.txt): section File shares.
