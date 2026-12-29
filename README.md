<picture>
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/delunsss2345/Delunsss2345/1a66f936609c446155cca93cb1a16de62b7190c1/assets/light.svg">
  <img width="100%" src="https://raw.githubusercontent.com/delunsss2345/Delunsss2345/1a66f936609c446155cca93cb1a16de62b7190c1/assets/dark.svg" alt="Phạm Thanh Huy — Full-stack developer in Ho Chi Minh City with a backend focus">
</picture>

<p align="center">
  <a href="#about">About</a>　·　<a href="#open-source">Open source</a>　·　<a href="#architecture">Architecture</a>　·　<a href="#stack">Stack</a>　·　<a href="#contact">Contact</a>　·　<a href="https://github.com/delunsss2345/Delunsss2345/blob/7af96f2a9cab4f6cc6537e1d42411cf2cb06006b/README.md">Full animation ↗</a>
</p>

<a id="about"></a>

I'm Huy, an IT student in Ho Chi Minh City. I build web apps with TypeScript and Go, and I like tracking down the small bugs that make two runtimes behave differently.

## Open source

<img width="100%" src="assets/contributions.svg" alt="Public pull requests merged outside my own repositories, with a 14-day skyline of daily merges in UTC.">

<sub>Public PRs merged outside my own repositories · Language by repository · [View all merges ↗](https://github.com/pulls?q=is%3Apr+is%3Amerged+is%3Apublic+author%3Adelunsss2345+-user%3Adelunsss2345)</sub>

### Latest merges

<!-- merges -->
<a href="https://github.com/psorixins10/smooth/pull/1"><img src="https://github.com/psorixins10.png?size=40" width="18" height="18" alt=""> <b>smooth #1</b></a> &nbsp;Fix Linux download watch cancellation and rename pairing<br>
<a href="https://github.com/lucid-softworks/lumen/pull/1533"><img src="https://github.com/lucid-softworks.png?size=40" width="18" height="18" alt=""> <b>lumen #1533</b></a> &nbsp;fix&#40;node&#41;&#58; preserve interleaved HTTP raw headers<br>
<a href="https://github.com/lucid-softworks/lumen/pull/1530"><img src="https://github.com/lucid-softworks.png?size=40" width="18" height="18" alt=""> <b>lumen #1530</b></a> &nbsp;perf&#40;strings&#41;&#58; stop collecting split results at the requested limit<br>
<a href="https://github.com/lucid-softworks/lumen/pull/1529"><img src="https://github.com/lucid-softworks.png?size=40" width="18" height="18" alt=""> <b>lumen #1529</b></a> &nbsp;perf&#40;regexp&#41;&#58; collect numbered capture spans for replacement callbacks<br>
<a href="https://github.com/lucid-softworks/lumen/pull/1527"><img src="https://github.com/lucid-softworks.png?size=40" width="18" height="18" alt=""> <b>lumen #1527</b></a> &nbsp;perf&#40;json&#41;&#58; copy ASCII spans between quotes and backslashes<br>
<!-- /merges -->

<details>
<summary>Two Rust parser fixes in thiserror</summary>

| Merged PR | What I changed |
| --- | --- |
| [thiserror #474](https://github.com/dtolnay/thiserror/pull/474) | Added support for Unicode field names in Rust error format strings. |
| [thiserror #473](https://github.com/dtolnay/thiserror/pull/473) | Fixed how the parser reads field shorthand after the `..` range operator. |

</details>

## Architecture

**What happens if a push notification runs twice?**

In this example, the gateway calls Auth and Message over gRPC. RabbitMQ routes the event to three consumers. Only Notify puts a delivery job on BullMQ.

<img width="100%" src="https://raw.githubusercontent.com/delunsss2345/Delunsss2345/1a66f936609c446155cca93cb1a16de62b7190c1/assets/message-flow.svg" alt="Message delivery with a Redis authentication cache, PostgreSQL storage, RabbitMQ routing and a BullMQ worker retrying a push request. Timings are simulated.">

If the worker crashes after the provider accepts the push, BullMQ can run the job again. I'd reuse the same idempotency key for that notification and recipient on every attempt, provided the push API supports it.

## Stack

<details>
<summary>Full stack, from the browser to production</summary>

| Layer | Tools |
| --- | --- |
| Languages | TypeScript, JavaScript, Go, Rust, Java |
| Web | React, Next.js, Tailwind CSS, shadcn/ui, TanStack Query, Zustand |
| APIs | Express, NestJS, Socket.IO, gRPC, Zod, Swagger, Passport |
| Storage | PostgreSQL, MySQL, MongoDB, Prisma, TypeORM |
| Messaging | Redis Pub/Sub, BullMQ, RabbitMQ |
| Testing | Jest, Playwright |
| Infrastructure | AWS, Terraform, Docker, Kubernetes, Nginx, GitHub Actions |
| Observability | OpenTelemetry, Grafana, Prometheus, Loki, Tempo |

</details>

## Contact

I'm looking for a **backend or full-stack internship in Ho Chi Minh City**. [Email me ↗](mailto:okhuy495@gmail.com)

<img width="100%" src="https://raw.githubusercontent.com/delunsss2345/Delunsss2345/1a66f936609c446155cca93cb1a16de62b7190c1/assets/night.svg" alt="Claude and Codex on a rooftop above a pixel-art skyline at night.">

