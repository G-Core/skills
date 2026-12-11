# Managed Logging patterns

| Goal | Combine | Read |
| --- | --- | --- |
| Ship files from a server | Filebeat or Fluent Bit with the Kafka endpoint and topic | [Filebeat](https://docs.gcore.com/cloud/logging-as-a-service/install-a-log-shipper/install-and-configure-filebeat.md) |
| Ship from an existing Fluentd or Logstash pipeline | Kafka output plugin | [Fluentd](https://docs.gcore.com/cloud/logging-as-a-service/install-a-log-shipper/install-and-configure-fluentd.md), [Logstash](https://docs.gcore.com/cloud/logging-as-a-service/install-a-log-shipper/install-and-configure-logstash.md) |
| View logs next to other dashboards | Grafana OpenSearch plugin | [Grafana](https://docs.gcore.com/cloud/logging-as-a-service/view-opensearch-logs-in-Grafana.md) |
| Monitor the log indices | Prometheus exporter | [Prometheus exporter](https://docs.gcore.com/cloud/logging-as-a-service/prometheus-exporter.md) |
| Container or load balancer logs | Enable logging on the resource | [Create a container](https://docs.gcore.com/cloud/caas/create-a-container.md#step-7-optional-enable-logging), [Logging for load balancers](https://docs.gcore.com/cloud/networking/load-balancers/logging-for-load-balancers.md) |
