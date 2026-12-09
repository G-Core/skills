# FastEdge API

The [FastEdge API reference](https://docs.gcore.com/api-reference/fastedge.md) groups endpoints by task. Requests need an [API token](https://docs.gcore.com/account-settings/api-tokens.md); the [REST API overview](https://docs.gcore.com/developer-tools/rest-api/overview.md) lists the base URL.

| Task | Documentation |
| --- | --- |
| Deploy an app, set its environment, read its logs | Apps: [add](https://docs.gcore.com/api-reference/fastedge/apps/add-a-new-app.md), [list](https://docs.gcore.com/api-reference/fastedge/apps/list-clients-apps.md) |
| Upload the WebAssembly file | Binaries: [upload](https://docs.gcore.com/api-reference/fastedge/binaries/store-compiled-wasm-binary.md), [list](https://docs.gcore.com/api-reference/fastedge/binaries/list-binaries.md) |
| Store a binary as a starting point for new apps | [Templates](https://docs.gcore.com/api-reference/fastedge/templates/list-app-templates.md) |
| Store values the app reads without using the environment | [Secrets](https://docs.gcore.com/api-reference/fastedge/secrets/list-available-secrets.md) |
| Keep key-value data replicated to the edge | [Edge Storage](https://docs.gcore.com/api-reference/fastedge/edge-storage/list-available-edge-stores.md) |
| Read call counts, durations and storage use | [Stats](https://docs.gcore.com/api-reference/fastedge/stats/execution-duration-statistics.md) |
| Read account limits and current consumption | [Clients](https://docs.gcore.com/api-reference/fastedge/clients/get-status-and-limits-for-the-client.md) |

Debug logging is switched on through the app update call, then logs are read from the app logs call: see [Troubleshooting](https://docs.gcore.com/fastedge/troubleshooting.md).

List endpoints are paginated; see [Pagination](https://docs.gcore.com/developer-tools/rest-api/pagination.md).
