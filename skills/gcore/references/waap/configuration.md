# WAAP configuration

Terraform provider v2 resources. Each one needs the domain ID.

| Resource | Use |
| --- | --- |
| [`gcore_waap_domain`](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/waap_domain.md) | Sets a domain to `active` (Protection) or `monitor`. Supports import. |
| [`gcore_waap_domain_policy`](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/waap_domain_policy.md) | Turns one built-in policy on or off. |
| [`gcore_waap_domain_firewall_rule`](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/waap_domain_firewall_rule.md) | Allow or block an IP or IP range. |
| [`gcore_waap_domain_custom_rule`](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/waap_domain_custom_rule.md) | Match a request and allow, block, challenge or tag it. |
| [`gcore_waap_domain_advanced_rule`](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/waap_domain_advanced_rule.md) | Same, with a CEL expression for the condition. |

Rules and policies attach to a domain, so the domain comes first. The [Terraform guide](https://docs.gcore.com/waap/manage-waap-via-terraform.md) describes this for provider v0 (resource names differ); see [migrate v0 to v2](https://docs.gcore.com/developer-tools/terraform/migrate-v0-to-v2.md).

Decide before you start:

- How the domain gets traffic: from the WAAP Domains page or through a CDN resource. See [Configure WAAP for a new domain](https://docs.gcore.com/waap/getting-started/configure-waap-for-a-domain.md).
- Whether your plan includes the feature. Plans differ; see [Billing](https://docs.gcore.com/waap/getting-started/billing.md).
- Which rule type fits. See [Custom rules](https://docs.gcore.com/waap/waap-rules/custom-rules.md) and [Advanced rules](https://docs.gcore.com/waap/waap-rules/advanced-rules.md).
