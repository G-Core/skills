# Function as a Service patterns

| Goal | Combine | Read |
| --- | --- | --- |
| A low-traffic endpoint that costs nothing when idle | Minimum pods set to zero | [Function execution](https://docs.gcore.com/cloud/faas/about-function-as-a-service.md#function-execution) |
| A function with third-party dependencies | Declare dependencies as the runtime example shows | [Code examples](https://docs.gcore.com/cloud/faas/code-examples-for-supported-faas-runtimes.md) |
| Read the incoming request | Request object in the event | [Code examples](https://docs.gcore.com/cloud/faas/code-examples-for-supported-faas-runtimes.md) |
| A protected endpoint | API key sent in a request header | [API keys](https://docs.gcore.com/cloud/faas/authenticate-to-functions-with-api-keys.md) |
