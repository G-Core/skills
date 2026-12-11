# Container as a Service gotchas

Read the linked page before applying a fix.

| Symptom or decision | What to do, and where it is documented |
| --- | --- |
| New customer wants to use the service | Closed to new customers; access is limited to those with recent container usage in the region. Offer Managed Kubernetes or Virtual Machines instead. [About container as a service](https://docs.gcore.com/cloud/caas.md) |
| Exposing more than one port | One port per container; use another container for more ports. [Create a container](https://docs.gcore.com/cloud/caas/create-a-container.md#step-2-specify-port) |
| Expecting scale to and from zero on non-HTTP triggers | Only the HTTP requests trigger can scale to and from zero. Use it, or keep a minimum of one. [Autoscaling](https://docs.gcore.com/cloud/caas/create-a-container.md#step-4-configure-autoscaling) |
| Unexpected scaling behaviour | Very small cooldown or HTTP scaling values can cause it. [Autoscaling](https://docs.gcore.com/cloud/caas/create-a-container.md#step-4-configure-autoscaling) |
| Stop or start returns 405 | Send `is_disabled` as the only field in the PATCH body. Change other settings in a separate request. [Manage containers](https://docs.gcore.com/cloud/caas/manage-containers.md#rest-api) |
| Deleting a container | Deleting it deletes its logs. Export the logs you need first. [Manage containers](https://docs.gcore.com/cloud/caas/manage-containers.md#logs) |
| Enabling logging | Logging is a paid feature; tell the user before you enable it. [Create a container](https://docs.gcore.com/cloud/caas/create-a-container.md#step-7-optional-enable-logging) |
| Tearing down a container with a private registry | Clean up in order: container, pull secret, registry user, registry. [Use a private registry](https://docs.gcore.com/cloud/caas/use-a-private-registry.md) |
| Registry user secret is needed again | The secret is returned once. Store it at creation, or create a new registry user. [Use a private registry](https://docs.gcore.com/cloud/caas/use-a-private-registry.md) |
