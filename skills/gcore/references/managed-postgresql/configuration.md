# Managed PostgreSQL configuration

No Terraform resource in provider v2. Create clusters through the [API](./api.md); the [REST API section of the guide](https://docs.gcore.com/cloud/managed-database-postgresql/manage-postgresql-servers.md) shows the calls.

Decide these before creating a cluster:

| Decision | Documentation |
| --- | --- |
| Region, and whether it has quota for a PostgreSQL cluster | [Create a server](https://docs.gcore.com/cloud/managed-database-postgresql/manage-postgresql-servers.md#create-a-server) |
| PostgreSQL version | [Supported versions](https://docs.gcore.com/cloud/managed-database-postgresql.md#supported-versions) |
| Flavor (vCPU and RAM), volume type and size, custom server settings | [Configure the server](https://docs.gcore.com/cloud/managed-database-postgresql/manage-postgresql-servers.md#configure-the-server) |
| Single node or high availability, and asynchronous or synchronous replication | [Configure the server](https://docs.gcore.com/cloud/managed-database-postgresql/manage-postgresql-servers.md#configure-the-server) |
| Which source IP addresses go in the access control list | [Configure the server](https://docs.gcore.com/cloud/managed-database-postgresql/manage-postgresql-servers.md#configure-the-server) |
| Initial user and database, and the database owner | [Configure the server](https://docs.gcore.com/cloud/managed-database-postgresql/manage-postgresql-servers.md#configure-the-server) |
