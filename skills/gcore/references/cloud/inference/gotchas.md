# Everywhere Inference gotchas

Read the linked page before applying a fix.

| Symptom or decision | What to do, and where it is documented |
| --- | --- |
| Choosing a flavor for a deployment | Account quota must cover the chosen flavor; request an increase if it does not. [Deploy a custom model](https://docs.gcore.com/edge-ai/everywhere-inference/ai-models/deploy-a-custom-model.md) |
| Enabling modules of a catalog application | Each enabled module uses one inference instance from the quota. [Deploy from the catalog](https://docs.gcore.com/edge-ai/everywhere-inference/ai-models/deploy-from-catalog.md) |
| Editing an existing registry | Its name and URL cannot be edited, only its credentials; delete and re-add to change host. [Manage registries](https://docs.gcore.com/edge-ai/everywhere-inference/container-image-registries/manage-registries.md) |
| Entering a registry URL | The URL is the hostname only; the image path goes in the model image URL. [Add a registry](https://docs.gcore.com/edge-ai/everywhere-inference/container-image-registries/add-a-registry.md) |
| Updated image does not take effect | Reuse of a container tag can leave Kubernetes on an outdated image; assign a new tag on updates. [Prepare a custom model](https://docs.gcore.com/edge-ai/everywhere-inference/ai-models/prepare-a-custom-ai-model-for-deployment.md) |
| Deploying without an API key | Anyone with the endpoint URL can query the model and use your quota. [API key authentication](https://docs.gcore.com/edge-ai/everywhere-inference/api-keys/create-inference-deployment-with-auth.md) |
| Needing the key value after creation | It is shown once and cannot be retrieved. [API key authentication](https://docs.gcore.com/edge-ai/everywhere-inference/api-keys/create-inference-deployment-with-auth.md) |
| Deleting an API key returns HTTP 400 | A key linked to a deployment cannot be deleted until you unlink it. [API key authentication](https://docs.gcore.com/edge-ai/everywhere-inference/api-keys/create-inference-deployment-with-auth.md) |
| Changing the flavor of a running deployment | It restarts each running pod. [Manage deployments](https://docs.gcore.com/edge-ai/everywhere-inference/ai-models/manage-ai-model-deployments.md) |
| Setting `model` in a request | It must exactly match the identifier from the models endpoint. [Query a deployed model](https://docs.gcore.com/edge-ai/everywhere-inference/ai-models/query-deployed-model.md) |
| `auth_enabled: false` leaves authentication on | The keys stay linked. An empty `api_keys` list unlinks every key and makes the endpoint public. Send it only after the user confirms. [API key authentication](https://docs.gcore.com/edge-ai/everywhere-inference/api-keys/create-inference-deployment-with-auth.md) |
