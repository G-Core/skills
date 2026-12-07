# Container as a Service configuration

No Terraform resource in provider v2. Use the [API](./api.md). For a private image, create the [Container Registry](../container-registry/README.md) first.

| Decision | Documentation |
| --- | --- |
| Public or private image, and the startup command | [Create a container](https://docs.gcore.com/cloud/caas/create-a-container.md#step-1-add-a-container-image) |
| Credentials for a private registry | [Use a private registry](https://docs.gcore.com/cloud/caas/use-a-private-registry.md) |
| Port to expose | [Specify port](https://docs.gcore.com/cloud/caas/create-a-container.md#step-2-specify-port) |
| Flavor (mCPU and memory) | [Container configuration](https://docs.gcore.com/cloud/caas/create-a-container.md#step-3-select-container-configuration) |
| Replica range, cooldown and triggers | [Autoscaling](https://docs.gcore.com/cloud/caas/create-a-container.md#step-4-configure-autoscaling) |
| Idle lifetime before pod deletion | [Container lifetime](https://docs.gcore.com/cloud/caas/create-a-container.md#step-5-specify-container-lifetime) |
| Environment variables and logging | [Environment variables](https://docs.gcore.com/cloud/caas/create-a-container.md#step-6-optional-add-environment-variables), [logging](https://docs.gcore.com/cloud/caas/create-a-container.md#step-7-optional-enable-logging) |
