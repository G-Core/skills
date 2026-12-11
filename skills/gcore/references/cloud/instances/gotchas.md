# Virtual Machines gotchas

Read the linked page before applying a fix.

| Symptom or decision | What to do, and where it is documented |
| --- | --- |
| Changing `user_data` on an existing instance | It runs on first boot only; a change applies only when the instance is recreated. In Terraform, check whether the plan replaces the instance. [Customize the initial setup](https://docs.gcore.com/cloud/virtual-instances/customize-initial-setup-for-your-instance.md) |
| Creating a Windows instance | It needs a password; the request accepts `password` or `user_data`, not both. [Create a virtual instance](https://docs.gcore.com/cloud/virtual-instances/create-an-instance.md) |
| Boot volume remains after removing the instance from Terraform | It is not deleted; remove the `gcore_cloud_volume` as well. [Create a virtual instance](https://docs.gcore.com/cloud/virtual-instances/create-an-instance.md) |
| Password login on a private-subnet-only instance | Enable DHCP in the subnet. [Create a virtual instance](https://docs.gcore.com/cloud/virtual-instances/create-an-instance.md) |
| Access blocked with several subnets | Keep only one routable, or default gateway conflicts block access. [Create a virtual instance](https://docs.gcore.com/cloud/virtual-instances/create-an-instance.md) |
| Changing a placement group's `name` or `policy` | Both are immutable; changing either recreates it and members lose their constraint. [Configure a placement group](https://docs.gcore.com/cloud/virtual-instances/placement-groups/configure-a-placement-group.md) |
| Moving a VM between placement groups | A VM belongs to at most one group, and moving it leaves a gap with no constraint. [About placement groups](https://docs.gcore.com/cloud/virtual-instances/placement-groups/about-placement-groups.md) |
| Root SSH login fails | It is disabled on Gcore images; use the image's default user. [Troubleshoot SSH](https://docs.gcore.com/cloud/virtual-instances/troubleshooting/troubleshoot-issues-with-ssh-connection.md) |
| Adding a public SSH key | Once added it is shared with all users of the project. Do not add a key that only one person should use. [Configure and manage SSH keys](https://docs.gcore.com/cloud/virtual-instances/connect/connect-to-your-instance-via-ssh.md) |
| Resize is rejected | A resize needing more CPU than the regional quota allows is rejected. [Create a virtual instance](https://docs.gcore.com/cloud/virtual-instances/create-an-instance.md) |
