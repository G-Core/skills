# Volumes configuration

Terraform provider v2 resources. Create the volume first, then the snapshot; attach a volume by setting `instance_id_to_attach_to` on it, or reference it from the instance. Changing `instance_id_to_attach_to` later replaces the volume, so attach volumes with data from the instance.

- [`gcore_cloud_volume`](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/cloud_volume.md): boot or data volume; can attach, resize and retype; supports import.
- [`gcore_cloud_volume_snapshot`](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/cloud_volume_snapshot.md): point-in-time copy of a volume. Restore by creating a volume with `source` set to snapshot.

Decide before creating:

- Volume type, and which types exist in your region: [Volumes](https://docs.gcore.com/cloud/virtual-instances/volumes/about-volumes.md). The `type_name` values are listed in [Create a volume](https://docs.gcore.com/cloud/virtual-instances/volumes/create-a-volume.md).
- Source: new, image, or snapshot. The size rule is in [Create a volume](https://docs.gcore.com/cloud/virtual-instances/volumes/create-a-volume.md).
- Region: a volume can only be used in the region of its VM: [Manage a volume](https://docs.gcore.com/cloud/virtual-instances/volumes/manage-a-volume.md).
- Backup schedule and retention: [Set up automatic snapshot creation](https://docs.gcore.com/cloud/virtual-instances/snapshots/set-up-automatic-snapshot-creation.md). The guide covers the portal and the API.
- Quota: [Manage resource quotas](https://docs.gcore.com/cloud/getting-started/request-a-quota-increase.md).
