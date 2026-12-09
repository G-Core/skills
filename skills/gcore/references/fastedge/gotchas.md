# FastEdge gotchas

Read the linked page before applying a fix.

| Symptom or decision | What to do, and where it is documented |
| --- | --- |
| CDN app request headers vanish with no SDK error | Headers starting `x-cdn-` or `x-gcdn-` are stripped; do not set them. [Build a CDN application](https://docs.gcore.com/fastedge/getting-started/get-started-cdn.md) |
| Attaching a second app to a CDN processing stage | Only one app per stage. [Extend CDN with FastEdge](https://docs.gcore.com/cdn/getting-started/integrate-cdn-with-fastedge.md) |
| Changing the file of an existing binary | A binary is immutable; changing the file replaces the resource. [`gcore_fastedge_binary`](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/fastedge_binary.md) |
| Production app writes no logs | Logs need debug mode, which turns itself off after a short time. [Troubleshooting](https://docs.gcore.com/fastedge/troubleshooting.md) |
| Rust `eprintln!` output is missing | It is not captured; use `println!`. [Troubleshooting](https://docs.gcore.com/fastedge/troubleshooting.md) |
| Node.js built-in or WebSocket fails in a JavaScript app | Both are unavailable. [Troubleshooting](https://docs.gcore.com/fastedge/troubleshooting.md) |
| Viewing or deleting a secret | A saved value cannot be viewed again; a secret assigned to an app cannot be deleted until removed from it. [Secrets Manager](https://docs.gcore.com/fastedge/secrets-manager/manage-secrets.md) |
| Deleting an app | Permanent; its linked secrets and stores remain. [Application management](https://docs.gcore.com/fastedge/manage-apps.md) |
| Choosing between cache and Edge Storage | Cache is local to one location and evictable; Edge Storage is replicated and eventually consistent. [How it works](https://docs.gcore.com/fastedge/kv-stores/how-it-works.md) |
| Slots disappear after updating a secret | `PUT` replaces the whole slot list and permanently removes slots not sent; `PATCH` changes only the slots listed. [Slots](https://docs.gcore.com/fastedge/secrets-manager/slots.md) |
