# Bare Metal configuration

Terraform provider v2: [`gcore_cloud_baremetal_server`](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/cloud_baremetal_server.md). Create the SSH key ([`gcore_cloud_ssh_key`](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/cloud_ssh_key.md)) and, if you use one, the custom image ([`gcore_cloud_instance_image`](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/cloud_instance_image.md)) first. The server then references them. Importing and rebuilding are covered in [Manage a Bare Metal server](https://docs.gcore.com/cloud/bare-metal-servers/manage-a-bare-metal-server.md).

Decide before creating:

- Server type (High frequency, Infrastructure, Storage) and region availability: [Types of Bare Metal servers](https://docs.gcore.com/cloud/bare-metal-servers/types-of-bare-metal-servers.md), [About Bare Metal](https://docs.gcore.com/cloud/bare-metal-servers/about-bare-metal-servers.md).
- Quota for the chosen category: [Manage resource quotas](https://docs.gcore.com/cloud/getting-started/request-a-quota-increase.md).
- Image: pre-built OS or an uploaded one. Bare Metal supports UEFI only: [Upload a custom image](https://docs.gcore.com/cloud/images/upload-an-image-to-the-storage.md).
- Network interfaces (public pool, dedicated public, private) and the access method (SSH key for Linux, password for Windows): [Create a Bare Metal server](https://docs.gcore.com/cloud/bare-metal-servers/create-a-bare-metal-server.md).
- Egress billing on the public interface: [Bare Metal egress traffic](https://docs.gcore.com/cloud/bare-metal-servers/egress-traffic.md).
