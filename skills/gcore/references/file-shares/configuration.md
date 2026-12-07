# File shares configuration

Terraform resources (provider v2). Create the share first, then its access rules.

| Resource | Use |
| --- | --- |
| [`gcore_cloud_file_share`](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/cloud_file_share.md) | The share. |
| [`gcore_cloud_file_share_access_rule`](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/cloud_file_share_access_rule.md) | One allowed IP or network with read-only or read-write access. |

## Decisions before creating

- Share type: each region has either Standard or VAST shares. VAST needs a GPU region. [Configuring file shares](https://docs.gcore.com/cloud/file-shares/configure-file-shares.md)
- Network and subnet, which cannot be changed later. Bare Metal needs a network created with the Bare Metal toggle. [Configuring file shares](https://docs.gcore.com/cloud/file-shares/configure-file-shares.md), [Create and manage a network](https://docs.gcore.com/cloud/networking/create-and-manage-a-network.md)
- Access: open to the whole subnet or restricted by custom rules. [Configuring file shares](https://docs.gcore.com/cloud/file-shares/configure-file-shares.md)
- Billing: [About file shares](https://docs.gcore.com/cloud/file-shares/about-file-shares.md).
