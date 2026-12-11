# Managed DNS configuration

Terraform provider v2 manages DNS. Create the zone, then record sets in it. The v0 DNS guide in the docs index is for the old provider.

| Resource | Use |
| --- | --- |
| [`gcore_dns_zone`](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/dns_zone.md) | The zone, with SOA settings and DNSSEC switch. Read the DNSSEC rows in [gotchas.md](gotchas.md) before you change it. |
| [`gcore_dns_zone_rrset`](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/dns_zone_rrset.md) | A record set in a zone, with optional pickers. |
| [`gcore_dns_network_mapping`](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/dns_network_mapping.md) | CIDR ranges mapped to network tags. |

Decide before creating:

- Record types: [supported types](https://docs.gcore.com/dns/dns-records.md).
- Static or dynamic answers: [dynamic response](https://docs.gcore.com/dns/dns-records/configure-weight-balancing-and-geobalancing.md).
- Failover: [healthchecks](https://docs.gcore.com/dns/dns-failover/configure-and-use-dns-failover.md).
- Signing: [DNSSEC](https://docs.gcore.com/dns/getting-started-with-dnssec.md); the DS record is published at the registrar.
- Apex alias: [CNAME flattening](https://docs.gcore.com/dns/dns-records/specify-cname-at-root.md).
