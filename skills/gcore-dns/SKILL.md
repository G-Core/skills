---
name: gcore-dns
description: Use when an agent must host a domain on Gcore Managed DNS - creating a zone, adding record sets, delegating nameservers at the registrar, migrating or importing an existing zone or BIND file, enabling DNSSEC, or setting up health checks, failover, weighted or geo balancing.
---

# Gcore Managed DNS procedure

Order for hosting a zone on Gcore, and for the optional features after it. Product reference: the `gcore` skill, `references/dns/`.

## Before you start

- API token in `GCORE_API_KEY`: [authentication](https://docs.gcore.com/developer-tools/rest-api/authentication.md).
- DNS zones are account-wide; no project or region ([zone page](https://docs.gcore.com/dns/manage-a-dns-zone.md)).
- Tool: the order below holds for any tool. [DNS API](https://docs.gcore.com/api-reference/dns.md); Terraform resources are listed in `references/dns/configuration.md` of the `gcore` skill.
- Moving from another provider: read [Cloudflare migration](https://docs.gcore.com/dns/migrate-from-cloudflare.md) first. It lowers record TTLs before the cutover. If DNSSEC is on at the old provider, remove the DS record at the registrar and wait for its TTL to expire, then turn signing off there, all before step 3.

## Procedure

1. **Create the zone.** Everything else hangs off it. The portal can scan the old records ([zone page](https://docs.gcore.com/dns/manage-a-dns-zone.md)).
2. **Add record sets, or import them.** A record set takes the zone name ([records](https://docs.gcore.com/dns/dns-records/manage-dns-records-non-advanced-interface-mode.md)). To load a BIND file, see [import and export](https://docs.gcore.com/dns/dns-records/import-and-export-records.md): import adds new record sets and skips existing ones. Types: [supported types](https://docs.gcore.com/dns/dns-records.md). Apex CNAME: [flattening](https://docs.gcore.com/dns/dns-records/specify-cname-at-root.md).
3. **Delegate at the registrar.** Replace the NS records with the nameservers the zone page gives, after the records are in place and any old DS record has expired ([zone page](https://docs.gcore.com/dns/manage-a-dns-zone.md)). This happens at the registrar, not in Gcore.
4. **Verify delegation.** The portal status shows the zone in Gcore, not public delegation; call [delegation status](https://docs.gcore.com/api-reference/dns/analyze/check-delegation-status.md) ([zone page](https://docs.gcore.com/dns/manage-a-dns-zone.md)). Propagation can take up to 24 hours.
5. **Optional: DNSSEC.** Enable it, then add the DS record at the registrar; status moves from pending to active once Gcore sees it ([DNSSEC](https://docs.gcore.com/dns/getting-started-with-dnssec.md)).
6. **Optional: health checks and failover.** Set on a record set; unavailable records leave the response, but if every check fails all records are returned ([healthchecks](https://docs.gcore.com/dns/dns-failover/configure-and-use-dns-failover.md)).
7. **Optional: weighted or geo balancing.** Pickers on a record set ([dynamic response](https://docs.gcore.com/dns/dns-records/configure-weight-balancing-and-geobalancing.md), [advanced mode](https://docs.gcore.com/dns/dns-records/manage-dns-records-advanced-interface-mode-with-balancing.md)).
8. **Optional: CDN.** Link an A or AAAA record to a CDN resource ([CDN integration](https://docs.gcore.com/dns/dns-records/advanced-managing/cdn-integration.md)). The CDN side is in the `gcore-cdn` skill.

## Verify

Delegation status (step 4). Once NS records resolve to Gcore, query the migrated records and compare values ([migration page](https://docs.gcore.com/dns/migrate-from-cloudflare.md)).

## Undo

In this order, so the domain never points at deleted data:

1. If DNSSEC is on, remove the DS record at the registrar and wait for its TTL to expire, then disable DNSSEC ([DNSSEC](https://docs.gcore.com/dns/getting-started-with-dnssec.md)).
2. Check that the previous provider serves the required records, then point the nameservers at the registrar back to it.
3. Keep the Gcore zone serving until the old delegation has left DNS caches, which can take up to 24 hours, then delete it ([zone page](https://docs.gcore.com/dns/manage-a-dns-zone.md)).

## Do not

- Do not change nameservers while DNSSEC is active at the old provider or its DS record is still cached ([migration page](https://docs.gcore.com/dns/migrate-from-cloudflare.md)).
- Do not disable DNSSEC in Gcore while the DS record is still published; resolution fails ([DNSSEC](https://docs.gcore.com/dns/getting-started-with-dnssec.md)).
