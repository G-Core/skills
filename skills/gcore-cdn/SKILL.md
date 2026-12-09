---
name: gcore-cdn
description: Use when an agent must put a website or files behind Gcore CDN - creating an origin group and CDN resource, pointing a custom domain by CNAME, attaching an own or Let's Encrypt certificate, adding cache or file rules, purging or prefetching, exporting logs, or checking that delivery works.
---

# Gcore CDN procedure

Order for serving content through Gcore CDN. Product reference: the `gcore` skill, `references/cdn/`. Model: a resource points at an origin group ([how CDN works](https://docs.gcore.com/cdn/how-cdn-works.md)).

## Before you start

- API token in `GCORE_API_KEY`: [authentication](https://docs.gcore.com/developer-tools/rest-api/authentication.md). CDN is account-wide, no project or region.
- Tool: the order below holds for any tool. [CDN API](https://docs.gcore.com/api-reference/cdn.md); Terraform resources are listed in `references/cdn/configuration.md` of the `gcore` skill.
- A custom domain whose DNS you can edit. If the zone is on Gcore, use the `gcore-dns` skill.
- If the origin restricts access, allow the CDN first: [origin access](https://docs.gcore.com/cdn/getting-started/configure-an-origin/add-cdn-servers-to-the-origin-acl-whitelist.md).

## Procedure

1. **Origin group.** The resource refers to it, so it comes first. An origin can be a URL, S3 storage or a FastEdge app ([origin groups](https://docs.gcore.com/cdn/add-an-origin-group.md)). The API can also create it inside the resource request ([create a resource](https://docs.gcore.com/cdn/getting-started/create-a-cdn-resource/create-a-cdn-resource.md)).
2. **CDN resource.** Needs the delivery domain and the origin group ID. Page: [create a resource](https://docs.gcore.com/cdn/getting-started/create-a-cdn-resource/create-a-cdn-resource.md); the origin protocol is set per [origin settings](https://docs.gcore.com/cdn/cdn-resource-options/general/specify-an-origin-and-the-origin-pull-protocol.md).
3. **CNAME.** For a custom domain, add a CNAME at the DNS provider pointing to the account CNAME, not the resource ID ([create a resource](https://docs.gcore.com/cdn/getting-started/create-a-cdn-resource/create-a-cdn-resource.md), [custom domain](https://docs.gcore.com/cdn/cdn-resource-options/general/create-and-set-a-custom-domain-for-the-content-delivery-via-cdn.md)). If the hostname already serves HTTPS, finish step 4 first and switch the CNAME only when HTTPS works on the CDN.
4. **HTTPS.** Own certificate: [upload and attach](https://docs.gcore.com/cdn/ssl-certificates/configure-your-own-ssl-certificate.md). Free certificate: [Let's Encrypt](https://docs.gcore.com/cdn/ssl-certificates/configure-a-lets-encrypt-certificate.md); it only issues for an existing resource. HTTP-01 validation needs the CNAME pointing at Gcore and no rule blocking the validation path. [DNS-01](https://docs.gcore.com/cdn/ssl-certificates/use-dns-01-for-a-lets-encrypt-certificate.md) validates through delegated names, so it works before traffic passes through Gcore and when HTTP-01 cannot reach the host. Overview: [certificates](https://docs.gcore.com/cdn/ssl-certificates/add-an-ssl-certificate-to-deliver-content-over-https.md).
5. **Cache and rules.** Rules need the resource ID. [Cache lifetime](https://docs.gcore.com/cdn/cdn-resource-options/cache/specify-cache-lifetime-on-a-cdn-resource-or-origin.md); [rules](https://docs.gcore.com/cdn/cdn-resource-options/rules-for-particular-files/create-a-rule-manually-or-from-a-template-to-configure-settings-for-particular-files.md).
6. **Purge and prefetch, when content changes.** [Purge](https://docs.gcore.com/cdn/clear-cdn-resource-cache-by-url-pattern-or-all.md), [prefetch](https://docs.gcore.com/cdn/load-the-content-to-cdn-before-users-request-it.md). Both are calls to the [CDN API](https://docs.gcore.com/api-reference/cdn.md).
7. **Logs, optional.** A policy and a target come first; the configuration takes both IDs and links them to resources ([Logs Uploader](https://docs.gcore.com/cdn/logs/logs-uploader.md)). It must be enabled on the account. Viewing: [log viewer](https://docs.gcore.com/cdn/logs/log-viewer-view-and-download-cdn-resource-logs.md).

## Verify

- The CNAME is live: look it up with dig ([create a resource](https://docs.gcore.com/cdn/getting-started/create-a-cdn-resource/create-a-cdn-resource.md)). Propagation can take up to 24 hours.
- Request a file and read the `Cache` response header ([prefetch](https://docs.gcore.com/cdn/load-the-content-to-cdn-before-users-request-it.md)).
- Certificate status: [Let's Encrypt page](https://docs.gcore.com/cdn/ssl-certificates/configure-a-lets-encrypt-certificate.md).
- Failures: [common setup issues](https://docs.gcore.com/cdn/troubleshooting/common-setup-issues.md), [content unavailable](https://docs.gcore.com/cdn/troubleshooting/content-is-unavailable-after-a-cdn-resource-creation-how-to-solve-the-issue.md).

## Undo

In this order, so users are not sent to a resource that no longer serves:

1. Point the DNS record back at the previous target and wait for its TTL to expire.
2. Suspend the resource, which stops delivery, then delete it ([resource states](https://docs.gcore.com/cdn/about-cdn-resources-interface-how-it-is-arranged.md)).
3. Delete the origin group only if no other resource or rule uses it; the API refuses otherwise ([delete origin group](https://docs.gcore.com/api-reference/cdn/origins/delete-origin-group.md)).

A certificate selected on a resource cannot be deleted; select a replacement on every connected resource first ([own certificate](https://docs.gcore.com/cdn/ssl-certificates/configure-your-own-ssl-certificate.md)).

## Do not

- Do not use a catch-all rule on a resource that needs Let's Encrypt; it blocks validation ([Let's Encrypt](https://docs.gcore.com/cdn/ssl-certificates/configure-a-lets-encrypt-certificate.md)).
- Do not set Cloudflare to flatten all CNAMEs on a Let's Encrypt host (same page).
