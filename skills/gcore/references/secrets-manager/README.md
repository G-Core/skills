# Secrets Manager

Stores TLS certificates and private keys in a cloud region so HTTPS [load balancers](../load-balancers/README.md) can use them. The documentation covers this use only; for other secrets check the [API reference](https://docs.gcore.com/api-reference/cloud/secrets.md) before assuming support.

## Start here

- [Configure secrets for HTTPS load balancer](https://docs.gcore.com/cloud/secrets-manager/upload-a-pkcs12-file.md): upload a PKCS12 file or add certificate fields.
- [api.md](./api.md): secrets endpoints.
- [configuration.md](./configuration.md): the Terraform resource and input choices.
- [patterns.md](./patterns.md): common setups.
- [gotchas.md](./gotchas.md): deletion, update and encoding rules.
- [Edge Cloud docs index](https://docs.gcore.com/cloud/llms.txt): section Secrets manager.
