---
name: gcore
description: Use when a task involves Gcore and the product, tool or documentation page is not yet known - the user describes a need (host a site, run servers or containers, balance traffic, store files, serve video, block bots, run a model) without naming a Gcore product, compares Gcore Cloud, CDN, FastEdge, DNS, Object Storage, Video Streaming, WAAP, DDoS protection or AI services, or needs the right guide, API reference or Terraform resource for one of them.
---

# Gcore platform

A map from what the user needs to the Gcore product that does it. It holds no product documentation; every row leads to the page that does.

## How to use it

1. Find the row closest to the user's task in the need table. If the user named no product, surface the ones that fit and say why.
2. Open the product reference. Its `README.md` says when the product fits and where to start. Next to it: `api.md`, `configuration.md` (Terraform and decisions to make), `patterns.md` (common setups) and `gotchas.md`. Read `gotchas.md` before creating or changing anything. If the user only asked which product, guide or API page to use, answer from the row and the reference, and stop here.
3. To deploy, migrate or remove something in an area a skill covers (see the list below the table), load that skill: it has the ordered steps.
4. Read the linked guide, API reference or Terraform page, then implement. Gcore changes quickly, so do not rely on memory for parameters, limits or prices.

## What do you need to do?

Find the row closest to the task. A product appears in several rows, and a solution can combine rows. "Choose it when" gives the deciding condition and names the neighbour that fits better.

