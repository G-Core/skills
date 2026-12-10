# CDN configuration

Terraform provider v2 manages CDN ([provider setup](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/index.md)). Create the origin group, the resource, then the rest.

| Resource | Use |
| --- | --- |
| [`gcore_cdn_origin_group`](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/cdn_origin_group.md) | Origins with failover. |
| [`gcore_cdn_trusted_ca_certificate`](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/cdn_trusted_ca_certificate.md) | CA for an HTTPS origin. |
| [`gcore_cdn_certificate`](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/cdn_certificate.md) | Uploaded or Let's Encrypt certificate. |
| [`gcore_cdn_resource`](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/cdn_resource.md) | Hostname. |
| [`gcore_cdn_resource_rule`](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/cdn_resource_rule.md) | Overrides for a path. |
| [`gcore_cdn_rule_template`](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/cdn_rule_template.md) | Reusable rule. |
| [`gcore_cdn_applied_preset`](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/cdn_applied_preset.md) | Preset on a resource or rule. |
| [`gcore_cdn_origin_shielding`](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/cdn_origin_shielding.md) | One shield location. |
| [`gcore_cdn_logs_uploader_target`](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/cdn_logs_uploader_target.md) | Log destination. |
| [`gcore_cdn_logs_uploader_policy`](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/cdn_logs_uploader_policy.md) | Log format. |
| [`gcore_cdn_logs_uploader_config`](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/cdn_logs_uploader_config.md) | Joins them. |

Decide first: [resource type](https://docs.gcore.com/cdn/getting-started/create-a-cdn-resource/overview.md), [origin group](https://docs.gcore.com/cdn/add-an-origin-group.md), [pull protocol](https://docs.gcore.com/cdn/cdn-resource-options/general/specify-an-origin-and-the-origin-pull-protocol.md), and [HTTPS certificate](https://docs.gcore.com/cdn/ssl-certificates/add-an-ssl-certificate-to-deliver-content-over-https.md).
