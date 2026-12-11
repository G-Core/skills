# Object Storage gotchas

Read the linked page before applying a fix.

| Symptom or decision | What to do, and where it is documented |
| --- | --- |
| Secret key not available after creating an access key | It is returned only at creation; store it then. [S3 access keys](https://docs.gcore.com/storage/manage-object-storage/manage-s3-access-keys.md) |
| Choosing read-only keys or changing key permissions | Read-only keys exist on S3 Standard only; permissions are fixed at creation. [S3 access keys](https://docs.gcore.com/storage/manage-object-storage/manage-s3-access-keys.md) |
| Enabling Object Lock | Set it when you create the bucket with an S3 client. The Gcore API and Terraform cannot set it, and it cannot be added later. Not on S3 Fast. In Compliance mode nobody can delete a locked object. [Object Lock](https://docs.gcore.com/storage/manage-object-storage/protect-objects-with-object-lock.md) |
| 403 on a bucket or file | Buckets and files are private by default. Check the credentials first. Do not make content public to fix a 403; set a public-read ACL only after the user confirms the content is public. [4xx errors](https://docs.gcore.com/storage/4xx-errors-how-to-solve-storage-issues.md) |
| Naming a bucket | The name appears in public object URLs; keep secrets out of it. [Managing buckets](https://docs.gcore.com/storage/manage-object-storage/manage-buckets-via-the-control-panel.md) |
| Deleting a storage | Permanently removes all buckets and objects. [Create and manage a storage](https://docs.gcore.com/storage/create-an-s3-or-sftp-storage.md) |
| Private bucket as CDN origin | Supports Standard storage only. [Storage as a CDN origin](https://docs.gcore.com/storage/use-storage-as-the-origin-for-your-cdn-resource.md) |
| Changing SFTP location or password | Location change replaces the storage; the password is write-only and rotates only when `password_wo_version` changes. [`gcore_storage_sftp`](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/storage_sftp.md) |
| Debugging SFTP password changes | Do not set TF_LOG=DEBUG; logs contain the password. [`gcore_storage_sftp`](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/storage_sftp.md) |
| Setting `ssh_key_ids` on SFTP storage | Replaces all existing key assignments. [SSH key management](https://docs.gcore.com/storage/manage-sftp-storage/create-and-add-an-ssh-key-to-your-storage.md) |
| Removing the bucket `policy` block | Leaves the access setting unchanged, so a public bucket stays public. Set `is_public = false` and apply before you remove the block. [`gcore_storage_object_storage_bucket`](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/storage_object_storage_bucket.md) |
| Anonymous access is wider than an IP policy intended | Use `Allow` with an `IpAddress` condition. On Gcore, `Deny` with `NotIpAddress` does not restrict traffic. Keep ACLs private and add no broader anonymous statement. [Access control](https://docs.gcore.com/storage/manage-object-storage/configure-aws-sli-s3cmd-and-aws-javascript-sdk/configure-access-control-on-s3-storage-with-aws-cli-and-s3cmd.md) |
| Creating an access key returns HTTP 409 | The storage's key limit is reached. Ask for more quota, or delete a key after confirming no client uses it. [Access keys](https://docs.gcore.com/storage/manage-object-storage/manage-s3-access-keys.md) |
