# Managed PostgreSQL patterns

| Goal | Combine | Read |
| --- | --- | --- |
| A development database reachable from one machine | Single node, public network, access list limited to your IP | [Manage a PostgreSQL server](https://docs.gcore.com/cloud/managed-database-postgresql/manage-postgresql-servers.md) |
| Failover if the primary is lost | High availability with replicas; pick the replication mode | [Configure the server](https://docs.gcore.com/cloud/managed-database-postgresql/manage-postgresql-servers.md#configure-the-server) |
| Create a cluster from a script | Activate service, create, poll task, read connection string, fetch credentials | [REST API steps](https://docs.gcore.com/cloud/managed-database-postgresql/manage-postgresql-servers.md#rest-api) |
| Move data in or out | pg_dump and pg_restore against the endpoint | [Backup and restore](https://docs.gcore.com/cloud/managed-database-postgresql/backup-and-restore-postgresql-database-for-gcore-managed-database-for-postgresql-using-external-utilities.md) |
| Move to a newer major version | Upgrade the existing server | [Upgrade the PostgreSQL version](https://docs.gcore.com/cloud/managed-database-postgresql/manage-postgresql-servers.md#upgrade-the-postgresql-version) |
