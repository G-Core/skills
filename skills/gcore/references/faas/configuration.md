# Function as a Service configuration

No Terraform resource in provider v2. Use the [API](./api.md).

| Decision | Documentation |
| --- | --- |
| Whether the region and project still have access | [About Function as a Service](https://docs.gcore.com/cloud/faas/about-function-as-a-service.md) |
| Runtime and version | [About Function as a Service](https://docs.gcore.com/cloud/faas/about-function-as-a-service.md#features-of-gcore-faas), [code examples](https://docs.gcore.com/cloud/faas/code-examples-for-supported-faas-runtimes.md) |
| Minimum pods: zero scales to zero, above zero keeps pods running and billed | [Function execution](https://docs.gcore.com/cloud/faas/about-function-as-a-service.md#function-execution) |
| Maximum pods, pod lifetime, environment variables | [Features](https://docs.gcore.com/cloud/faas/about-function-as-a-service.md#features-of-gcore-faas) |
| Whether the endpoint needs an API key | [API keys](https://docs.gcore.com/cloud/faas/authenticate-to-functions-with-api-keys.md) |
