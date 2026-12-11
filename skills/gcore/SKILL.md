---
name: gcore
description: Use for any task that involves Gcore - choosing a product, writing Terraform with the G-Core/gcore provider or gcore_* resources, calling the Gcore REST API or the Python or Go SDK, acting through the Gcore MCP server, or fixing errors from any of them. Covers Gcore Cloud (Virtual Machines, Bare Metal, Managed Kubernetes, load balancers, networks, volumes, file shares, GPU Cloud, Everywhere Inference, Managed PostgreSQL, container registry), CDN, FastEdge, Managed DNS, Object Storage, Video Streaming, WAAP, DDoS Protection and IAM. Also use when the user describes a need without naming a product (host a site, run servers or containers, balance traffic, store files, serve video, block bots, run a model) and Gcore is in use or being considered.
---

# Gcore platform

Maps what the user needs to a Gcore product and its reference folder. It holds no product docs; every row leads to the page that does.

## How to use it

1. Find the product. If the user named one, open its folder in `references/`. If not, find the closest row in the table below, name the products that fit, and say why.
2. Each folder has `README.md` (when it fits, where to start), `api.md`, `configuration.md` (Terraform and decisions), `patterns.md` (common setups) and `gotchas.md`. Most rows link to `patterns.md`; open the other files as needed.
3. Read `gotchas.md` before you create or change anything. It lists failures the docs warn about.
4. If the user only asked which product, guide or API page to use, answer from the row and the reference, and stop.
5. Read the linked guide, API reference or Terraform page, then implement. Gcore changes often, so do not rely on memory for parameters, limits or prices.
6. On a live account, confirm with the user before you create paid resources or delete or replace anything; deleted data usually cannot be restored. With Terraform, show `terraform plan` first and name every resource it will replace or destroy.

## What do you need to do?

A solution can combine rows. "Choose it when" gives the deciding condition and the neighbour that fits better.

