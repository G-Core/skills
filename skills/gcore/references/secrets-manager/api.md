# Secrets Manager API

Calls need an API token, a project ID and a region ID: see the REST API section of [Configure secrets for HTTPS load balancer](https://docs.gcore.com/cloud/secrets-manager/upload-a-pkcs12-file.md). Write calls return a task ID: [Asynchronous operations and task polling](https://docs.gcore.com/developer-tools/rest-api/async-operations.md).

| Task | Documentation |
| --- | --- |
| All secrets endpoints | [Secrets API](https://docs.gcore.com/api-reference/cloud/secrets.md) |
| Create a secret | [Create secret](https://docs.gcore.com/api-reference/cloud/secrets/create-secret.md) |
| Use a secret in a listener | [Create listener](https://docs.gcore.com/api-reference/cloud/load-balancers/create-load-balancer-listener.md) |
| Secret payload type for backend mTLS | [Configure mutual TLS authentication](https://docs.gcore.com/cloud/networking/load-balancers/configure-mtls-authentication.md) |
