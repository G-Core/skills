# Container Registry configuration

No Terraform resource in provider v2. Use the [API](api.md).

Order: registry first, then a user, then push images. Consumers such as [Container as a Service](../container-as-a-service/README.md) need the user credentials stored as a pull secret ([Use a private registry](https://docs.gcore.com/cloud/caas/use-a-private-registry.md)).

| Decision | Documentation |
| --- | --- |
| Region: use the one where the consuming services run | [Add a registry](https://docs.gcore.com/cloud/container-registry/create-container-registry.md#step-1-add-a-registry-to-the-customer-portal) |
| Registry name and storage limit | [Add a registry](https://docs.gcore.com/cloud/container-registry/create-container-registry.md#step-1-add-a-registry-to-the-customer-portal), [change the limit](https://docs.gcore.com/cloud/container-registry/manage-container-registries.md#change-storage-limit) |
| User permissions (pull only or push and pull) and credential expiry | [Create a user](https://docs.gcore.com/cloud/container-registry/create-container-registry.md#step-2-create-a-user) |
| Who may create registries (role needed) | [Create a Container Registry](https://docs.gcore.com/cloud/container-registry/create-container-registry.md) |
