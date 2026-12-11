# Managed DNS gotchas

Read the linked page before applying a fix.

| Symptom or decision | What to do, and where it is documented |
| --- | --- |
| Adding a CNAME at the zone apex alongside other records | An apex CNAME cannot coexist with other record types except NS and SOA; creating it returns HTTP 409. Removing apex MX or TXT records breaks email and domain checks, so confirm with the user first. [CNAME flattening](https://docs.gcore.com/dns/dns-records/specify-cname-at-root.md) |
| Adding a PTR record | PTR goes only in a reverse zone, and the IP address provider must delegate that zone to Gcore. [PTR record and reverse zone](https://docs.gcore.com/dns/dns-records/set-up-a-ptr-record-and-reverse-dns-zone.md) |
| Disabling DNSSEC in Gcore or with `dnssec_enabled = false`, or it returns `409 Conflict` | Remove the DS record at the registrar and wait for its TTL to expire first; otherwise the API refuses, or resolvers fail validation. [DNSSEC](https://docs.gcore.com/dns/getting-started-with-dnssec.md) |
| Deleting a zone, or removing `gcore_dns_zone` from Terraform | It deletes every record. While the registrar delegates to Gcore, the domain stops resolving. Confirm with the user first. [Manage a zone](https://docs.gcore.com/dns/manage-a-dns-zone.md#delete-a-dns-zone) |
| Replacing a record set with PUT | It overwrites all of it; fetch current records and TTL first. [CDN integration](https://docs.gcore.com/dns/dns-records/advanced-managing/cdn-integration.md) |
| Using CDN integration on a record | Works for A and AAAA records only. [CDN integration](https://docs.gcore.com/dns/dns-records/advanced-managing/cdn-integration.md) |
| Setting up healthchecks | Apply to A, AAAA and CNAME records only; if all checks fail, all records are returned. [DNS Healthchecks](https://docs.gcore.com/dns/dns-failover/configure-and-use-dns-failover.md) |
| Weight or location metadata has no effect | Ignored unless the matching pickers are added. [Dynamic response](https://docs.gcore.com/dns/dns-records/configure-weight-balancing-and-geobalancing.md) |
| Creating more than one dynamic record set | Needs a paid plan. [Advanced interface mode](https://docs.gcore.com/dns/dns-records/manage-dns-records-advanced-interface-mode-with-balancing.md) |
| Nameserver change not visible yet | Can take up to 24 hours to propagate. [Getting started](https://docs.gcore.com/dns/manage-a-dns-zone.md) |
| Migrating from another DNS provider | Before switching nameservers, remove the DS record at the registrar, wait for its TTL, then turn DNSSEC off at the old provider. Only DNS records migrate. [Migrate from Cloudflare](https://docs.gcore.com/dns/migrate-from-cloudflare.md) |
| Writing record `content` in Terraform | Each record parameter is a separate array element. [`gcore_dns_zone_rrset`](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/dns_zone_rrset.md) |
