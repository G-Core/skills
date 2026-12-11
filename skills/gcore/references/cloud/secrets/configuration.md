# Secrets Manager configuration

Terraform: [`gcore_cloud_secret`](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/cloud_secret.md). Create it before the listener that uses it ([`gcore_cloud_load_balancer_listener`](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/cloud_load_balancer_listener.md) takes the secret ID).

## Decisions before creating

- Input form: one base64-encoded PKCS12 file (portal or API), or separate certificate, chain and private key. Terraform takes only the separate PEM fields. [Configure secrets for HTTPS load balancer](https://docs.gcore.com/cloud/secrets-manager/upload-a-pkcs12-file.md)
- Certificate chain contents and order, and a DNS record pointing the domain at the balancer's VIP. [Configure secrets for HTTPS load balancer](https://docs.gcore.com/cloud/secrets-manager/upload-a-pkcs12-file.md)
- One default certificate or several with SNI. [Add TLS certificates to a load balancer](https://docs.gcore.com/cloud/networking/load-balancers/add-certificates-to-load-balancer.md)
- In Terraform, the certificate and key fields are write-only and are never kept in state. [Terraform resource](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/cloud_secret.md)
