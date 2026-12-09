# CDN gotchas

Read the linked page before applying a fix.

| Symptom or decision | What to do, and where it is documented |
| --- | --- |
| Changing `cname` on an existing resource | It cannot be changed after creation. [Create a resource](https://docs.gcore.com/cdn/getting-started/create-a-cdn-resource/create-a-cdn-resource.md) |
| New resource returns 503 | Can last about 20 minutes while it propagates; also when the origin blocks CDN IPs. [Setup issues](https://docs.gcore.com/cdn/troubleshooting/common-setup-issues.md) |
| ERR_TOO_MANY_REDIRECTS | Both the CDN and the origin redirect HTTP to HTTPS. [Setup issues](https://docs.gcore.com/cdn/troubleshooting/common-setup-issues.md) |
| A second certificate on a resource | Only one certificate per resource. [Add SSL certificate](https://docs.gcore.com/cdn/ssl-certificates/add-an-ssl-certificate-to-deliver-content-over-https.md) |
| Let's Encrypt certificate request | Needs a custom domain, rejects wildcards, one certificate per resource. [Let's Encrypt certificate](https://docs.gcore.com/cdn/ssl-certificates/configure-a-lets-encrypt-certificate.md) |
| Enabling a secure token | The CDN validates it, so the origin must stay reachable without one. [Secure token](https://docs.gcore.com/cdn/cdn-resource-options/security/use-a-secure-token/configure-and-use-secure-token.md) |
| Purge call accepted, unclear if it finished | The response only accepts it; read purge history. [Purge cache](https://docs.gcore.com/api-reference/cdn/tools/purge-cache.md), [Purge history](https://docs.gcore.com/api-reference/cdn/purge-history/get-purges-history-list.md) |
| Purge by URL leaves a version cached | With a Vary header from the origin, it removes only one version. [Purging](https://docs.gcore.com/cdn/clear-cdn-resource-cache-by-url-pattern-or-all.md) |
| Editing options on a resource with a preset | Preset options cannot be edited; changing the preset or object replaces the association. [`gcore_cdn_applied_preset`](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/cdn_applied_preset.md) |
| Enabling origin shielding | Paid option; enabling without it returns an API error. [`gcore_cdn_origin_shielding`](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/cdn_origin_shielding.md) |
| Video delivery setup | Needs a paid plan and Support approval for HLS and DASH. [Overview](https://docs.gcore.com/cdn/getting-started/create-a-cdn-resource/overview.md) |
| Deleting a rule fails because it is active | Only suspended rules can be deleted; set `active` to `false` first. [Rules](https://docs.gcore.com/cdn/cdn-resource-options/rules-for-particular-files/create-a-rule-manually-or-from-a-template-to-configure-settings-for-particular-files.md) |
| Rotating the access keys of a private S3 origin | Saved keys are shown masked; enter the new pair with the pencil icons and check the CDN can fetch a private object before revoking the old key. [Private bucket as origin](https://docs.gcore.com/cdn/cdn-resource-options/general/use-a-private-bucket-as-an-origin.md) |
| Building a signed URL for a CDN resource | Put `md5` and `expires` in the query string; the path form shown for Video Streaming is a different format. [Secure token](https://docs.gcore.com/cdn/cdn-resource-options/security/use-a-secure-token/configure-and-use-secure-token.md) |
