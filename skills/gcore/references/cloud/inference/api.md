# Everywhere Inference API

Inference sits in the [Edge Cloud API reference](https://docs.gcore.com/api-reference/cloud.md). Most calls need a project; the guides state that an [API token](https://docs.gcore.com/account-settings/api-tokens.md) and a [project ID](https://docs.gcore.com/api-reference/cloud/projects/list-projects.md) are required.

| Task | Documentation |
| --- | --- |
| Deploy, list and change a model deployment | Everywhere Inference: [create](https://docs.gcore.com/api-reference/cloud/everywhere-inference/create-inference-deployment.md), [list](https://docs.gcore.com/api-reference/cloud/everywhere-inference/list-inference-deployments.md), [update](https://docs.gcore.com/api-reference/cloud/everywhere-inference/update-inference-deployment.md) |
| Deploy a catalog application | Everywhere Inference Apps: [create](https://docs.gcore.com/api-reference/cloud/everywhere-inference-apps/create-inference-application-deployment.md), [list](https://docs.gcore.com/api-reference/cloud/everywhere-inference-apps/list-inference-application-deployments.md) |
| Read quotas | [Quotas](https://docs.gcore.com/api-reference/cloud/quotas/get-all-quotas.md) |
| Follow a started operation | [Tasks](https://docs.gcore.com/api-reference/cloud/tasks/list-tasks.md) |

The guides show API, SDK and curl examples at the bottom: [catalog deployment](https://docs.gcore.com/edge-ai/everywhere-inference/ai-models/deploy-from-catalog.md), [custom deployment](https://docs.gcore.com/edge-ai/everywhere-inference/ai-models/deploy-a-custom-model.md), [registries](https://docs.gcore.com/edge-ai/everywhere-inference/container-image-registries/add-a-registry.md) and [API keys](https://docs.gcore.com/edge-ai/everywhere-inference/api-keys/create-inference-deployment-with-auth.md).

To call a deployed model, see [Query a deployed model](https://docs.gcore.com/edge-ai/everywhere-inference/ai-models/query-deployed-model.md), which describes an OpenAI-compatible chat completions endpoint. Write operations in Edge Cloud return task IDs; see [Asynchronous operations](https://docs.gcore.com/developer-tools/rest-api/async-operations.md).
