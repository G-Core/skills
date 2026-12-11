# Images API

The cloud API reference is at [docs.gcore.com/api-reference/cloud](https://docs.gcore.com/api-reference/cloud.md). Calls need a project ID and a region ID: [cloud/projects](https://docs.gcore.com/api-reference/cloud/projects/list-projects.md), [regions](https://docs.gcore.com/api-reference/cloud/regions/list-regions.md).

| Task | Documentation |
| --- | --- |
| List, upload from a URL, rename, tag, delete | [Images](https://docs.gcore.com/api-reference/cloud/images/list-images.md) |
| Follow the upload | [Tasks](https://docs.gcore.com/api-reference/cloud/tasks/list-tasks.md) |

The upload endpoint fetches the file from a public URL and stores it in the region; the image is usable once the task finishes. Request fields (including the quick-start and firmware options) are in [Upload a custom image](https://docs.gcore.com/cloud/images/upload-an-image-to-the-storage.md). Listing, filtering to custom images, renaming and deleting are in [Manage custom images](https://docs.gcore.com/cloud/images/manage-custom-images.md).

Write operations return a task ID to poll: [Asynchronous operations](https://docs.gcore.com/developer-tools/rest-api/async-operations.md). Lists are paginated: [Pagination](https://docs.gcore.com/developer-tools/rest-api/pagination.md).
