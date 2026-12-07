# CDN patterns

| Goal | Combine | Read |
| --- | --- | --- |
| Accelerate a website | Origin group, resource, CNAME at the DNS provider | [Create a CDN resource](https://docs.gcore.com/cdn/getting-started/create-a-cdn-resource/create-a-cdn-resource.md) |
| Serve HTTPS on a custom domain | Resource, certificate attached to it | [Add an SSL certificate](https://docs.gcore.com/cdn/ssl-certificates/add-an-ssl-certificate-to-deliver-content-over-https.md) |
| Deliver files from Gcore storage | Bucket, origin group of type S3, resource | [Storage as a CDN origin](https://docs.gcore.com/storage/use-storage-as-the-origin-for-your-cdn-resource.md) |
| Restrict links to signed, expiring URLs | Resource option plus a signing key in your backend | [Configure secure token](https://docs.gcore.com/cdn/cdn-resource-options/security/use-a-secure-token/configure-and-use-secure-token.md) |
| Cache one path differently | Resource plus a rule, or a rule template | [Create a rule](https://docs.gcore.com/cdn/cdn-resource-options/rules-for-particular-files/create-a-rule-manually-or-from-a-template-to-configure-settings-for-particular-files.md) |
| Run code on requests or responses | Resource plus a FastEdge CDN application | [Extend CDN with FastEdge](https://docs.gcore.com/cdn/getting-started/integrate-cdn-with-fastedge.md) |
| Ship request logs to your storage | Logs uploader target, policy and config | [Logs Uploader](https://docs.gcore.com/cdn/logs/logs-uploader.md) |
