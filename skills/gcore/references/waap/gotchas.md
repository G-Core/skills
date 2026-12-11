# WAAP gotchas

Read the linked page before applying a fix.

| Symptom or decision | What to do, and where it is documented |
| --- | --- |
| Creating a new domain with rules | A new domain starts in Monitoring mode, which allows all traffic whatever rules exist; switch to Protection after reviewing events. [Configure WAAP for a new domain](https://docs.gcore.com/waap/getting-started/configure-waap-for-a-domain.md) |
| Enabling WAAP on a live domain | It diverts all traffic to Gcore's network and can briefly disrupt users; do it in a low-traffic period. [Configure WAAP for a new domain](https://docs.gcore.com/waap/getting-started/configure-waap-for-a-domain.md) |
| Re-enabling the CDN resource from the CDN page | It resets the mode to Monitoring. [Domain management](https://docs.gcore.com/waap/getting-started/manage-domains.md) |
| Deleting a domain | It removes all its rules and cannot be undone, and only a Disabled domain can be deleted. The API can only switch between `active` and `monitor`, so disable in the portal first. [Domain management](https://docs.gcore.com/waap/getting-started/manage-domains.md) |
| Bot protection or Known Bots settings are missing | These policy groups are only in the Pro and Enterprise plans. [Anti-automation and bot protection](https://docs.gcore.com/waap/waap-policies/anti-automation-and-bot-protection.md) |
| Disabling a domain to stop charges | A disabled domain is still billed for the current month. [Billing](https://docs.gcore.com/waap/getting-started/billing.md) |
| 429 "domain is still being propagated" when creating rules with a new domain | Creating rules in the same apply as a new domain can fail this way; apply again (documented for provider v0). [Manage WAAP via Terraform](https://docs.gcore.com/waap/manage-waap-via-terraform.md) |
| Removing a `gcore_waap_domain_policy` resource | It leaves the policy in its last mode. [Policy resource](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/waap_domain_policy.md) |
| Provider rejects an IPv6 value in a firewall rule | Values must be in the canonical lowercase compressed form. [Firewall rule resource](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/waap_domain_firewall_rule.md) |
| Giving an advanced rule more than one action | An advanced rule takes exactly one action. [Advanced rule resource](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/waap_domain_advanced_rule.md) |
| A policy override stops suppressing | It goes stale when its target rule is deleted or disabled. [Policy overrides](https://docs.gcore.com/waap/waap-rules/policy-overrides.md) |
| L7 DDoS events are recorded but nothing is blocked | The domain is in Monitoring mode, which only detects and logs. Check that legitimate traffic will pass, then switch to Protection mode. [L7 DDoS protection](https://docs.gcore.com/waap/ddos-protection.md) |
| Adding a message to the Browser validation page | Not possible; every other response page takes a message. [Response pages](https://docs.gcore.com/waap/response-pages/create-custom-response-pages.md) |
