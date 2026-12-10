# File shares patterns

| Goal | Combine | Read |
| --- | --- | --- |
| Shared directory for Linux VMs | Standard share, access rules, mount on each VM | [Configuring file shares](https://docs.gcore.com/cloud/file-shares/configure-file-shares.md) |
| Shared storage for a GPU cluster | VAST share created before the cluster, VAST network on the interface | [Configuring file shares](https://docs.gcore.com/cloud/file-shares/configure-file-shares.md) |
| ReadWriteMany volumes in Kubernetes | Share plus NFS CSI StorageClass and a PVC | [Configure NFS storage for Managed Kubernetes](https://docs.gcore.com/cloud/kubernetes/storage/configure-nfs-csi-driver-for-kubernetes.md), [Create a PVC and bind to a pod](https://docs.gcore.com/cloud/kubernetes/storage/create-a-pvc-and-bind-it-to-a-pod.md) |
| Grow a share used by Kubernetes | Scale workloads down, resize, remount | [Resize file shares for Managed Kubernetes](https://docs.gcore.com/cloud/file-shares/resize-file-shares-for-kubernetes.md) |
| Move data in from S3 or EFS | rclone copy | [Migrate data from S3 and EFS to Gcore](https://docs.gcore.com/cloud/file-shares/how-to-migrate-data-from-s3.md) |
