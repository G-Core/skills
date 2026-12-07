---
name: gcore-cloud
description: Use when an agent must provision, change or remove Gcore Cloud infrastructure end to end, for example creating a network and subnet, security group, SSH key, gcore_cloud_instance or gcore_cloud_baremetal_server, volumes, floating IP, gcore_cloud_load_balancer with listener, pool and members, or a gcore_cloud_k8s_cluster, with Terraform, the REST API or an SDK.
---

# Gcore Cloud provisioning procedure

Order for creating, verifying and deleting a Cloud stack.

## Before you start

1. API token in `GCORE_API_KEY`: [authentication](https://docs.gcore.com/developer-tools/rest-api/authentication.md).
2. Project ID and region ID: [projects](https://docs.gcore.com/cloud/getting-started/projects/create-a-project.md), [list regions](https://docs.gcore.com/api-reference/cloud/regions/list-regions.md); see [projects reference](../gcore/references/projects/README.md).
3. Quota in the region: [quotas](https://docs.gcore.com/cloud/getting-started/request-a-quota-increase.md).
4. Tool: Terraform provider v2 for new work ([overview](https://docs.gcore.com/developer-tools/terraform/overview.md), [provider](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/index.md)), [SDKs](https://docs.gcore.com/developer-tools/sdks/overview.md) for scripts, else the [REST API](https://docs.gcore.com/api-reference/cloud).

## Procedure

Each step needs an ID or name from an earlier one. TF = Terraform resource page.

1. **Network, then subnet.** The subnet takes the network ID. [Network](https://docs.gcore.com/cloud/networking/create-and-manage-a-network.md), [subnet](https://docs.gcore.com/cloud/networking/create-and-manage-a-subnetwork.md). TF: [network](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/cloud_network.md), [subnet](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/cloud_network_subnet.md). See [networking](../gcore/references/networking/README.md).
2. **Router, if you want a floating IP.** A floating IP is rejected when no router joins the subnet to an external network ([floating IP](https://docs.gcore.com/cloud/networking/ip-address/create-and-configure-a-floating-ip-address.md)). [Router](https://docs.gcore.com/cloud/networking/create-and-manage-a-router.md). TF: [router](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/cloud_network_router.md).
3. **Security group, then rules.** Each rule takes the group ID. A VM gets the default group if none is named; Bare Metal has none. [Security groups](https://docs.gcore.com/cloud/networking/add-and-configure-a-firewall.md). TF: [group](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/cloud_security_group.md), [rule](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/cloud_security_group_rule.md).
4. **SSH key.** The instance names it; keys are project-wide, no region. [SSH keys](https://docs.gcore.com/cloud/virtual-instances/create-an-instance.md). TF: [ssh key](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/cloud_ssh_key.md).
5. **Boot volume, then instance.** The instance requires existing volumes, created separately. [Volumes](https://docs.gcore.com/cloud/virtual-instances/volumes/create-and-configure-volumes.md), [instance](https://docs.gcore.com/cloud/virtual-instances/create-an-instance.md). TF: [volume](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/cloud_volume.md), [instance](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/cloud_instance.md). See [virtual-machines](../gcore/references/virtual-machines/README.md).
6. **Bare Metal instead of a VM.** External volumes cannot be attached ([page](https://docs.gcore.com/cloud/bare-metal-servers/create-a-bare-metal-server.md)). TF: [server](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/cloud_baremetal_server.md). See [bare-metal](../gcore/references/bare-metal/README.md).
7. **Floating IP, after the instance.** It attaches to an instance port. TF: [floating ip](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/cloud_floating_ip.md).
8. **Load balancer, listener, pool, members, health monitor.** Backend VMs first ([page](https://docs.gcore.com/cloud/networking/create-and-configure-a-load-balancer.md)). Listener takes the balancer ID; pool takes balancer and listener IDs; member and monitor take the pool ID. TF: [balancer](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/cloud_load_balancer.md), [listener](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/cloud_load_balancer_listener.md), [pool](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/cloud_load_balancer_pool.md), [member](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/cloud_load_balancer_pool_member.md), [monitor](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/cloud_load_balancer_pool_health_monitor.md). HTTPS: [secret](https://docs.gcore.com/cloud/secrets-manager/upload-a-pkcs12-file.md). See [load-balancers](../gcore/references/load-balancers/README.md).
9. **Kubernetes, instead of steps 3 and 5 to 8.** Keep the SSH key of step 4: the cluster requires `keypair`. Versions, network, subnet, cluster, kubeconfig ([page](https://docs.gcore.com/cloud/kubernetes/clusters/create-a-kubernetes-cluster.md)). TF: [cluster](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/cloud_k8s_cluster.md). See [kubernetes](../gcore/references/kubernetes/README.md).

## Wait for asynchronous work

API and SDK writes return a task; poll until finished, then read new IDs ([async operations](https://docs.gcore.com/developer-tools/rest-api/async-operations.md)). Terraform polls itself (provider page).

## Verify

Task finished, not errored (page above). [Instance status](https://docs.gcore.com/cloud/virtual-instances/check-the-operational-status-of-your-instance.md). Members show no monitor until one exists (load balancer page).

## Clean up

Reverse order.

- Load balancer: deleting it removes listener, pool and members.
- Instance: the call removes only the volumes and ports you name; others and floating IPs stay. In Terraform the boot volume is separate ([page](https://docs.gcore.com/cloud/virtual-instances/create-an-instance.md)). Delete floating IPs separately.
- Security group: detach first; the default cannot be deleted (security groups page).
- Router: detach the subnet first (router page). Deleting a network removes its subnets (network page).
- Kubernetes: cluster before its network. `terraform destroy` orders deletes itself.

## Do not

- Hardcode the token in scripts (authentication page).
- Rely on provider-level project and region defaults in production (provider page).
