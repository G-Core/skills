# FastEdge patterns

| Goal | Combine | Read |
| --- | --- | --- |
| HTTP API or redirect at the edge | Binary, app | [Build an HTTP application](https://docs.gcore.com/fastedge/getting-started/get-started-http.md) |
| Deploy the same app many times | Binary, template, apps from the template | [Templates](https://docs.gcore.com/fastedge/create-manage-templates.md) |
| Change CDN requests or responses | CDN app, CDN resource | [Build a CDN application](https://docs.gcore.com/fastedge/getting-started/get-started-cdn.md) and [Extend CDN with FastEdge](https://docs.gcore.com/cdn/getting-started/integrate-cdn-with-fastedge.md) |
| Use an API key in the app | Secret, app | [Secrets Manager](https://docs.gcore.com/fastedge/secrets-manager/manage-secrets.md) |
| Rotate a signing password without redeploying | Secret with slots | [Slots](https://docs.gcore.com/fastedge/secrets-manager/slots.md) |
| Feature flags or lookup data | Edge Storage store linked to the app | [Edge Storage](https://docs.gcore.com/fastedge/kv-stores/manage-kv-store.md) |
| Rate limiting or counters | Cache module | [Cache](https://docs.gcore.com/fastedge/cache.md) |
| Develop and test locally first | Plugin, VS Code extension or CLI | [Local development](https://docs.gcore.com/fastedge/local-development/overview.md) |
