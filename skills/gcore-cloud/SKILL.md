---
name: gcore-cloud
description: Use when an agent must provision, change or remove Gcore Cloud infrastructure end to end, for example creating a network and subnet, security group, SSH key, virtual machine or Bare Metal server, volumes, floating IP, load balancer with listener, pool and members, or a Kubernetes cluster.
---

# Gcore Cloud provisioning procedure

Order for creating, verifying and deleting a Cloud stack.

## Before you start

1. API token in `GCORE_API_KEY`: [authentication](https://docs.gcore.com/developer-tools/rest-api/authentication.md).
2. Project ID and region ID: [cloud/projects](https://docs.gcore.com/cloud/getting-started/projects/create-a-project.md), [list regions](https://docs.gcore.com/api-reference/cloud/regions/list-regions.md).
3. Quota in the region: [quotas](https://docs.gcore.com/cloud/getting-started/request-a-quota-increase.md).
4. Tool: the order below holds for any tool. [SDKs](https://docs.gcore.com/developer-tools/sdks/overview.md) and the [REST API](https://docs.gcore.com/api-reference/cloud.md) are linked here. Product references, with Terraform resources in each `configuration.md`, are in the `gcore` skill under `references/cloud/<feature>/`; the folder name is given at each step.

## Procedure

Each step needs an ID or name from an earlier one.

1. **Network, then subnet.** The subnet takes the network ID. [Network](https://docs.gcore.com/cloud/networking/create-and-manage-a-network.md), [subnet](https://docs.gcore.com/cloud/networking/create-and-manage-a-subnetwork.md). Reference: `cloud/networks`.
2. **Router, if you want a floating IP.** A floating IP is rejected when no router joins the subnet to an external network ([floating IP](https://docs.gcore.com/cloud/networking/ip-address/create-and-configure-a-floating-ip-address.md)). [Router](https://docs.gcore.com/cloud/networking/create-and-manage-a-router.md).
3. **Security group, then rules.** Each rule takes the group ID. A VM gets the default group if none is named; Bare Metal has none. [Security groups](https://docs.gcore.com/cloud/networking/add-and-configure-a-firewall.md).
4. **SSH key.** The instance names it; keys are project-wide, no region. [SSH keys](https://docs.gcore.com/cloud/virtual-instances/create-an-instance.md).
5. **Boot volume, then instance.** The instance requires existing volumes, created separately. [Volumes](https://docs.gcore.com/cloud/virtual-instances/volumes/create-a-volume.md), [instance](https://docs.gcore.com/cloud/virtual-instances/create-an-instance.md). Reference: `cloud/instances`.
6. **Bare Metal instead of a VM.** External volumes cannot be attached ([page](https://docs.gcore.com/cloud/bare-metal-servers/create-a-bare-metal-server.md)). Reference: `cloud/baremetal`.
7. **Floating IP, after the instance.** It attaches to an instance port.
8. **Load balancer, listener, pool, members, health monitor.** Backend VMs first ([page](https://docs.gcore.com/cloud/networking/create-and-configure-a-load-balancer.md)). Listener takes the balancer ID; pool takes the balancer ID or a listener ID ([pool API](https://docs.gcore.com/api-reference/cloud/load-balancers/create-load-balancer-pool.md)); member and monitor take the pool ID. HTTPS: [secret](https://docs.gcore.com/cloud/secrets-manager/upload-a-pkcs12-file.md). Reference: `cloud/load_balancers`.
9. **Kubernetes, instead of steps 3 and 5 to 8.** Keep the SSH key of step 4: the cluster requires one. Versions, network, subnet, cluster, kubeconfig ([page](https://docs.gcore.com/cloud/kubernetes/clusters/create-a-kubernetes-cluster.md)). Reference: `cloud/k8s`.

## Wait for asynchronous work

Most API and SDK writes return a task; poll until finished, then read new IDs ([async operations](https://docs.gcore.com/developer-tools/rest-api/async-operations.md)). Poll only when the response holds task IDs: some calls, such as [create project](https://docs.gcore.com/api-reference/cloud/projects/create-project.md), return the resource itself.

## Verify

Task finished, not errored (page above). [Instance status](https://docs.gcore.com/cloud/virtual-instances/check-the-operational-status-of-your-instance.md). Members show no monitor until one exists (load balancer page).

## Clean up

Reverse order.

- Load balancer: deleting it removes listener, pool and members.
- Instance: the call removes only the volumes and ports you name; others and floating IPs stay ([page](https://docs.gcore.com/cloud/virtual-instances/create-an-instance.md)). Delete floating IPs separately.
- Security group: detach first; the default cannot be deleted (security groups page).
- Router: detach the subnet first (router page). Deleting a network removes its subnets (network page).
- Kubernetes: cluster before its network.

## Do not

- Hardcode the token in scripts (authentication page).
