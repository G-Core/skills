# WAAP API

The [WAAP API reference](https://docs.gcore.com/api-reference/waap.md) lists every endpoint group. All calls take a WAAP domain ID, which the [API discovery guide](https://docs.gcore.com/waap/api-discovery-and-protection/api-discovery.md) says is visible in the Customer Portal URL for the domain.

| Task | Documentation |
| --- | --- |
| List domains, read status, switch mode | [Domains](https://docs.gcore.com/api-reference/waap/domains/list-domains.md) and [domain management guide](https://docs.gcore.com/waap/getting-started/manage-domains.md) |
| Check whether WAAP is active on the account, read usage | [WAAP service](https://docs.gcore.com/api-reference/waap/waap-service/get-waap-service-details.md) |
| Turn a built-in rule set on or off | [Policies](https://docs.gcore.com/api-reference/waap/policies/list-domain-policies.md) |
| Exempt traffic from a built-in rule | [Policy overrides](https://docs.gcore.com/api-reference/waap/policy-overrides/retrieve-policy-overrides.md) and [guide](https://docs.gcore.com/waap/waap-rules/policy-overrides.md) |
| Block or allow IPs | [Firewall rules](https://docs.gcore.com/api-reference/waap/firewall-rules/list-account-firewall-rules.md) |
| Match requests and set an action | [Custom rules](https://docs.gcore.com/api-reference/waap/custom-rules/retrieve-a-domainss-custom-rules.md) and [Advanced rules](https://docs.gcore.com/api-reference/waap/advanced-rules/retrieve-advanced-rules.md) |
| Read traffic and security events | [Analytics](https://docs.gcore.com/api-reference/waap/analytics/get-security-events.md) |
| List discovered API paths | [API discovery](https://docs.gcore.com/api-reference/waap/api-discovery/retrieve-a-list-of-api-paths.md) |

Authentication and list pagination are described in the [REST API overview](https://docs.gcore.com/developer-tools/rest-api/overview.md) and [Pagination](https://docs.gcore.com/developer-tools/rest-api/pagination.md).
