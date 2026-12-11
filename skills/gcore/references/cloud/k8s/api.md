# Managed Kubernetes API

Calls need an API token, a project ID and a region ID. Creating a cluster is a write call that returns a task ID: [Asynchronous operations and task polling](https://docs.gcore.com/developer-tools/rest-api/async-operations.md). The REST API sections of [Create a Kubernetes cluster](https://docs.gcore.com/cloud/kubernetes/clusters/create-a-kubernetes-cluster.md) and [Upgrade a Kubernetes cluster](https://docs.gcore.com/cloud/kubernetes/clusters/upgrade.md) give the full flows.

| Task | Documentation |
| --- | --- |
| All endpoints | [Managed Kubernetes API](https://docs.gcore.com/api-reference/cloud/managed-kubernetes.md) |
| List valid versions before creating | [List cluster versions](https://docs.gcore.com/api-reference/cloud/managed-kubernetes/list-k8s-cluster-versions.md) |
| Create a cluster | [Create cluster](https://docs.gcore.com/api-reference/cloud/managed-kubernetes/create-k8s-cluster.md) |
| Add or resize a pool | [Create pool](https://docs.gcore.com/api-reference/cloud/managed-kubernetes/create-k8s-cluster-pool.md), [resize pool](https://docs.gcore.com/api-reference/cloud/managed-kubernetes/resize-k8s-cluster-pool.md) |
| Upgrade | [List versions for upgrade](https://docs.gcore.com/api-reference/cloud/managed-kubernetes/list-k8s-cluster-versions-for-upgrade.md) |
| Get kubeconfig | [Get kubeconfig](https://docs.gcore.com/api-reference/cloud/managed-kubernetes/get-k8s-cluster-kubeconfig.md) |
| Check quota first | [Check cluster quota](https://docs.gcore.com/api-reference/cloud/managed-kubernetes/check-cluster-quota.md) |
