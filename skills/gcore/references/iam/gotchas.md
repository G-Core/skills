# IAM gotchas

Read the linked page before applying a fix.

| Symptom or decision | What to do, and where it is documented |
| --- | --- |
| Needing the token value after creation | It is shown only once and Gcore does not store it. [API tokens](https://docs.gcore.com/account-settings/api-tokens.md) |
| Choosing the Authorization header scheme | API tokens use the `APIKey` scheme; login tokens use `Bearer`. [API tokens](https://docs.gcore.com/account-settings/api-tokens.md) |
| Using an API token with a product | Not every product supports API token authorization; check the product's API docs. [API tokens](https://docs.gcore.com/account-settings/api-tokens.md) |
| Creating many tokens | Each account has a maximum number of tokens. [API tokens](https://docs.gcore.com/account-settings/api-tokens.md) |
| Creating a token with a chosen role | A token cannot be created with a role higher than the creator's own. [API tokens](https://docs.gcore.com/account-settings/api-tokens.md) |
| Removing a user fails | It fails while the user has active tokens; delete the tokens first. [Manage users](https://docs.gcore.com/account-settings/users/manage-users.md) |
| Choosing login or refresh tokens for automation | They expire quickly, so they suit one-off requests only. [API tokens](https://docs.gcore.com/account-settings/api-tokens.md) |
| Disabling or resuming services | This is done only through support, and data is deleted after the suspension period. [Disable or resume services](https://docs.gcore.com/account-settings/account/services.md) |
| Deleting the account | It stops services immediately and is cancelable only for a limited window; back up data first. [Account deletion](https://docs.gcore.com/account-settings/account/account-deletion.md) |
