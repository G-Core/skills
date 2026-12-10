# Managed PostgreSQL gotchas

Read the linked page before applying a fix.

| Symptom or decision | What to do, and where it is documented |
| --- | --- |
| Reading the user password a second time fails | The password can be revealed once; regenerate it. [Retrieve credentials](https://docs.gcore.com/cloud/managed-database-postgresql/manage-postgresql-servers.md#rest-api) |
| Creating the first cluster in a project and region | A one-time activation per project and region must happen first. [REST API](https://docs.gcore.com/cloud/managed-database-postgresql/manage-postgresql-servers.md#rest-api) |
| Choosing an access list entry that allows all addresses | It exposes the server to the internet; use it only on test servers. [Configure the server](https://docs.gcore.com/cloud/managed-database-postgresql/manage-postgresql-servers.md#configure-the-server) |
| Database size limit during beta | During beta there is a database size limit; ask support to raise it. [Billing and limitations](https://docs.gcore.com/cloud/managed-database-postgresql.md#billing-and-limitations) |
| Planning a new cluster in a region | Clusters need quota in the region; request it first. [Create a server](https://docs.gcore.com/cloud/managed-database-postgresql/manage-postgresql-servers.md#create-a-server) |
| Deleting a server | Deleting removes all its data permanently. [Delete a server](https://docs.gcore.com/cloud/managed-database-postgresql/manage-postgresql-servers.md#delete-a-server) |
| pg_dumpall does not work, or pg_restore hits permission errors | There is no superuser; dump each database separately, and limit pg_restore to the public schema if it hits permission errors. [Backup and restore](https://docs.gcore.com/cloud/managed-database-postgresql/backup-and-restore-postgresql-database-for-gcore-managed-database-for-postgresql-using-external-utilities.md) |
