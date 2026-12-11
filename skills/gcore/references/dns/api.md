# Managed DNS API

The [DNS API reference](https://docs.gcore.com/api-reference/dns.md) groups endpoints by task. Requests need an [API token](https://docs.gcore.com/account-settings/api-tokens.md); the [REST API overview](https://docs.gcore.com/developer-tools/rest-api/overview.md) lists the base URL.

| Task | Documentation |
| --- | --- |
| Create a zone, enable or disable it, import or export the zone file | Zones: [create](https://docs.gcore.com/api-reference/dns/zones/create-zone.md), [list](https://docs.gcore.com/api-reference/dns/zones/list-of-zones.md) |
| Add, change or remove records; read when failover switched an answer | RRsets: [create](https://docs.gcore.com/api-reference/dns/rrsets/create-rrset.md), [list](https://docs.gcore.com/api-reference/dns/rrsets/list-of-rrset.md) |
| Turn on signing and read the DS record | [DNSSEC](https://docs.gcore.com/api-reference/dns/dnssec/get-dnssec-ds.md) |
| Pull a zone from primary servers elsewhere | [Secondary zones](https://docs.gcore.com/api-reference/dns/secondaryzones/list-secondary-zones.md) |
| Choose which answer a query gets | [Pickers](https://docs.gcore.com/api-reference/dns/pickers/list-of-picker.md) and [locations](https://docs.gcore.com/api-reference/dns/locations/all-locations.md) |
| Answer by the client's network | [Network mappings](https://docs.gcore.com/api-reference/dns/networkmappings/list-network-mapping.md) |
| Check delegation | [Analyze](https://docs.gcore.com/api-reference/dns/analyze/check-delegation-status.md) |
| Resolve a name as the service would | [Lookup](https://docs.gcore.com/api-reference/dns/lookup/lookup.md) |
| Scrape healthcheck state | [Metrics](https://docs.gcore.com/api-reference/dns/metrics/get-monitors-state-in-metrics-prometheus-format-for-authorized-user.md) |

List endpoints are paginated; see [Pagination](https://docs.gcore.com/developer-tools/rest-api/pagination.md).
