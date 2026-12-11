# Bare Metal gotchas

Read the linked page before applying a fix.

| Symptom or decision | What to do, and where it is documented |
| --- | --- |
| Billing continues for a stopped server | A stopped server is still billed; only deleting it stops charges. [About Bare Metal](https://docs.gcore.com/cloud/bare-metal-servers/about-bare-metal-servers.md) |
| Rebuilding or deleting a server | Rebuild wipes local disk data and deletion cannot be undone. [Manage a Bare Metal server](https://docs.gcore.com/cloud/bare-metal-servers/manage-a-bare-metal-server.md) |
| Changing `image_id` or `user_data` in Terraform | It rebuilds the server and erases the disks. Show the plan and get the user's approval first. [Manage a Bare Metal server](https://docs.gcore.com/cloud/bare-metal-servers/manage-a-bare-metal-server.md) |
| Terraform proposes replacement after import | A `password_wo_version` in the configuration causes it; omit it. [Manage a Bare Metal server](https://docs.gcore.com/cloud/bare-metal-servers/manage-a-bare-metal-server.md) |
| Power off or hard reboot | They skip OS shutdown, so unsaved data can be lost. [Manage a Bare Metal server](https://docs.gcore.com/cloud/bare-metal-servers/manage-a-bare-metal-server.md) |
| Adding a sub-interface in the portal | Interfaces are LACP bonds named `bond0`; a portal sub-interface may still need OS configuration. [Manage a Bare Metal server](https://docs.gcore.com/cloud/bare-metal-servers/manage-a-bare-metal-server.md) |
| Using VXLAN, external volumes or changing volume layout | VXLAN networks are not supported, external volumes cannot be attached, and volume layout cannot change after provisioning. [Create a Bare Metal server](https://docs.gcore.com/cloud/bare-metal-servers/create-a-bare-metal-server.md) |
| Choosing a flavor | A flavor with capacity 0 cannot be provisioned in that region. [Create a Bare Metal server](https://docs.gcore.com/cloud/bare-metal-servers/create-a-bare-metal-server.md) |
| Connecting to a Windows server | It cannot use SSH; use RDP or the console. [Connect via SSH](https://docs.gcore.com/cloud/bare-metal-servers/connect-to-your-bare-metal-server-via-ssh.md) |
| SSH to a private-interface-only server | It needs a floating IP for SSH. [Connect via SSH](https://docs.gcore.com/cloud/bare-metal-servers/connect-to-your-bare-metal-server-via-ssh.md) |
| Uploading a custom image for Bare Metal | It must use UEFI firmware. [Upload a custom image](https://docs.gcore.com/cloud/images/upload-an-image-to-the-storage.md) |
| Using a virtual or custom MAC, for example for CARP or VRRP | Supported only on Bare Metal servers connected to private networks; put that interface on a private network. [Networks](https://docs.gcore.com/cloud/networking/create-and-manage-a-network.md) |
