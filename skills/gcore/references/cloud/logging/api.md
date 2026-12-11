# Managed Logging API

Setup and viewing are described for the portal in [Configure logging and view logs](https://docs.gcore.com/cloud/logging-as-a-service/configure-logging-and-view-your-logs.md). Log data itself is sent to Kafka by a log shipper and read in OpenSearch Dashboards; the REST API covers only topics. Create the namespace and credentials in the portal.

| Task | Documentation |
| --- | --- |
| Create, list or delete topics | Topics: [create](https://docs.gcore.com/api-reference/cloud/logging/create-logging-topic.md), [list](https://docs.gcore.com/api-reference/cloud/logging/list-logging-topics.md), [delete](https://docs.gcore.com/api-reference/cloud/logging/delete-logging-topic.md) |
| Send logs | A Kafka-capable shipper: [Filebeat](https://docs.gcore.com/cloud/logging-as-a-service/install-a-log-shipper/install-and-configure-filebeat.md), [Fluent Bit](https://docs.gcore.com/cloud/logging-as-a-service/install-a-log-shipper/install-and-configure-fluent-bit.md), [Fluentd](https://docs.gcore.com/cloud/logging-as-a-service/install-a-log-shipper/install-and-configure-fluentd.md), [Logstash](https://docs.gcore.com/cloud/logging-as-a-service/install-a-log-shipper/install-and-configure-logstash.md) |
| Index metrics for Prometheus | [Prometheus exporter](https://docs.gcore.com/cloud/logging-as-a-service/prometheus-exporter.md) |
