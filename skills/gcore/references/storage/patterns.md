# Object Storage patterns

| Goal | Combine | Read |
| --- | --- | --- |
| Store files from an app | S3 storage, bucket, access key, S3 client | [Connect AWS CLI, S3cmd and SDK](https://docs.gcore.com/storage/manage-object-storage/configure-aws-sli-s3cmd-and-aws-javascript-sdk/connect-aws-cli-s3cmd-and-aws-sdk.md) |
| Serve a website's files | Bucket, CDN resource with the bucket as origin | [Storage as a CDN origin](https://docs.gcore.com/storage/use-storage-as-the-origin-for-your-cdn-resource.md) |
| Give a service read-only access | Read-only access key on S3 Standard | [S3 access keys](https://docs.gcore.com/storage/manage-object-storage/manage-s3-access-keys.md) |
| Delete old objects automatically | Bucket lifecycle rule | [Automatic object removal](https://docs.gcore.com/storage/manage-object-storage/configure-aws-sli-s3cmd-and-aws-javascript-sdk/remove-objects-from-a-bucket-automatically-with-aws-cli.md) |
| Share a private file for a while | Temporary link | [Temporary links](https://docs.gcore.com/storage/manage-object-storage/configure-aws-sli-s3cmd-and-aws-javascript-sdk/generate-temporary-links-to-files-with-aws-cli-and-s3cmd.md) |
| Let a partner upload over SFTP | SFTP storage, SSH key | [Create a storage](https://docs.gcore.com/storage/create-an-s3-or-sftp-storage.md), [SSH key management](https://docs.gcore.com/storage/manage-sftp-storage/create-and-add-an-ssh-key-to-your-storage.md) |
| Keep objects undeletable for a period | Bucket created with Object Lock by an S3 client, not Terraform; import it into Terraform afterwards if needed | [Object Lock](https://docs.gcore.com/storage/manage-object-storage/protect-objects-with-object-lock.md) |
