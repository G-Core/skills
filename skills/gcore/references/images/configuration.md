# Images configuration

Terraform provider v2: [`gcore_cloud_instance_image`](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/cloud_instance_image.md) uploads an image from a URL. Create it before the volume or instance that boots from it. Terraform update behaviour is also covered in [Manage custom images](https://docs.gcore.com/cloud/images/manage-custom-images.md).

Decide before uploading:

- Format and the drivers and packages the image needs: [Upload a custom image](https://docs.gcore.com/cloud/images/upload-an-image-to-the-storage.md).
- Start mode (standard or quick start): the comparison table in [Upload a custom image](https://docs.gcore.com/cloud/images/upload-an-image-to-the-storage.md).
- Firmware (UEFI or BIOS), by target: same page.
- Where the file is hosted: it must be a public URL.
- What an image is: [About images](https://docs.gcore.com/cloud/images/about-images.md).
