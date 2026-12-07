# Managed Logging configuration

No Terraform resource in provider v2. Use the [API](./api.md) or the portal.

Order: region, namespace, topic, credentials, shipper, then OpenSearch Dashboards ([Configure logging and view logs](https://docs.gcore.com/cloud/logging-as-a-service/configure-logging-and-view-your-logs.md)).

| Decision | Documentation |
| --- | --- |
| Region (logging may be unavailable in some) | [Configure logging](https://docs.gcore.com/cloud/logging-as-a-service/configure-logging-and-view-your-logs.md) |
| Namespace name | [Create a namespace](https://docs.gcore.com/cloud/logging-as-a-service/configure-logging-and-view-your-logs.md) |
| Topic name and retention period | [Create a topic](https://docs.gcore.com/cloud/logging-as-a-service/configure-logging-and-view-your-logs.md) |
| Which shipper to use | [About managed logging](https://docs.gcore.com/cloud/logging-as-a-service/about-logging-as-a-service.md#setup-overview) |
| Timestamp field name in your logs | [Configure logging](https://docs.gcore.com/cloud/logging-as-a-service/configure-logging-and-view-your-logs.md) |
