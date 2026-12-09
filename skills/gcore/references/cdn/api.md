# CDN API

The [CDN API reference](https://docs.gcore.com/api-reference/cdn.md) groups endpoints by task. Open the group page, then the operation page. Requests need an [API token](https://docs.gcore.com/account-settings/api-tokens.md); the [REST API overview](https://docs.gcore.com/developer-tools/rest-api/overview.md) lists the CDN base URL.

| Task | Documentation |
| --- | --- |
| Create the hostname, set its origin and options | CDN resources: [create](https://docs.gcore.com/api-reference/cdn/cdn-resources/create-cdn-resource.md), [list](https://docs.gcore.com/api-reference/cdn/cdn-resources/get-cdn-resources-list.md) |
| Group origin servers | [Origins](https://docs.gcore.com/api-reference/cdn/origins/get-origin-groups-list.md) |
| Override options for one path or file type | [Rules](https://docs.gcore.com/api-reference/cdn/rules/get-rules-list.md) and [rule templates](https://docs.gcore.com/api-reference/cdn/rule-templates/get-rule-templates-list.md) |
| Apply a fixed bundle of options | [Presets](https://docs.gcore.com/api-reference/cdn/presets/get-presets-list.md) |
| Upload a certificate or issue a Let's Encrypt one | [Add a certificate](https://docs.gcore.com/api-reference/cdn/ssl-certificates/add-ssl-certificate.md), [issue Let's Encrypt](https://docs.gcore.com/api-reference/cdn/lets-encrypt-certificates/issue-lets-encrypt-certificate.md) |
| Trust a CA for the origin connection | [CA certificates](https://docs.gcore.com/api-reference/cdn/ca-certificates/get-trusted-ca-certificates-list.md) |
| Delete cached files or preload files | [Tools](https://docs.gcore.com/api-reference/cdn/tools/purge-cache.md) |
| Check whether a purge finished | [Purge history](https://docs.gcore.com/api-reference/cdn/purge-history/get-purges-history-list.md) |
| Get CDN server IPs for an origin firewall | [IP addresses list](https://docs.gcore.com/api-reference/cdn/ip-addresses-list/get-cdn-servers-ip-addresses.md) |
| Export request logs | [Logs uploader](https://docs.gcore.com/api-reference/cdn/logs-uploader/get-policies-list.md) |
| Read traffic and request series | [Statistics](https://docs.gcore.com/api-reference/cdn/statistics/cdn-resource-statistics.md) |

List endpoints are paginated; see [Pagination](https://docs.gcore.com/developer-tools/rest-api/pagination.md). Failed requests are described in [Error handling](https://docs.gcore.com/developer-tools/rest-api/error-handling.md).
