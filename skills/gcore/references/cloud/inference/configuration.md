# Everywhere Inference configuration

Terraform provider v2 covers only the supporting objects. No resource exists for the deployment itself; create it through the [API](https://docs.gcore.com/api-reference/cloud/everywhere-inference/create-inference-deployment.md) or portal.

| Resource | Use |
| --- | --- |
| [`gcore_cloud_inference_registry_credential`](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/cloud_inference_registry_credential.md) | Store credentials for a private container registry. The password is write-only (Terraform 1.11 or later). |
| [`gcore_cloud_inference_secret`](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/cloud_inference_secret.md) | Store AWS IAM credentials for SQS-based autoscaling triggers. |

Create a registry credential before the deployment that pulls from it.

Decide before deploying:

- Catalog model or custom image: [catalog](https://docs.gcore.com/edge-ai/everywhere-inference/ai-models/deploy-from-catalog.md) or [custom model](https://docs.gcore.com/edge-ai/everywhere-inference/ai-models/deploy-a-custom-model.md). A custom image must first be [prepared](https://docs.gcore.com/edge-ai/everywhere-inference/ai-models/prepare-a-custom-ai-model-for-deployment.md).
- Flavor and regions: [Overview](https://docs.gcore.com/edge-ai/everywhere-inference.md). Available hardware depends on account limits and region.
- Public or key-protected endpoint: [API key authentication](https://docs.gcore.com/edge-ai/everywhere-inference/api-keys/create-inference-deployment-with-auth.md).
- Quota headroom: [Request a quota increase](https://docs.gcore.com/edge-ai/everywhere-inference/quotas/request-quota-increase.md).
