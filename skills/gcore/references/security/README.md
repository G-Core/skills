# DDoS Protection

Network-level protection against volumetric attacks. Basic protection applies automatically to Gcore-hosted resources; Advanced protection filters whole networks through a GRE tunnel, or Bare Metal servers through the cloud. To protect one TCP or UDP service, such as a game server, without your own prefix, use [Edge Proxy](https://docs.gcore.com/edge-proxy/overview.md). For attacks on a web application or API, see [WAAP](../waap/README.md). For protecting Bare Metal, see also [Bare Metal](../cloud/baremetal/README.md).

## Start here

- [How DDoS Protection works](https://docs.gcore.com/ddos-protection/about-ddos-protection.md): compare Basic and Advanced, and pick the right path.
- [api.md](api.md): the API reference and its entry points.
- [configuration.md](configuration.md): Terraform status and the decisions before onboarding.
- [patterns.md](patterns.md): common setups.
- [gotchas.md](gotchas.md): onboarding limits and what to prepare.
- [DDoS Protection docs index](https://docs.gcore.com/ddos-protection/llms.txt) and [Edge Proxy docs index](https://docs.gcore.com/edge-proxy/llms.txt): every guide.