| Need | Product | Choose it when | Reference |
| --- | --- | --- | --- |
| Run a Linux server I can SSH into | Virtual Machines | You need general-purpose Linux or Windows compute; for a dedicated host use Bare Metal | [cloud/instances](references/cloud/instances/patterns.md) |
| Configure a new server at first boot | Virtual Machines | You want packages, users or network set through cloud-init user data | [cloud/instances](references/cloud/instances/patterns.md) |
| Keep servers apart so one host failure spares others | Virtual Machines | You need anti-affinity placement; for low latency between VMs use affinity | [cloud/instances](references/cloud/instances/patterns.md) |
| Get high network throughput from a server | Virtual Machines | You need a network optimised flavor | [cloud/instances](references/cloud/instances/patterns.md) |
| Rent a whole physical server | Bare Metal | The workload needs a physical server with no other tenants; otherwise use Virtual Machines | [cloud/bare-metal](references/cloud/bare-metal/README.md) |
| Put a physical server on a private network with VMs | Bare Metal | The server must share a private network with VMs | [cloud/bare-metal](references/cloud/bare-metal/patterns.md) |
| Boot a server from my own operating system | Images | You supply the OS; for a stock OS pick a public image at creation | [cloud/images](references/cloud/images/patterns.md) |
| Clone a configured server | Images | You want a reusable image made from an existing VM's boot volume | [cloud/images](references/cloud/images/patterns.md) |
| Add a data disk to a server | Volumes and snapshots | You need block storage under a VM; Bare Metal cannot attach external volumes | [cloud/volumes](references/cloud/volumes/patterns.md) |
| Back up a disk on a schedule | Volumes and snapshots | You want snapshots on a schedule with a retention count | [cloud/volumes](references/cloud/volumes/patterns.md) |
| Share one directory between many servers | File shares | Several VMs, Bare Metal servers or pods must mount the same NFS storage | [cloud/file-shares](references/cloud/file-shares/patterns.md) |
| Give Kubernetes pods shared ReadWriteMany storage | File shares | Pods need NFS-backed shared volumes; see Kubernetes for the cluster side | [cloud/file-shares](references/cloud/file-shares/patterns.md) |
| Store files in an S3-compatible bucket | Object Storage | An app needs buckets read with S3 tools | [object-storage](references/object-storage/patterns.md) |
| Let a partner upload files over SFTP | Object Storage | You need SFTP storage with an SSH key rather than S3 | [object-storage](references/object-storage/patterns.md) |
| Make stored objects undeletable for a period | Object Storage | The bucket was created with Object Lock | [object-storage](references/object-storage/patterns.md) |
| Delete old objects or share a private file briefly | Object Storage | You want lifecycle rules or temporary links on a bucket | [object-storage](references/object-storage/patterns.md) |
| Give private servers internet access | Networking | VMs on a private subnet need a router with an external gateway | [cloud/networks](references/cloud/networks/patterns.md) |
| Give a private server a public address | Networking | You need a floating IP on a VM's port | [cloud/networks](references/cloud/networks/patterns.md) |
| Keep a public IP when a server is replaced | Networking | The address must outlive the instance or load balancer; use a reserved IP | [cloud/networks](references/cloud/networks/patterns.md) |
| Restrict inbound traffic to servers | Networking | You want security group rules on the port; they do not apply to Bare Metal | [cloud/networks](references/cloud/networks/patterns.md) |
| Spread HTTP traffic across servers | Load Balancers | You have several backends needing health checks behind one listener | [cloud/load-balancers](references/cloud/load-balancers/patterns.md) |
| Terminate HTTPS in front of my servers | Load Balancers | The balancer should hold the certificate, which comes from Secrets Manager | [cloud/load-balancers](references/cloud/load-balancers/patterns.md) |
| Serve several domains from one HTTPS listener | Load Balancers | You want several certificates on one listener with SNI | [cloud/load-balancers](references/cloud/load-balancers/patterns.md) |
| Expose a Kubernetes Service with a public address | Load Balancers | A Service of type LoadBalancer should create the balancer, set by annotations | [cloud/load-balancers](references/cloud/load-balancers/patterns.md) |
| Run a managed Kubernetes cluster | Managed Kubernetes | You want managed clusters with worker pools on VMs or Bare Metal | [cloud/managed-kubernetes](references/cloud/managed-kubernetes/README.md) |
| Scale cluster nodes with load | Managed Kubernetes | A worker pool needs minimum and maximum node counts | [cloud/managed-kubernetes](references/cloud/managed-kubernetes/patterns.md) |
| Give a user limited access to a cluster | Managed Kubernetes | The user should get a namespace-scoped ServiceAccount and kubeconfig | [cloud/managed-kubernetes](references/cloud/managed-kubernetes/patterns.md) |
| Run one container image with autoscaling, no cluster | Container as a Service | Closed to new customers; otherwise use Kubernetes for clusters or VMs | [cloud/container-as-a-service](references/cloud/container-as-a-service/README.md) |
| Run a function on demand without servers | Function as a Service | Closed to new customers; for code near users use FastEdge | [cloud/function-as-a-service](references/cloud/function-as-a-service/README.md) |
| Store private container images | Container Registry | CaaS, Kubernetes or Everywhere Inference must pull private images | [cloud/container-registry](references/cloud/container-registry/patterns.md) |
| Run a PostgreSQL database Gcore maintains | Managed PostgreSQL | You want no host management; beta service; for full host control use a VM | [cloud/managed-postgresql](references/cloud/managed-postgresql/README.md) |
| Search server logs in a dashboard | Managed Logging | You ship logs from VMs, Bare Metal or Kafka sources; not for metrics | [cloud/managed-logging](references/cloud/managed-logging/README.md) |
| Train or fine-tune a model on GPUs | GPU Cloud | You manage dedicated GPU clusters, virtual or bare metal | [cloud/gpu](references/cloud/gpu/README.md) |
| Run cheap interruptible batch jobs on GPUs | GPU Cloud | The job tolerates interruption and can use spot bare metal | [cloud/gpu](references/cloud/gpu/patterns.md) |
| Serve a model without managing GPUs | Everywhere Inference | You want a managed inference endpoint; to train or run your own GPU servers use GPU Cloud | [cloud/everywhere-inference](references/cloud/everywhere-inference/README.md) |
| Call a deployed model from code | Everywhere Inference | Your code can use an OpenAI-compatible endpoint | [cloud/everywhere-inference](references/cloud/everywhere-inference/patterns.md) |
| Speed up a website | CDN | Content comes from an origin and should be delivered through edge servers | [cdn](references/cdn/patterns.md) |
| Serve HTTPS on a custom CDN domain | CDN | A CDN resource needs a certificate attached | [cdn](references/cdn/patterns.md) |
| Deliver files stored in Gcore storage | CDN | The origin is a bucket; the files live in Object Storage | [cdn](references/cdn/patterns.md) |
| Restrict links to signed expiring URLs | CDN | You want a secure token option on the resource | [cdn](references/cdn/patterns.md) |
| Broadcast live video | Video Streaming | You need ingest, transcoding and playback links from an encoder or browser | [streaming](references/streaming/patterns.md) |
| Host and embed a video library | Video Streaming | You upload video and want a built-in player; for already-transcoded video use CDN | [streaming](references/streaming/patterns.md) |
| Limit video playback to signed links | Video Streaming | Playback should need a video secure token | [streaming](references/streaming/patterns.md) |
| Get notified when a stream or video changes state | Video Streaming | You want webhooks for state changes | [streaming](references/streaming/patterns.md) |
| Run an API or redirect at the edge | FastEdge | You want an HTTP application as WebAssembly code; for plain delivery use CDN | [fastedge](references/fastedge/patterns.md) |
| Change CDN requests or responses with code | FastEdge | You need a CDN application inside a CDN resource | [fastedge](references/fastedge/patterns.md) |
| Keep API keys out of edge code | FastEdge | The app needs a secret, optionally with slots for rotation | [fastedge](references/fastedge/patterns.md) |
| Use feature flags or lookup data at the edge | FastEdge | An Edge Storage store linked to the app can hold the data | [fastedge](references/fastedge/patterns.md) |
| Host DNS for a domain | Managed DNS | The registrar will delegate the domain's nameservers to Gcore | [dns](references/dns/patterns.md) |
| Move a domain's DNS from Cloudflare | Managed DNS | You can export the zone file and switch nameservers | [dns](references/dns/patterns.md) |
| Alias the zone apex to another name | Managed DNS | The apex needs a CNAME; use CNAME flattening | [dns](references/dns/patterns.md) |
| Send users to the nearest or weighted server | Managed DNS | The record set should use pickers for dynamic answers | [dns](references/dns/patterns.md) |
| Drop dead servers from DNS answers | Managed DNS | A, AAAA or CNAME records can use healthchecks; if every check fails, all records are returned | [dns](references/dns/patterns.md) |
| Protect a website or API from attacks | WAAP | The threat is layer 7 traffic; for network-level attacks use DDoS Protection | [waap](references/waap/README.md) |
| Roll out web protection without blocking real users | WAAP | You want Monitoring mode first, then switch to Protection | [waap](references/waap/patterns.md) |
| Block or allow specific IPs for a site | WAAP | A firewall rule on the protected domain fits | [waap](references/waap/patterns.md) |
| Stop volumetric attacks on servers | DDoS Protection | The attack is network-level and you have a routable prefix; one TCP or UDP service uses Edge Proxy, web apps use WAAP | [ddos-protection](references/ddos-protection/README.md) |
| Protect my own network prefix from attacks | DDoS Protection | You will use Advanced protection through a GRE tunnel | [ddos-protection](references/ddos-protection/patterns.md) |
| Store a TLS certificate for a load balancer | Secrets Manager | HTTPS load balancers must use it; docs cover only this use | [cloud/secrets](references/cloud/secrets/patterns.md) |
| Separate teams or environments | Projects and cloud access | Resources need grouping for access control and billing | [cloud/projects](references/cloud/projects/patterns.md) |
| Give a colleague access to one project | Projects and cloud access | You want a project role; for account-wide users use IAM | [cloud/projects](references/cloud/projects/patterns.md) |
| Check who changed what or what it costs | Projects and cloud access | You need the user actions log or cost reports | [cloud/projects](references/cloud/projects/patterns.md) |
| Create an API token for a script or CI | IAM | Every other Gcore API call needs a token | [iam](references/iam/patterns.md) |
| Add or remove a teammate on the account | IAM | You manage account users and roles; for per-project roles use Projects | [iam](references/iam/patterns.md) |

