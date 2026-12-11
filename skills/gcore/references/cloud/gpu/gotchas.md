# GPU Cloud gotchas

Read the linked page before applying a fix.

| Symptom or decision | What to do, and where it is documented |
| --- | --- |
| Virtual instance local disk | It is wiped on shelve, reconfigure or delete; keep data on network volumes or file shares. [Create a Virtual GPU cluster](https://docs.gcore.com/edge-ai/ai-infrastructure/create-a-virtual-gpu-cluster.md) |
| Creating virtual cluster | An SSH key must exist in the project first. [Create a Virtual GPU cluster](https://docs.gcore.com/edge-ai/ai-infrastructure/create-a-virtual-gpu-cluster.md) |
| Changing default networks or file share integration | They cannot change after creation; create a new cluster. [Create a Bare Metal GPU cluster](https://docs.gcore.com/edge-ai/ai-infrastructure/create-a-bare-metal-gpu-cluster.md) |
| Deleting last node | It deletes the whole cluster. The API and Terraform do not ask, so confirm with the user first. [Manage a Virtual GPU cluster](https://docs.gcore.com/edge-ai/ai-infrastructure/manage-a-virtual-gpu-cluster.md) |
| Scaling down, choosing which node goes | Scaling down removes a random node and its local data; use per-node delete to pick one. [Create a Bare Metal GPU cluster](https://docs.gcore.com/edge-ai/ai-infrastructure/create-a-bare-metal-gpu-cluster.md) |
| Deleting a bare metal cluster | It is irreversible and local NVMe data is lost. [Manage a Bare Metal GPU cluster](https://docs.gcore.com/edge-ai/ai-infrastructure/manage-a-bare-metal-gpu-cluster.md) |
| Terraform changes image, SSH key or user data of a bare metal cluster | Applied in place: servers are re-imaged, local data is lost. Show the plan and get the user's approval first. [Cluster resource](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/cloud_gpu_baremetal_cluster.md) |
| Removing `ssh_key_name` | Rejected: running servers keep their key. [Cluster resource](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/cloud_gpu_baremetal_cluster.md) |
| Using a Spot cluster | Spot clusters can be reclaimed with 24 hours notice and are then deleted. [Spot Bare Metal GPU](https://docs.gcore.com/edge-ai/ai-infrastructure/spot-bare-metal-gpu.md) |
| Resizing/detaching a volume | Resize is irreversible; detaching does not stop billing. [Create and manage volumes](https://docs.gcore.com/edge-ai/storage/create-and-manage-volumes.md) |
| Mounting or deleting a VAST share | Mount with NFS v3, and unmount before deleting. [File shares](https://docs.gcore.com/edge-ai/storage/create-and-manage-file-shares.md) |
