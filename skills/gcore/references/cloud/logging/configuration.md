# Managed Logging configuration

No standalone Terraform resource in provider v2. Create the namespace and credentials in the portal; topics also through the [API](api.md). [`gcore_cloud_load_balancer`](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/cloud_load_balancer.md) and [`gcore_cloud_k8s_cluster`](https://raw.githubusercontent.com/G-Core/terraform-provider-gcore/v2/docs/resources/cloud_k8s_cluster.md) have a `logging` block that sends their logs to a topic.

Order: region, namespace, topic, credentials, shipper, then OpenSearch Dashboards ([Configure logging and view logs](https://docs.gcore.com/cloud/logging-as-a-service/configure-logging-and-view-your-logs.md)).

| Decision | Documentation |
| --- | --- |
| Region (logging may be unavailable in some) | [Configure logging](https://docs.gcore.com/cloud/logging-as-a-service/configure-logging-and-view-your-logs.md) |
| Namespace name | [Create a namespace](https://docs.gcore.com/cloud/logging-as-a-service/configure-logging-and-view-your-logs.md) |
| Topic name and retention period | [Create a topic](https://docs.gcore.com/cloud/logging-as-a-service/configure-logging-and-view-your-logs.md) |
| Which shipper to use | [About managed logging](https://docs.gcore.com/cloud/logging-as-a-service/about-logging-as-a-service.md#setup-overview) |
| Timestamp field name in your logs | [Configure logging](https://docs.gcore.com/cloud/logging-as-a-service/configure-logging-and-view-your-logs.md) |
