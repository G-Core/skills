# Images gotchas

Read the linked page before applying a fix.

| Symptom or decision | What to do, and where it is documented |
| --- | --- |
| Deleting an image used with Instance quick start | It cannot be deleted while instances created from it are active. [Upload a custom image](https://docs.gcore.com/cloud/images/upload-an-image-to-the-storage.md) |
| Deleting an image | Deletion is permanent. [Manage custom images](https://docs.gcore.com/cloud/images/manage-custom-images.md) |
| Changing `url`, `os_version`, `name` or `tags` in Terraform | `url` or `os_version` destroys and re-uploads the image, so its ID changes and references must be updated; `name` and `tags` update in place. [Upload a custom image](https://docs.gcore.com/cloud/images/upload-an-image-to-the-storage.md) |
| Image for Bare Metal or GPU Bare Metal | These support UEFI only. [Upload a custom image](https://docs.gcore.com/cloud/images/upload-an-image-to-the-storage.md) |
| Building your own image | It needs VirtIO SCSI drivers and `cloud-init` installed before upload. [Upload a custom image](https://docs.gcore.com/cloud/images/upload-an-image-to-the-storage.md) |
| Sharing an uploaded image | It is `shared`: visible within the project and region, not public. [Upload a custom image](https://docs.gcore.com/cloud/images/upload-an-image-to-the-storage.md) |
| SSH login fails on a custom image | It may use a different default username than Gcore images. [Troubleshoot SSH](https://docs.gcore.com/cloud/virtual-instances/troubleshooting/troubleshoot-issues-with-ssh-connection.md) |
