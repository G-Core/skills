# Volumes patterns

| Want | Combine | Read |
| --- | --- | --- |
| A data disk for a VM | Regular volume in the VM's region, attached to it | [Create and configure a volume](https://docs.gcore.com/cloud/virtual-instances/volumes/create-and-configure-volumes.md), [Manage a volume](https://docs.gcore.com/cloud/virtual-instances/volumes/manage-a-volume.md) |
| More space | Resize the volume (works while attached to a running VM) | [Manage a volume](https://docs.gcore.com/cloud/virtual-instances/volumes/manage-a-volume.md) |
| Switch between Standard and High IOPS SSD | Retype | [Manage a volume](https://docs.gcore.com/cloud/virtual-instances/volumes/manage-a-volume.md) |
| Back up a disk | Snapshot, stopping the VM first for consistency | [Take a snapshot](https://docs.gcore.com/cloud/virtual-instances/snapshots/take-a-snapshot-of-your-file-system.md) |
| Regular backups | Snapshot schedule with max count and retention | [Set up automatic snapshot creation](https://docs.gcore.com/cloud/virtual-instances/snapshots/set-up-automatic-snapshot-creation.md) |
| Clone a VM or restore a disk | Volume or VM created from a snapshot | [Take a snapshot](https://docs.gcore.com/cloud/virtual-instances/snapshots/take-a-snapshot-of-your-file-system.md) |
| Reuse a golden boot disk | Image created from a boot volume | [Manage a volume](https://docs.gcore.com/cloud/virtual-instances/volumes/manage-a-volume.md), [Images](../images/README.md) |
