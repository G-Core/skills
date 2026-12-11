# Managed DNS

Use Managed DNS to publish authoritative DNS for a domain whose nameservers are delegated to Gcore, with optional dynamic answers, healthchecks and DNSSEC. Read [Getting started](https://docs.gcore.com/dns/manage-a-dns-zone.md) first: records only resolve after the registrar delegates the domain.

For caching and delivering content use [CDN](../cdn/README.md); a CDN resource needs a DNS record at your DNS provider, and DNS can [link a record to a CDN resource](https://docs.gcore.com/dns/dns-records/advanced-managing/cdn-integration.md).

## Start here

- [Getting started with Managed DNS](https://docs.gcore.com/dns/manage-a-dns-zone.md): create a zone and delegate nameservers.
- [api.md](api.md): API groups by task.
- [configuration.md](configuration.md): Terraform resources, order, decisions.
- [patterns.md](patterns.md): common setups.
- [gotchas.md](gotchas.md): apex, reverse zone, DNSSEC and replace pitfalls.
- [Managed DNS docs index](https://docs.gcore.com/dns/llms.txt): every guide.
