# Secrets Manager gotchas

Read the linked page before applying a fix.

| Symptom or decision | What to do, and where it is documented |
| --- | --- |
| Deleting a secret used by a listener | It cannot be deleted while in use. On a live listener, set the replacement certificate with a listener update, then delete the old secret; delete the listener first only when retiring it. [Certificates](https://docs.gcore.com/cloud/networking/load-balancers/add-certificates-to-load-balancer.md) |
| Deciding what goes in the chain file | It holds only the intermediate and root certificates, not the domain certificate. [Configure secrets](https://docs.gcore.com/cloud/secrets-manager/upload-a-pkcs12-file.md) |
| Secret creation fails with base64 content | Set `payload_content_type` to `application/octet-stream`. With `text/plain` and base64 encoding, creation fails. [mTLS](https://docs.gcore.com/cloud/networking/load-balancers/configure-mtls-authentication.md) |
| Updating a secret | It cannot be updated in place; in Terraform, raising the payload version replaces it with a new ID. A listener blocks deleting the old secret, so add `lifecycle { create_before_destroy = true }` and reference the secret ID from the listener. [Terraform resource](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/cloud_secret.md) |
| An imported secret has no certificate material in state | The API never returns the payload. [Terraform resource](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/cloud_secret.md) |
