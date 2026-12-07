# CDN

Use CDN to deliver a website, files or video from an origin through edge servers; settings are kept per CDN resource. Read [how CDN works](https://docs.gcore.com/cdn/how-cdn-works.md) and the [resource overview](https://docs.gcore.com/cdn/getting-started/create-a-cdn-resource/overview.md) first: a standard resource and a video delivery resource have different prerequisites.

For transcoding raw video input use [Video Streaming](../streaming/README.md). For storing the files a CDN serves use [Object Storage](../object-storage/README.md). For code that runs inside the CDN request path use [FastEdge](../fastedge/README.md). For request filtering and attack protection use [WAAP](../waap/README.md).

Read the current page for the task before implementing. Use the [CDN docs index](https://docs.gcore.com/cdn/llms.txt) to find other guides.

## Start here

- [Create a CDN resource](https://docs.gcore.com/cdn/getting-started/create-a-cdn-resource/create-a-cdn-resource.md): origin group, domain, and the DNS record.
- [configuration.md](./configuration.md): Terraform resources, their order, and decisions to make first.
- [api.md](./api.md): API groups by task.
- [patterns.md](./patterns.md): common setups.
- [gotchas.md](./gotchas.md): setup, certificate and purge pitfalls.
