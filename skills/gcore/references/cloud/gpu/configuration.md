# GPU Cloud configuration

Terraform provider v2 resources. Both cluster types need a project, a region and an SSH key in the project first.

| Resource | Use |
| --- | --- |
| [`gcore_cloud_gpu_virtual_cluster`](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/cloud_gpu_virtual_cluster.md) | Virtual machines with GPUs. |
| [`gcore_cloud_gpu_virtual_cluster_image`](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/cloud_gpu_virtual_cluster_image.md) | Custom boot image for virtual clusters. |
| [`gcore_cloud_gpu_baremetal_cluster`](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/cloud_gpu_baremetal_cluster.md) | Physical GPU servers. The resource page lists the network resources to create first. |
| [`gcore_cloud_gpu_baremetal_cluster_image`](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/cloud_gpu_baremetal_cluster_image.md) | Custom boot image for bare metal clusters. |

Order: SSH key, network and subnet if you use a private network, optional custom image, then the cluster. Step-by-step Terraform sections: [virtual](https://docs.gcore.com/edge-ai/ai-infrastructure/create-a-virtual-gpu-cluster.md) and [bare metal](https://docs.gcore.com/edge-ai/ai-infrastructure/create-a-bare-metal-gpu-cluster.md).

Decide before creating:

- Virtual, bare metal or spot: [About GPU Cloud](https://docs.gcore.com/edge-ai/ai-infrastructure/about-gpu-cloud.md) and [Spot Bare Metal GPU](https://docs.gcore.com/edge-ai/ai-infrastructure/spot-bare-metal-gpu.md).
- GPU model and region: availability varies by region; see [Create a Bare Metal GPU cluster](https://docs.gcore.com/edge-ai/ai-infrastructure/create-a-bare-metal-gpu-cluster.md).
- Networks and InfiniBand: [GPU Cloud networking](https://docs.gcore.com/edge-ai/networking/about-gpu-cloud-networking.md), [InfiniBand](https://docs.gcore.com/edge-ai/networking/about-infiniband.md).
- Storage: [Volumes](../volumes/README.md) or [File shares](../file-shares/README.md). GPU guides: [volumes](https://docs.gcore.com/edge-ai/storage/create-and-manage-volumes.md), [file shares](https://docs.gcore.com/edge-ai/storage/create-and-manage-file-shares.md).