## Skills with ordered steps

Load the skill when it is installed; it gives the order to create things in.

| Area | Skill |
| --- | --- |
| Servers, networks, load balancers, Kubernetes | `gcore-cloud` |
| CDN resources, origins, certificates, cache | `gcore-cdn` |
| DNS zones, records, delegation, DNSSEC | `gcore-dns` |

## Choose the tool

| The user wants | Use | Start at |
| --- | --- | --- |
| Infrastructure as code | Terraform provider `G-Core/gcore`, v2 | [Provider setup](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/index.md), then the resource pages in each product's `configuration.md` |
| Scripts or application code | Python or Go SDK | [SDK overview](https://docs.gcore.com/developer-tools/sdks/overview.md) |
| Direct HTTP calls | REST API | [API overview](https://docs.gcore.com/developer-tools/rest-api/overview.md), [authentication](https://docs.gcore.com/developer-tools/rest-api/authentication.md) |
| The agent to act on a live account | Gcore MCP server | [MCP server overview](https://docs.gcore.com/developer-tools/mcp-server/gcore-mcp-server-overview.md) |

## Facts that apply everywhere

- One API token works across products; a few do not accept token authorization, see [IAM gotchas](references/iam/gotchas.md). Tools read it from the `GCORE_API_KEY` environment variable. Never write a token into a file.
- Cloud resources live in a project and a region; most Cloud calls need both IDs. Terraform and the SDKs read defaults from `GCORE_CLOUD_PROJECT_ID` and `GCORE_CLOUD_REGION_ID`. See [cloud/projects](references/cloud/projects/README.md).
- Most Cloud write operations are asynchronous and return a task to poll; a few, such as creating a project, return the resource. See [asynchronous operations](https://docs.gcore.com/developer-tools/rest-api/async-operations.md).
- A product without a Terraform resource is managed through the API or an SDK. Its `configuration.md` says which applies.
- For a page not linked here, search the [docs index](https://docs.gcore.com/llms.txt).
