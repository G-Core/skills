---
name: gcore-cdn
description: Use when an agent must put a website or files behind Gcore CDN - creating an origin group (gcore_cdn_origin_group) and CDN resource (gcore_cdn_resource), pointing a custom domain by CNAME, attaching an own or Let's Encrypt certificate, adding cache or file rules, purging or prefetching, exporting logs, or checking that delivery works.
---

# Gcore CDN procedure

Order for serving content through Gcore CDN. Reference: [cdn](../gcore/references/cdn/README.md). Model: a resource points at an origin group ([how CDN works](https://docs.gcore.com/cdn/how-cdn-works.md)).

## Before you start

- API token in `GCORE_API_KEY`: [authentication](https://docs.gcore.com/developer-tools/rest-api/authentication.md). CDN is account-wide, no project or region.
- Tool: Terraform provider v2 ([provider](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/index.md)) or the [CDN API](https://docs.gcore.com/api-reference/cdn).
- A custom domain whose DNS you can edit. If the zone is on Gcore, see [gcore-dns](../gcore-dns/SKILL.md).
- If the origin restricts access, allow the CDN first: [origin access](https://docs.gcore.com/cdn/getting-started/configure-an-origin/add-cdn-servers-to-the-origin-acl-whitelist.md).

## Procedure

1. **Origin group.** The resource refers to it, so it comes first. An origin can be a URL, S3 storage or a FastEdge app ([origin groups](https://docs.gcore.com/cdn/add-an-origin-group.md)). TF: [gcore_cdn_origin_group](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/cdn_origin_group.md). The API can also create it inside the resource request ([create a resource](https://docs.gcore.com/cdn/getting-started/create-a-cdn-resource/create-a-cdn-resource.md)).
2. **CDN resource.** Needs the delivery domain and the origin group ID. TF: [gcore_cdn_resource](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/cdn_resource.md). Page: [create a resource](https://docs.gcore.com/cdn/getting-started/create-a-cdn-resource/create-a-cdn-resource.md); the origin protocol is set per [origin settings](https://docs.gcore.com/cdn/cdn-resource-options/general/specify-an-origin-and-the-origin-pull-protocol.md).
3. **CNAME.** For a custom domain, add a CNAME at the DNS provider pointing to the account CNAME, not the resource ID ([create a resource](https://docs.gcore.com/cdn/getting-started/create-a-cdn-resource/create-a-cdn-resource.md), [custom domain](https://docs.gcore.com/cdn/cdn-resource-options/general/create-and-set-a-custom-domain-for-the-content-delivery-via-cdn.md)). Terraform does not create this record; for a Gcore zone use [gcore_dns_zone_rrset](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/dns_zone_rrset.md).
4. **HTTPS.** Own certificate: [upload and attach](https://docs.gcore.com/cdn/ssl-certificates/configure-your-own-ssl-certificate.md). Free certificate: [Let's Encrypt](https://docs.gcore.com/cdn/ssl-certificates/configure-a-lets-encrypt-certificate.md); it only issues for an existing resource, needs the CNAME pointing at Gcore, and no rule may block the validation path. Use [DNS-01](https://docs.gcore.com/cdn/ssl-certificates/use-dns-01-for-a-lets-encrypt-certificate.md) when HTTP-01 cannot reach the host. Overview: [certificates](https://docs.gcore.com/cdn/ssl-certificates/add-an-ssl-certificate-to-deliver-content-over-https.md). TF: [gcore_cdn_certificate](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/cdn_certificate.md), then set the certificate on the resource.
5. **Cache and rules.** Rules need the resource ID. [Cache lifetime](https://docs.gcore.com/cdn/cdn-resource-options/cache/specify-cache-lifetime-on-a-cdn-resource-or-origin.md); [rules](https://docs.gcore.com/cdn/cdn-resource-options/rules-for-particular-files/create-a-rule-manually-or-from-a-template-to-configure-settings-for-particular-files.md). TF: [gcore_cdn_resource_rule](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/cdn_resource_rule.md), [gcore_cdn_rule_template](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/cdn_rule_template.md), [gcore_cdn_origin_shielding](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/cdn_origin_shielding.md).
6. **Purge and prefetch, when content changes.** [Purge](https://docs.gcore.com/cdn/clear-cdn-resource-cache-by-url-pattern-or-all.md), [prefetch](https://docs.gcore.com/cdn/load-the-content-to-cdn-before-users-request-it.md). The provider's [resource list](https://github.com/G-Core/terraform-provider-gcore/tree/v2/docs/resources) has no purge or prefetch resource; use the [CDN API](https://docs.gcore.com/api-reference/cdn).
7. **Logs, optional.** A policy and a target come first; the configuration takes both IDs and links them to resources ([Logs Uploader](https://docs.gcore.com/cdn/logs/logs-uploader.md)). It must be enabled on the account. TF: [policy](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/cdn_logs_uploader_policy.md), [target](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/cdn_logs_uploader_target.md), [config](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/cdn_logs_uploader_config.md). Viewing: [log viewer](https://docs.gcore.com/cdn/logs/log-viewer-view-and-download-cdn-resource-logs.md).

## Verify

- The CNAME is live: look it up with dig ([create a resource](https://docs.gcore.com/cdn/getting-started/create-a-cdn-resource/create-a-cdn-resource.md)). Propagation can take up to 24 hours.
- Request a file and read the `Cache` response header ([prefetch](https://docs.gcore.com/cdn/load-the-content-to-cdn-before-users-request-it.md)).
- Certificate status: [Let's Encrypt page](https://docs.gcore.com/cdn/ssl-certificates/configure-a-lets-encrypt-certificate.md).
- Failures: [common setup issues](https://docs.gcore.com/cdn/troubleshooting/common-setup-issues.md), [content unavailable](https://docs.gcore.com/cdn/troubleshooting/content-is-unavailable-after-a-cdn-resource-creation-how-to-solve-the-issue.md).

## Undo

Remove the resource, then the origin group, in Terraform ([create a resource](https://docs.gcore.com/cdn/getting-started/create-a-cdn-resource/create-a-cdn-resource.md)). A certificate selected on a resource cannot be deleted; select a replacement on every connected resource first ([own certificate](https://docs.gcore.com/cdn/ssl-certificates/configure-your-own-ssl-certificate.md)).

## Do not

- Do not use a catch-all rule on a resource that needs Let's Encrypt; it blocks validation ([Let's Encrypt](https://docs.gcore.com/cdn/ssl-certificates/configure-a-lets-encrypt-certificate.md)).
- Do not set Cloudflare to flatten all CNAMEs on a Let's Encrypt host (same page).
