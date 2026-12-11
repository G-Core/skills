# Container as a Service patterns

| Goal | Combine | Read |
| --- | --- | --- |
| Run a public image behind an HTTPS endpoint | Flavor, create, poll task, get container | [Create a container](https://docs.gcore.com/cloud/caas/create-a-container.md#rest-api) |
| Run a private image | Registry, registry user, push, pull secret, container | [Use a private registry](https://docs.gcore.com/cloud/caas/use-a-private-registry.md) |
| Scale to zero when idle | HTTP requests trigger with zero minimum replicas | [Autoscaling](https://docs.gcore.com/cloud/caas/create-a-container.md#step-4-configure-autoscaling) |
| Deploy on every push | GitHub Actions workflow with an API token secret | [GitHub Actions](https://docs.gcore.com/cloud/caas/build-and-deploy-containers-to-caas-via-github-actions.md) |
| Pause without deleting | Stop and start through the update call | [Manage containers](https://docs.gcore.com/cloud/caas/manage-containers.md#rest-api) |