| Need | Product | Choose it when | Reference |
| --- | --- | --- | --- |
| Run a Linux or Windows server I can log in to | Virtual Machines | You need general-purpose compute; for a dedicated host use Bare Metal | [cloud/instances](references/cloud/instances/patterns.md) |
| Configure a new server at first boot | Virtual Machines | Setup runs once through cloud-init user data; to reuse a finished setup, use Images | [cloud/instances](references/cloud/instances/patterns.md) |
| Keep servers apart so one host failure spares others | Virtual Machines | You need anti-affinity placement; for low latency between VMs use affinity | [cloud/instances](references/cloud/instances/patterns.md) |
| Get high network throughput from a server | Virtual Machines | A network optimised flavor is enough; for a dedicated host use Bare Metal | [cloud/instances](references/cloud/instances/patterns.md) |
| Rent a whole physical server | Bare Metal | The workload needs a physical server with no other tenants; otherwise use Virtual Machines | [cloud/baremetal](references/cloud/baremetal/README.md) |
| Put a physical server on a private network with VMs | Bare Metal | The physical server must reach VMs without public IPs; for VMs only see Networking | [cloud/baremetal](references/cloud/baremetal/patterns.md) |
| Boot a server from my own operating system | Images | You supply the OS; for a stock OS pick a public image at creation | [cloud/images](references/cloud/images/patterns.md) |
| Clone a configured server | Images | You want a reusable image made from an existing VM's boot volume | [cloud/images](references/cloud/images/patterns.md) |
| Add a data disk to a server | Volumes and snapshots | You need block storage under a VM; Bare Metal cannot attach external volumes | [cloud/volumes](references/cloud/volumes/patterns.md) |
| Back up a disk on a schedule | Volumes and snapshots | You want snapshots on a schedule with a retention count | [cloud/volumes](references/cloud/volumes/patterns.md) |
| Share one directory between many servers | File shares | Several VMs, Bare Metal servers or pods must mount the same NFS storage | [cloud/file-shares](references/cloud/file-shares/patterns.md) |
| Give Kubernetes pods shared ReadWriteMany storage | File shares | Pods need NFS-backed shared volumes; see Kubernetes for the cluster side | [cloud/file-shares](references/cloud/file-shares/patterns.md) |
| Store files in an S3-compatible bucket | Object Storage | An app needs buckets read with S3 tools | [storage](references/storage/patterns.md) |
| Let a partner upload files over SFTP | Object Storage | You need SFTP storage with an SSH key rather than S3 | [storage](references/storage/patterns.md) |
| Make stored objects undeletable for a period | Object Storage | Object Lock is set only when an S3 client creates the bucket, not Terraform; for disk backups use volume snapshots | [storage](references/storage/patterns.md) |
| Delete old objects or share a private file briefly | Object Storage | You want lifecycle rules or temporary links on a bucket | [storage](references/storage/patterns.md) |
| Give private servers internet access | Networking | VMs on a private subnet need a router with an external gateway | [cloud/networks](references/cloud/networks/patterns.md) |
| Give a private server a public address | Networking | You need a floating IP; to keep it after the VM is replaced use a reserved IP | [cloud/networks](references/cloud/networks/patterns.md) |
| Keep a public IP when a server is replaced | Networking | The address must outlive the instance or load balancer; use a reserved IP | [cloud/networks](references/cloud/networks/patterns.md) |
| Restrict inbound traffic to servers | Networking | Security groups filter by port and source; for web request rules use WAAP | [cloud/networks](references/cloud/networks/patterns.md) |
| Spread HTTP traffic across servers | Load Balancers | You have several backends needing health checks behind one listener | [cloud/load-balancers](references/cloud/load-balancers/patterns.md) |
| Terminate HTTPS in front of my servers | Load Balancers | The balancer should hold the certificate, which comes from Secrets Manager | [cloud/load-balancers](references/cloud/load-balancers/patterns.md) |
| Serve several domains from one HTTPS listener | Load Balancers | You want several certificates on one listener with SNI | [cloud/load-balancers](references/cloud/load-balancers/patterns.md) |
| Expose a Kubernetes Service with a public address | Load Balancers | A Service of type LoadBalancer should create the balancer, set by annotations | [cloud/load-balancers](references/cloud/load-balancers/patterns.md) |
| Run a managed Kubernetes cluster | Managed Kubernetes | You want managed clusters with worker pools on VMs or Bare Metal | [cloud/k8s](references/cloud/k8s/README.md) |
| Scale cluster nodes with load | Managed Kubernetes | A worker pool needs minimum and maximum node counts | [cloud/k8s](references/cloud/k8s/patterns.md) |
| Give a user limited access to a cluster | Managed Kubernetes | The user should get a namespace-scoped ServiceAccount and kubeconfig | [cloud/k8s](references/cloud/k8s/patterns.md) |
| Run one container image with autoscaling, no cluster | Container as a Service | Only for existing customers; new users choose Kubernetes or Virtual Machines | [cloud/caas](references/cloud/caas/README.md) |
| Run a function on demand without servers | Function as a Service | Only for existing customers; new users choose FastEdge | [cloud/faas](references/cloud/faas/README.md) |
| Store private container images | Container Registry | CaaS, Kubernetes or Everywhere Inference must pull private images | [cloud/registries](references/cloud/registries/patterns.md) |
| Run a PostgreSQL database Gcore maintains | Managed PostgreSQL | You want no host management; beta service; for full host control use a VM | [cloud/databases](references/cloud/databases/README.md) |
| Search server logs in a dashboard | Managed Logging | You ship logs from VMs, Bare Metal or Kafka sources; not for metrics | [cloud/logging](references/cloud/logging/README.md) |
| Train or fine-tune a model on GPUs | GPU Cloud | You manage dedicated GPU clusters, virtual or bare metal | [cloud/gpu](references/cloud/gpu/README.md) |
| Run cheap interruptible batch jobs on GPUs | GPU Cloud | The job tolerates interruption and can use spot bare metal | [cloud/gpu](references/cloud/gpu/patterns.md) |
| Serve a model without managing GPUs | Everywhere Inference | You want a managed inference endpoint; to train or run your own GPU servers use GPU Cloud | [cloud/inference](references/cloud/inference/README.md) |
| Call a deployed model from code | Everywhere Inference | Your code can use an OpenAI-compatible endpoint | [cloud/inference](references/cloud/inference/patterns.md) |
| Host a static website | Object Storage and CDN | The site is only files; for server code use VMs or FastEdge | [storage](references/storage/patterns.md) |
| Speed up a website | CDN | Content comes from an origin and should be delivered through edge servers | [cdn](references/cdn/patterns.md) |
| Serve HTTPS on a custom CDN domain | CDN | The domain is served by a CDN resource; for HTTPS on your own servers use Load Balancers | [cdn](references/cdn/patterns.md) |
| Deliver files stored in Gcore storage | CDN | The origin is an Object Storage bucket; for video with a player use Video Streaming | [cdn](references/cdn/patterns.md) |
| Restrict links to signed expiring URLs | CDN | You want a secure token on a CDN resource; for video use Video Streaming tokens | [cdn](references/cdn/patterns.md) |
| Broadcast live video | Video Streaming | You need ingest, transcoding and playback links from an encoder or browser | [streaming](references/streaming/patterns.md) |
| Host and embed a video library | Video Streaming | You upload video and want a built-in player; for already-transcoded video use CDN | [streaming](references/streaming/patterns.md) |
| Limit video playback to signed links | Video Streaming | Playback should need a video secure token | [streaming](references/streaming/patterns.md) |
| Get notified when a stream or video changes state | Video Streaming | You want webhooks for state changes; support sets them up | [streaming](references/streaming/patterns.md) |
| Run an API or redirect at the edge | FastEdge | You want an HTTP application as WebAssembly code; for plain delivery use CDN | [fastedge](references/fastedge/patterns.md) |
| Change CDN requests or responses with code | FastEdge | You need a CDN application inside a CDN resource | [fastedge](references/fastedge/patterns.md) |
| Keep API keys out of edge code | FastEdge | The app needs a secret, optionally with slots for rotation | [fastedge](references/fastedge/patterns.md) |
| Use feature flags or lookup data at the edge | FastEdge | An Edge Storage store linked to the app can hold the data | [fastedge](references/fastedge/patterns.md) |
| Host DNS for a domain | Managed DNS | The registrar will delegate the domain's nameservers to Gcore | [dns](references/dns/patterns.md) |
| Move a domain's DNS from Cloudflare | Managed DNS | You can export the zone file, remove the DS record and switch nameservers | [dns](references/dns/patterns.md) |
| Alias the zone apex to another name | Managed DNS | The apex needs a CNAME and no MX or TXT records; use CNAME flattening | [dns](references/dns/patterns.md) |
| Send users to the nearest or weighted server | Managed DNS | The record set should use pickers for dynamic answers | [dns](references/dns/patterns.md) |
| Drop dead servers from DNS answers | Managed DNS | You want DNS failover; for health checks behind one address use Load Balancers | [dns](references/dns/patterns.md) |
| Protect a website or API from attacks | WAAP | The threat is layer 7 traffic; for network-level attacks use DDoS Protection | [waap](references/waap/README.md) |
| Stop scrapers and bad bots on a site | WAAP | You want bot rules that still let search engines in; needs the Pro or Enterprise plan | [waap](references/waap/patterns.md) |
| Roll out web protection without blocking real users | WAAP | You want Monitoring mode first, then switch to Protection | [waap](references/waap/patterns.md) |
| Block or allow specific IPs for a site | WAAP | A firewall rule on the protected domain fits | [waap](references/waap/patterns.md) |
| Stop volumetric attacks on servers | DDoS Protection | The attack is network-level and you have a routable prefix; one TCP or UDP service uses Edge Proxy, web apps use WAAP | [security](references/security/README.md) |
| Protect my own network prefix from attacks | DDoS Protection | You will use Advanced protection through a GRE tunnel | [security](references/security/patterns.md) |
| Store a TLS certificate for a load balancer | Secrets Manager | HTTPS load balancers must use it; docs cover only this use | [cloud/secrets](references/cloud/secrets/patterns.md) |
| Separate teams or environments | Projects and cloud access | Resources need grouping for access control and billing | [cloud/projects](references/cloud/projects/patterns.md) |
| Give a colleague access to one project | Projects and cloud access | You want a project role; for account-wide users use IAM | [cloud/projects](references/cloud/projects/patterns.md) |
| Check who changed what or what it costs | Projects and cloud access | You need the user actions log or cost reports | [cloud/projects](references/cloud/projects/patterns.md) |
| Create an API token for a script or CI | IAM | A script, CI job or tool calls the Gcore API; for a person, add an account user | [iam](references/iam/patterns.md) |
| Add or remove a teammate on the account | IAM | You manage account users and roles; for per-project roles use Projects | [iam](references/iam/patterns.md) |

