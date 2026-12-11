# Volumes gotchas

Read the linked page before applying a fix.

| Symptom or decision | What to do, and where it is documented |
| --- | --- |
| Detaching or deleting a boot volume | Not possible while its VM exists; after the VM is deleted it is kept by default. [Volumes](https://docs.gcore.com/cloud/virtual-instances/volumes/about-volumes.md) |
| Attaching a volume to a VM | It can only be used in the same region as the VM. [Manage a volume](https://docs.gcore.com/cloud/virtual-instances/volumes/manage-a-volume.md) |
| Shrinking a volume | Size can only be increased. [Manage a volume](https://docs.gcore.com/cloud/virtual-instances/volumes/manage-a-volume.md) |
| Billing for a detached volume | It is still billed until deleted. [Manage a volume](https://docs.gcore.com/cloud/virtual-instances/volumes/manage-a-volume.md) |
| Changing a volume's type | Retype works between Standard and High IOPS SSD only. [Manage a volume](https://docs.gcore.com/cloud/virtual-instances/volumes/manage-a-volume.md) |
| Choosing a volume type | Not every type exists in every region, and SSD Low-Latency volumes do not support snapshots. [Volumes](https://docs.gcore.com/cloud/virtual-instances/volumes/about-volumes.md) |
| Snapshot cost and quota | Snapshots are billed at full volume size, and snapshot storage counts toward quotas. [Take a snapshot](https://docs.gcore.com/cloud/virtual-instances/snapshots/take-a-snapshot-of-your-file-system.md) |
| Revert to latest snapshot unavailable after a resize | Create a new volume from the snapshot. [Take a snapshot](https://docs.gcore.com/cloud/virtual-instances/snapshots/take-a-snapshot-of-your-file-system.md) |
| Old snapshots disappear | A schedule deletes its oldest snapshot when the max count is reached. [Set up automatic snapshot creation](https://docs.gcore.com/cloud/virtual-instances/snapshots/set-up-automatic-snapshot-creation.md) |
| `size` in Terraform | Required except when restoring a snapshot; removing it later does not shrink anything. [`gcore_cloud_volume`](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/cloud_volume.md) |
| First apply after import | It records `source`, `image_id` and attach settings; changing or removing them later replaces the volume and deletes its data. Check the plan, and add `prevent_destroy` to volumes that hold data. [`gcore_cloud_volume`](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/cloud_volume.md) |
