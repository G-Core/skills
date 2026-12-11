# FastEdge configuration

Terraform provider v2 manages FastEdge. Create the binary, then secrets, then the app that references them. A template references a binary too.

| Resource | Use |
| --- | --- |
| [`gcore_fastedge_binary`](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/fastedge_binary.md) | Uploads a WebAssembly file. |
| [`gcore_fastedge_secret`](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/fastedge_secret.md) | Secret with one or more slots. |
| [`gcore_fastedge_template`](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/fastedge_template.md) | Reusable binary plus parameters. |
| [`gcore_fastedge_app`](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/fastedge_app.md) | The deployed application. |

Decide before creating:

- Application type and language: [overview](https://docs.gcore.com/fastedge/getting-started.md).
- Config versus secret: [application management](https://docs.gcore.com/fastedge/manage-apps.md) and [Secrets Manager](https://docs.gcore.com/fastedge/secrets-manager/manage-secrets.md).
- Rotating secrets: [slots](https://docs.gcore.com/fastedge/secrets-manager/slots.md).
- Durable or per-location state: [Edge Storage versus Cache](https://docs.gcore.com/fastedge/kv-stores/how-it-works.md).
- Starting from a template: [templates](https://docs.gcore.com/fastedge/create-manage-templates.md).
