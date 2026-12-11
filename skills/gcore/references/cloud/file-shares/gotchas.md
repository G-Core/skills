# File shares gotchas

Read the linked page before applying a fix.

| Symptom or decision | What to do, and where it is documented |
| --- | --- |
| Choosing Standard or VAST for a region | A region has either Standard or VAST shares, not both; VAST is only in GPU regions. [Configuring file shares](https://docs.gcore.com/cloud/file-shares/configure-file-shares.md) |
| Access rules or a `network` block on a VAST share | VAST shares always use read/write access and take no access rules; Terraform sets no `network` block for them. [Configuring file shares](https://docs.gcore.com/cloud/file-shares/configure-file-shares.md), [Terraform resource](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/cloud_file_share.md) |
| Changing the network or subnet of a share | It replaces the share and deletes its data. Confirm with the user first. [Terraform resource](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/cloud_file_share.md) |
| Stale file handle errors after resizing a Standard share | Unmount a Standard share before resizing; a live resize breaks mounts. VAST can resize while mounted. [Configuring file shares](https://docs.gcore.com/cloud/file-shares/configure-file-shares.md) |
| Downsizing a Standard share used by Kubernetes | It is not supported; the new size must be larger. [Resize for Kubernetes](https://docs.gcore.com/cloud/file-shares/resize-file-shares-for-kubernetes.md) |
| Bare Metal server joins a new network | Update its OS network settings by hand. [Configuring file shares](https://docs.gcore.com/cloud/file-shares/configure-file-shares.md) |
| The VAST network is not in the network list | It appears only after the share exists and is not listed under general networks. [Configuring file shares](https://docs.gcore.com/cloud/file-shares/configure-file-shares.md) |
| Before creating shares | Check quotas for share count and size first. [Configuring file shares](https://docs.gcore.com/cloud/file-shares/configure-file-shares.md) |
