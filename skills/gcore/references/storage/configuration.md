# Object Storage configuration

Terraform provider v2 manages storage. Create the storage first, then buckets and keys in it. SFTP storage is separate from S3.

| Resource | Use |
| --- | --- |
| [`gcore_storage_object_storage`](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/storage_object_storage.md) | S3 storage in a location. |
| [`gcore_storage_object_storage_bucket`](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/storage_object_storage_bucket.md) | Bucket with CORS, lifecycle and public policy. |
| [`gcore_storage_access_key`](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/storage_access_key.md) | Extra read-write or read-only key. |
| [`gcore_storage_ssh_key`](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/storage_ssh_key.md) | Public key for SFTP; create before the SFTP storage. |
| [`gcore_storage_sftp`](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/storage_sftp.md) | SFTP storage, password or SSH keys. |

Decide before creating:

- Type and location: [storage types](https://docs.gcore.com/storage/create-an-s3-or-sftp-storage.md); the location cannot change for SFTP without replacing the storage.
- Key permissions: [access keys](https://docs.gcore.com/storage/manage-object-storage/manage-s3-access-keys.md).
- Object Lock: [Object Lock](https://docs.gcore.com/storage/manage-object-storage/protect-objects-with-object-lock.md) is set only at bucket creation, through an S3 client. The bucket resource cannot set it.
- Public or private bucket: [buckets](https://docs.gcore.com/storage/manage-object-storage/manage-buckets-via-the-control-panel.md).
