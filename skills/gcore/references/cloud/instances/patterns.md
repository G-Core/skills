# Virtual Machines patterns

| Goal | Combine | Read |
| --- | --- | --- |
| A Linux VM reachable over SSH | SSH key, public interface, default security group, instance | [Create a virtual instance](https://docs.gcore.com/cloud/virtual-instances/create-an-instance.md), [Establish SSH connection](https://docs.gcore.com/cloud/virtual-instances/connect/establish-ssh-connection-to-an-instance.md) |
| Configure packages, users or network at first boot | Instance with `user_data` (cloud-init) | [Customize the initial setup](https://docs.gcore.com/cloud/virtual-instances/customize-initial-setup-for-your-instance.md) |
| Survive a host failure | Anti-affinity placement group, several VMs in it | [About placement groups](https://docs.gcore.com/cloud/virtual-instances/placement-groups/about-placement-groups.md), [Configure a placement group](https://docs.gcore.com/cloud/virtual-instances/placement-groups/configure-a-placement-group.md) |
| Low latency between VMs | Affinity placement group | [About placement groups](https://docs.gcore.com/cloud/virtual-instances/placement-groups/about-placement-groups.md) |
| High network throughput | Network optimised flavor | [Types of Virtual Machines](https://docs.gcore.com/cloud/virtual-instances/types-of-virtual-machines.md) |
| Extra disk with backups | Data volume plus snapshot schedule | [Volumes](../volumes/README.md), [Set up automatic snapshot creation](https://docs.gcore.com/cloud/virtual-instances/snapshots/set-up-automatic-snapshot-creation.md) |
