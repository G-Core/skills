# IAM patterns

| Goal | Combine | Read |
| --- | --- | --- |
| Authenticate a script or CI job | API token with the narrowest role per product | [API tokens](https://docs.gcore.com/account-settings/api-tokens.md) |
| Call the API once from a terminal | `GCORE_API_KEY` environment variable, token check | [Authenticate to the Gcore API](https://docs.gcore.com/developer-tools/rest-api/authentication.md) |
| Add a teammate | Invite a user with a role | [Manage users](https://docs.gcore.com/account-settings/users/manage-users.md) |
| Offboard a teammate | Find which scripts or CI jobs use their tokens, move them to other tokens, delete the tokens, then remove the user | [Manage users](https://docs.gcore.com/account-settings/users/manage-users.md) |
| Use one login for several accounts | Additional account and account switching | [Additional accounts](https://docs.gcore.com/account-settings/account/additional-accounts.md) |
