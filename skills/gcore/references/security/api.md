# DDoS Protection API

The [DDoS Protection API reference](https://docs.gcore.com/api-reference/ddos-protection.md) covers protected networks, protection profiles, protection templates, BGP announcements and event logs. Its overview describes the quick-start order: find a template, create a profile from it, then submit the network.

| Task | Documentation |
| --- | --- |
| Submit a network and follow its status | [Network submission](https://docs.gcore.com/ddos-protection/onboarding-service/network-submission.md) |
| Set GRE endpoint and profile | [Network configuration](https://docs.gcore.com/ddos-protection/onboarding-service/network-configuration.md) |
| Create and apply a custom profile | [Custom profile](https://docs.gcore.com/ddos-protection/onboarding-service/custom-protection-profile-configuration.md) and [apply it](https://docs.gcore.com/ddos-protection/onboarding-service/apply-a-custom-profile-to-a-protected-network.md) |
| Check access status for Cloud resources | [Get DDoS protection access status](https://docs.gcore.com/api-reference/cloud/ddos-protection/get-ddos-protection-access-status.md) |

Creating a network returns a `PENDING` status; review continues in the portal flow. Calls need an [API token](https://docs.gcore.com/account-settings/api-tokens.md). The guide on [How DDoS Protection works](https://docs.gcore.com/ddos-protection/about-ddos-protection.md) states that API access is an Enterprise feature.
