# IAM configuration

No Terraform resource exists for tokens or users. Use the [IAM API](https://docs.gcore.com/api-reference/iam.md) or the portal.

Decide before you create a token, from [API tokens](https://docs.gcore.com/account-settings/api-tokens.md):

- Whether it expires or never expires.
- Which role it gets for each product. A token cannot have a higher role than the account holder's own.
- Whether the product you call accepts API tokens at all; check that product's API documentation.

Decide before you invite a user, from [About users](https://docs.gcore.com/account-settings/users/about-users.md) and [Manage users](https://docs.gcore.com/account-settings/users/manage-users.md):

- Which role to assign. Edge Cloud uses a separate role system; see [User roles and rights](https://docs.gcore.com/cloud/getting-started/projects/users/user-roles-and-rights.md).

Account-level choices, such as additional accounts, are in [Account overview](https://docs.gcore.com/account-settings/account/overview.md).
