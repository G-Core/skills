---
name: gcore-dns
description: Use when an agent must host a domain on Gcore Managed DNS - creating a zone (gcore_dns_zone), adding record sets (gcore_dns_zone_rrset), delegating nameservers at the registrar, migrating or importing an existing zone or BIND file, enabling DNSSEC, or setting up health checks, failover, weighted or geo balancing.
---

# Gcore Managed DNS procedure

Order for hosting a zone on Gcore, and for the optional features after it. Reference: [dns](../gcore/references/dns/README.md).

## Before you start

- API token in `GCORE_API_KEY`: [authentication](https://docs.gcore.com/developer-tools/rest-api/authentication.md).
- DNS zones are account-wide; no project or region ([zone page](https://docs.gcore.com/dns/manage-a-dns-zone.md)).
- Terraform v2 or API: [provider](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/index.md), [DNS API](https://docs.gcore.com/api-reference/dns).
- Moving from another provider: read [Cloudflare migration](https://docs.gcore.com/dns/migrate-from-cloudflare.md) first. It lowers record TTLs before the cutover and says to disable DNSSEC at the old provider before changing nameservers.

## Procedure

1. **Create the zone.** Everything else hangs off it. The portal can scan the old records ([zone page](https://docs.gcore.com/dns/manage-a-dns-zone.md)). TF: [gcore_dns_zone](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/dns_zone.md).
2. **Add record sets, or import them.** A record set takes the zone name ([records](https://docs.gcore.com/dns/dns-records/manage-dns-records-non-advanced-interface-mode.md)). TF: [gcore_dns_zone_rrset](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/dns_zone_rrset.md). To load a BIND file, see [import and export](https://docs.gcore.com/dns/dns-records/import-and-export-records.md): import adds new record sets and skips existing ones. Types: [supported types](https://docs.gcore.com/dns/dns-records.md). Apex CNAME: [flattening](https://docs.gcore.com/dns/dns-records/specify-cname-at-root.md).
3. **Delegate at the registrar.** Replace the NS records with the nameservers the zone page gives, after the records are in place ([zone page](https://docs.gcore.com/dns/manage-a-dns-zone.md)). No Terraform resource sets registrar NS; do it at the registrar.
4. **Verify delegation.** The portal status shows the zone in Gcore, not public delegation; call [delegation status](https://docs.gcore.com/api-reference/dns/analyze/check-delegation-status.md) ([zone page](https://docs.gcore.com/dns/manage-a-dns-zone.md)). Propagation can take up to 24 hours.
5. **Optional: DNSSEC.** Enable it, then add the DS record at the registrar; status moves from pending to active once Gcore sees it ([DNSSEC](https://docs.gcore.com/dns/getting-started-with-dnssec.md)). TF: `dnssec_enabled` on the zone resource above.
6. **Optional: health checks and failover.** Set on a record set; unavailable records leave the response ([healthchecks](https://docs.gcore.com/dns/dns-failover/configure-and-use-dns-failover.md)). TF: the record set resource.
7. **Optional: weighted or geo balancing.** Pickers on a record set ([dynamic response](https://docs.gcore.com/dns/dns-records/configure-weight-balancing-and-geobalancing.md), [advanced mode](https://docs.gcore.com/dns/dns-records/manage-dns-records-advanced-interface-mode-with-balancing.md)). TF: the record set resource.
8. **Optional: CDN.** Link an A or AAAA record to a CDN resource ([CDN integration](https://docs.gcore.com/dns/dns-records/advanced-managing/cdn-integration.md)). See [gcore-cdn](../gcore-cdn/SKILL.md).

## Import an existing zone into Terraform

Add the resource block, then run the import command shown on the zone page ([import](https://docs.gcore.com/dns/manage-a-dns-zone.md)). Record sets have their own import ID format on the [record set page](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/dns_zone_rrset.md).

## Verify

Delegation status (step 4). Once NS records resolve to Gcore, query the migrated records and compare values ([migration page](https://docs.gcore.com/dns/migrate-from-cloudflare.md)).

## Undo

In this order, so the domain never points at deleted data:

1. If DNSSEC is on, remove the DS record at the registrar and wait for its TTL to expire, then disable DNSSEC ([DNSSEC](https://docs.gcore.com/dns/getting-started-with-dnssec.md)).
2. Point the nameservers at the registrar back to the previous provider and confirm they resolve there.
3. Only then remove the resource block and apply; Terraform deletes the zone ([zone page](https://docs.gcore.com/dns/manage-a-dns-zone.md)).

## Do not

- Do not change nameservers while DNSSEC is active at the old provider ([migration page](https://docs.gcore.com/dns/migrate-from-cloudflare.md)).
- Do not disable DNSSEC in Gcore while the DS record is still published; resolution fails ([DNSSEC](https://docs.gcore.com/dns/getting-started-with-dnssec.md)).
