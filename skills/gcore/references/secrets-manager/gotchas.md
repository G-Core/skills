# Secrets Manager gotchas

Read the linked page before applying a fix.

| Symptom or decision | What to do, and where it is documented |
| --- | --- |
| Deleting a secret used by a listener | It cannot be deleted; delete the listener first, then the secret, and recreate the listener if needed. [Configure secrets](https://docs.gcore.com/cloud/secrets-manager/upload-a-pkcs12-file.md) |
| Deciding what goes in the chain file | It holds only the intermediate and root certificates, not the domain certificate. [Configure secrets](https://docs.gcore.com/cloud/secrets-manager/upload-a-pkcs12-file.md) |
| Secret creation fails with base64 content | It fails with the plain-text payload type; the mTLS guide uses the octet-stream type. [mTLS](https://docs.gcore.com/cloud/networking/load-balancers/configure-mtls-authentication.md) |
| Updating a secret | It cannot be updated in place; in Terraform, raising the payload version replaces it with a new ID. [Terraform resource](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/cloud_secret.md) |
| An imported secret has no certificate material in state | The API never returns the payload. [Terraform resource](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/cloud_secret.md) |
