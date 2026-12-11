# DDoS Protection configuration

No Terraform resource exists for this product. Use the portal, or the [API](https://docs.gcore.com/api-reference/ddos-protection.md), which is an Enterprise feature. One TCP or UDP service without a routable prefix uses [Edge Proxy](https://docs.gcore.com/edge-proxy/how-protection-works.md) instead. Both points: [How DDoS Protection works](https://docs.gcore.com/ddos-protection/about-ddos-protection.md).

Order for Advanced protection of a network, from [Service activation](https://docs.gcore.com/ddos-protection/onboarding-service/service-activation.md):

1. [Plan activation](https://docs.gcore.com/ddos-protection/onboarding-service/plan-activation.md)
2. [Network submission](https://docs.gcore.com/ddos-protection/onboarding-service/network-submission.md)
3. [Review and approval](https://docs.gcore.com/ddos-protection/onboarding-service/review-and-approval.md)
4. [Network configuration](https://docs.gcore.com/ddos-protection/onboarding-service/network-configuration.md), then a [GRE tunnel](https://docs.gcore.com/ddos-protection/onboarding-service/gre-tunneling/set-a-gre-tunnel-with-gcore.md)

Decide before you start:

- Basic or Advanced: [How DDoS Protection works](https://docs.gcore.com/ddos-protection/about-ddos-protection.md).
- Plan, by clean traffic volume and number of prefixes: [Plan activation](https://docs.gcore.com/ddos-protection/onboarding-service/plan-activation.md).
- Default or custom profile: [Custom protection profile](https://docs.gcore.com/ddos-protection/onboarding-service/custom-protection-profile-configuration.md).

Bare Metal servers use a separate, cloud-side procedure: [About](https://docs.gcore.com/cloud/bare-metal-servers/advanced-ddos-protection/about-advanced-ddos-protection-for-bare-metal-servers.md) and [activate](https://docs.gcore.com/cloud/bare-metal-servers/advanced-ddos-protection/activate-advanced-ddos-protection-for-bare-metal-servers.md).
