# Secrets Manager patterns

| Goal | Combine | Read |
| --- | --- | --- |
| HTTPS on a load balancer | Secret, Terminated HTTPS listener | [Configure secrets for HTTPS load balancer](https://docs.gcore.com/cloud/secrets-manager/upload-a-pkcs12-file.md) |
| Several domains on one listener | Several secrets, SNI | [Add TLS certificates to a load balancer](https://docs.gcore.com/cloud/networking/load-balancers/add-certificates-to-load-balancer.md) |
| Encrypted connection to backends | Server and CA certificate secrets | [Configure mutual TLS authentication](https://docs.gcore.com/cloud/networking/load-balancers/configure-mtls-authentication.md) |
| Certificates from local PEM files in Terraform | `gcore_cloud_secret` with write-only fields | [Terraform resource](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/cloud_secret.md) |
