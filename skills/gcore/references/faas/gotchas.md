# Function as a Service gotchas

Read the linked page before applying a fix.

| Symptom or decision | What to do, and where it is documented |
| --- | --- |
| New customer wants to use the service, or API requests are refused | Closed to new customers; access is limited to those with recent function usage in the region, and API requests without access are refused. [About Function as a Service](https://docs.gcore.com/cloud/faas/about-function-as-a-service.md) |
| Choosing a minimum pod count above zero | It bills continuously, even without requests. [Function execution](https://docs.gcore.com/cloud/faas/about-function-as-a-service.md#function-execution) |
| API key is lost | The key is shown once and not stored; delete it and create a new one. [API keys](https://docs.gcore.com/cloud/faas/authenticate-to-functions-with-api-keys.md) |
| Requests get a 401 | Once keys protect the endpoint, requests without a valid key get a 401. [API keys](https://docs.gcore.com/cloud/faas/authenticate-to-functions-with-api-keys.md) |