## Choose the tool

If the user named no tool, follow the project: Terraform if it has `.tf` files, the SDK if it has Python or Go code. Otherwise, ask.

| The user wants | Use | Start at |
| --- | --- | --- |
| Infrastructure as code | Terraform provider `G-Core/gcore`, v2 | [Provider setup](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/index.md), then the resource pages in each product's `configuration.md` |
| Scripts or application code | Python or Go SDK | [SDK overview](https://docs.gcore.com/developer-tools/sdks/overview.md) |
| Direct HTTP calls | REST API | [API overview](https://docs.gcore.com/developer-tools/rest-api/overview.md), [authentication](https://docs.gcore.com/developer-tools/rest-api/authentication.md) |
| The agent to act on a live account | Gcore MCP server | [MCP server overview](https://docs.gcore.com/developer-tools/mcp-server/gcore-mcp-server-overview.md) |

## Facts that apply everywhere

- One API token works across most products. The docs say a few do not accept it but do not list them, so check the product's API reference. Tools read the token from the `GCORE_API_KEY` environment variable.
- Send it as `Authorization: APIKey <token>`. With `Bearer`, the API answers "Given token not valid for any token type". See [authentication](https://docs.gcore.com/developer-tools/rest-api/authentication.md).
- Do not write a token into a file, because files end up in git and logs. Use the environment variable or a CI secret.
- Cloud resources live in a project and a region; most Cloud calls need both IDs. Terraform and the SDKs read defaults from `GCORE_CLOUD_PROJECT_ID` and `GCORE_CLOUD_REGION_ID`. See [cloud/projects](references/cloud/projects/README.md).
- Most Cloud write operations are asynchronous and return a task to poll; a few, such as creating a project, return the resource. See [asynchronous operations](https://docs.gcore.com/developer-tools/rest-api/async-operations.md).
- A product without a Terraform resource is managed through the API or an SDK. Its `configuration.md` says which applies.
- For a page not linked here, search the [docs index](https://docs.gcore.com/llms.txt).
