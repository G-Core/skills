# WAAP patterns

| Goal | Combine | Read |
| --- | --- | --- |
| Protect a new site safely | Domain in Monitoring mode, review events, add allow rules, switch to Protection | [Configure WAAP for a new domain](https://docs.gcore.com/waap/getting-started/configure-waap-for-a-domain.md) |
| Block or allow specific IPs | Firewall rule | [IP allowlist and blocklist](https://docs.gcore.com/waap/firewall/ip-allowlist-and-blocklist.md) |
| Stop a false positive without disabling a rule | Policy override | [Policy overrides](https://docs.gcore.com/waap/waap-rules/policy-overrides.md) |
| Rate limit or filter on request fields | Custom or advanced rule | [Advanced rules](https://docs.gcore.com/waap/waap-rules/advanced-rules.md) |
| Stop scrapers and other bots, but let search engines in | Bot Attacks rules, Known Bots policies | [Anti-automation and bot protection](https://docs.gcore.com/waap/waap-policies/anti-automation-and-bot-protection.md), [Known Bots](https://docs.gcore.com/waap/waap-policies/known-bots.md) |
| Protect an API | API discovery, base path, reserved tags | [API discovery and protection](https://docs.gcore.com/waap/api-discovery-and-protection.md) |
| Manage everything as code | Domain, policy and rule resources | [Manage WAAP via Terraform](https://docs.gcore.com/waap/manage-waap-via-terraform.md) |
