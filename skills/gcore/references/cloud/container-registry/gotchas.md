# Container Registry gotchas

Read the linked page before applying a fix.

| Symptom or decision | What to do, and where it is documented |
| --- | --- |
| Choosing a region for a registry | Only some regions have the service, and a registry should sit in the region of the services that pull from it. [Create a Container Registry](https://docs.gcore.com/cloud/container-registry/create-container-registry.md#step-1-add-a-registry-to-the-customer-portal) |
| Creating or managing registries | This needs the Project Administrator or Client Administrator role. [Create a Container Registry](https://docs.gcore.com/cloud/container-registry/create-container-registry.md) |
| User password is needed after the dialog closed | It cannot be read after the dialog closes; reset it instead. [Create a user](https://docs.gcore.com/cloud/container-registry/create-container-registry.md#step-2-create-a-user) |
| Choosing the username for Docker login | Use the full username shown in the password dialog. [Push an image](https://docs.gcore.com/cloud/container-registry/create-container-registry.md#step-3-push-an-image-to-the-container-registry) |
| Deleting a user | Deleting it immediately invalidates its Docker sessions. [Delete a user](https://docs.gcore.com/cloud/container-registry/manage-container-registries.md#delete-a-user) |
| Deleting a registry | Deleting permanently removes all its data and cannot be undone. [Delete a registry](https://docs.gcore.com/cloud/container-registry/manage-container-registries.md#delete-a-registry) |
| Setting up a retention policy | It is not available yet. [Container registry](https://docs.gcore.com/cloud/container-registry.md#features) |
