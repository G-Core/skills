# Managed Logging gotchas

Read the linked page before applying a fix.

| Symptom or decision | What to do, and where it is documented |
| --- | --- |
| Wanting a human-readable namespace name | Possible only for a new project without a default namespace, and it cannot be renamed. [Create a namespace](https://docs.gcore.com/cloud/logging-as-a-service/configure-logging-and-view-your-logs.md) |
| Generating new credentials | Credentials are shown once; generating new ones deactivates the old pair, so update every shipper. [Generate credentials](https://docs.gcore.com/cloud/logging-as-a-service/configure-logging-and-view-your-logs.md) |
| Using logging in more than one region | Each region has separate storage and credentials. [Generate credentials](https://docs.gcore.com/cloud/logging-as-a-service/configure-logging-and-view-your-logs.md) |
| Choosing the topic name in a shipper | Use the namespace, a dot, then the topic. [Configure a shipper](https://docs.gcore.com/cloud/logging-as-a-service/configure-logging-and-view-your-logs.md) |
| Sending large messages | Messages have a size limit and a field-count limit; check the page. [Restrictions](https://docs.gcore.com/cloud/logging-as-a-service/about-logging-as-a-service.md#restrictions) |
| Logs use a timestamp field other than the default | Create a custom index pattern. [View logs](https://docs.gcore.com/cloud/logging-as-a-service/configure-logging-and-view-your-logs.md) |
| Fluent Bit shows logs without time | Non-standard timestamps (for example nginx) cause this; the page gives the fix. [Fluent Bit](https://docs.gcore.com/cloud/logging-as-a-service/install-a-log-shipper/install-and-configure-fluent-bit.md#no-timestamps) |
