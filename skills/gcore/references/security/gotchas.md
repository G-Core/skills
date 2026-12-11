# DDoS Protection gotchas

Read the linked page before applying a fix.

| Symptom or decision | What to do, and where it is documented |
| --- | --- |
| Choosing Basic or Advanced protection | Basic null-routes the attacked IP address when traffic exceeds a threshold, making it unreachable for legitimate users too; Advanced keeps it reachable. [How it works](https://docs.gcore.com/ddos-protection/about-ddos-protection.md) |
| Network submission form rejects the input | Submission needs a prefix, an AS number and a signed Letter of Authorization. The form rejects values outside the stated prefix length, AS range and file size. [Network submission](https://docs.gcore.com/ddos-protection/onboarding-service/network-submission.md) |
| Submitted network stays Pending | It stays Pending until review is done; contact support if the status does not change. [Troubleshooting](https://docs.gcore.com/ddos-protection/onboarding-service/troubleshooting.md) |
| A specific rule in a custom profile never matches | Rules are evaluated top to bottom and unmatched traffic is denied, so a catch-all above a specific rule hides it. [Custom protection profile](https://docs.gcore.com/ddos-protection/onboarding-service/custom-protection-profile-configuration.md) |
| Confusing the default "Basic" profile with free Basic mode, or changing a profile | The default "Basic" profile is not the free Basic mode; profile changes take effect immediately. Review the rules with the user before you apply a profile to a live network. [Network configuration](https://docs.gcore.com/ddos-protection/onboarding-service/network-configuration.md) |
| Enabling Advanced protection on Bare Metal | It works only on public or dedicated public interfaces, only in supported regions, and needs quota approval first. [Activate for Bare Metal](https://docs.gcore.com/cloud/bare-metal-servers/advanced-ddos-protection/activate-advanced-ddos-protection-for-bare-metal-servers.md) |
