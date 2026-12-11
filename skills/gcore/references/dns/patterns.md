# Managed DNS patterns

| Goal | Combine | Read |
| --- | --- | --- |
| Host a new domain | Zone, record sets, nameserver change at the registrar | [Getting started](https://docs.gcore.com/dns/manage-a-dns-zone.md) |
| Move a domain from Cloudflare | Zone file export, import, DS record removed at the registrar, nameserver switch | [Migrate from Cloudflare](https://docs.gcore.com/dns/migrate-from-cloudflare.md) |
| Alias the zone apex | CNAME flattening on the apex record; the apex then holds no records other than NS and SOA | [CNAME flattening](https://docs.gcore.com/dns/dns-records/specify-cname-at-root.md) |
| Send users to the nearest or weighted server | Record set with pickers | [Dynamic response](https://docs.gcore.com/dns/dns-records/configure-weight-balancing-and-geobalancing.md) |
| Remove dead servers from answers | Healthchecks on A, AAAA or CNAME records | [DNS Healthchecks](https://docs.gcore.com/dns/dns-failover/configure-and-use-dns-failover.md) |
| Point a name at a CDN resource | A or AAAA record with CDN integration | [CDN integration](https://docs.gcore.com/dns/dns-records/advanced-managing/cdn-integration.md) |
| Set up email records | A, MX, SPF, DKIM, DMARC, PTR | [DNS records for email](https://docs.gcore.com/dns/dns-records/set-up-dns-for-sending-email.md) |
