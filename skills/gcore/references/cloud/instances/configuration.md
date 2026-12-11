# Virtual Machines configuration

Terraform provider v2 resources. Create them in this order: SSH key, then boot volume, then instance; add a placement group before the instance if it will be a member.

| Resource | Use |
| --- | --- |
| [`gcore_cloud_ssh_key`](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/cloud_ssh_key.md) | Login key referenced by the instance. |
| [`gcore_cloud_instance_image`](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/cloud_instance_image.md) | Custom image to boot from (see [Images](../images/README.md)). |
| [`gcore_cloud_volume`](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/cloud_volume.md) | Boot and data volumes (see [Volumes](../volumes/README.md)). |
| [`gcore_cloud_placement_group`](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/cloud_placement_group.md) | Affinity policy for a set of VMs. |
| [`gcore_cloud_instance`](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/cloud_instance.md) | The VM itself. |

Decide before creating:

- VM type and flavor: [Types of Virtual Machines](https://docs.gcore.com/cloud/virtual-instances/types-of-virtual-machines.md). GPU, High-frequency and Shared flavors exist only in some regions: [Create a virtual instance](https://docs.gcore.com/cloud/virtual-instances/create-an-instance.md).
- Image source, volumes, interfaces and security groups: [Create a virtual instance](https://docs.gcore.com/cloud/virtual-instances/create-an-instance.md).
- Placement policy: [About placement groups](https://docs.gcore.com/cloud/virtual-instances/placement-groups/about-placement-groups.md).
- First-boot configuration (cloud-init): [Customize the initial setup](https://docs.gcore.com/cloud/virtual-instances/customize-initial-setup-for-your-instance.md).
- Importing an existing VM: the Terraform section of [Create a virtual instance](https://docs.gcore.com/cloud/virtual-instances/create-an-instance.md).
