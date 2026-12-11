# Container Registry patterns

| Want | Combine | Read |
| --- | --- | --- |
| Store an image for Gcore services | Registry, user with push and pull, docker login and push | [Create a Container Registry](https://docs.gcore.com/cloud/container-registry/create-container-registry.md) |
| Run that image in a container | Pull secret from the registry user, container | [Use a private registry](https://docs.gcore.com/cloud/caas/use-a-private-registry.md) |
| Read-only access for a deployment | A user with pull permission only | [Manage users](https://docs.gcore.com/cloud/container-registry/manage-container-registries.md#manage-users) |
| Free space | Delete images, artifacts or tags, or change the storage limit | [Manage images](https://docs.gcore.com/cloud/container-registry/manage-container-registries.md#manage-images) |
