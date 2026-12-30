<picture>
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/delunsss2345/Delunsss2345/43f1dd252ae7711946dbafdaf7ef370772adcace/assets/light.svg">
  <img width="100%" src="https://raw.githubusercontent.com/delunsss2345/Delunsss2345/43f1dd252ae7711946dbafdaf7ef370772adcace/assets/dark.svg" alt="Phạm Thanh Huy — Full-stack developer in Ho Chi Minh City with a backend focus">
</picture>

<p align="center">
  <a href="#about">About</a>　·　<a href="#open-source">Open source</a>　·　<a href="#architecture">Architecture</a>　·　<a href="#stack">Stack</a>　·　<a href="#contact">Contact</a>
</p>

<a id="about"></a>

I'm Huy, an IT student in Ho Chi Minh City. I build web apps with TypeScript and Go, and I like tracking down the small bugs that make two runtimes behave differently.

## Open source

<img width="100%" src="assets/contributions.svg" alt="Public pull requests merged outside my own repositories, with a 14-day skyline of daily merges in UTC.">

<sub>[View all merged PRs ↗](https://github.com/pulls?q=is%3Apr+is%3Amerged+is%3Apublic+author%3Adelunsss2345+-user%3Adelunsss2345) · Public repositories outside my account · Language based on each repository’s primary language</sub>

### Latest merges

<!-- merges -->

| Pull request | Change | Merged (UTC) |
| --- | --- | --- |
| [lucid-softworks/lumen#1533](https://github.com/lucid-softworks/lumen/pull/1533) | fix&#40;node&#41;&#58; preserve interleaved HTTP raw headers | 2026-12-29 |
| [lucid-softworks/lumen#1530](https://github.com/lucid-softworks/lumen/pull/1530) | perf&#40;strings&#41;&#58; stop collecting split results at the requested limit | 2026-12-29 |
| [lucid-softworks/lumen#1529](https://github.com/lucid-softworks/lumen/pull/1529) | perf&#40;regexp&#41;&#58; collect numbered capture spans for replacement callbacks | 2026-12-29 |
| [lucid-softworks/lumen#1527](https://github.com/lucid-softworks/lumen/pull/1527) | perf&#40;json&#41;&#58; copy ASCII spans between quotes and backslashes | 2026-12-29 |
| [lucid-softworks/lumen#1526](https://github.com/lucid-softworks/lumen/pull/1526) | perf&#40;engine&#41;&#58; parse short decimal strings without a float parser | 2026-12-29 |

<!-- /merges -->

### Selected proposals · [fursonek/smooth](https://github.com/fursonek/smooth)

| PR | Proposed change |
| --- | --- |
| [#2036](https://github.com/fursonek/smooth/pull/2036) | Release the Windows clipboard before decoding text and images so other apps can access it sooner. |
| [#2042](https://github.com/fursonek/smooth/pull/2042) | Distinguish 24 hours from one calendar day when a daylight saving change shifts the clock. |
| [#2018](https://github.com/fursonek/smooth/pull/2018) | Let users adjust the gap between app icons without resizing the icons or the bar. |

[All my Smooth pull requests ↗](https://github.com/fursonek/smooth/pulls?q=is%3Apr+author%3Adelunsss2345)

### Merged fixes · [dtolnay/thiserror](https://github.com/dtolnay/thiserror)

| PR | What I fixed |
| --- | --- |
| [#476](https://github.com/dtolnay/thiserror/pull/476) | Inferred formatting bounds for generic types inside arrays, tuples and references. |
| [#474](https://github.com/dtolnay/thiserror/pull/474) | Made format strings recognize Unicode field names. |
| [#473](https://github.com/dtolnay/thiserror/pull/473) | Fixed how the parser reads field shorthand after the `..` range operator. |

## Architecture

**What happens if a push notification runs twice?**

In this example, the gateway calls Auth and Message over gRPC. RabbitMQ routes the event to three consumers. Only Notify puts a delivery job on BullMQ.

<img width="100%" src="https://raw.githubusercontent.com/delunsss2345/Delunsss2345/38a088b623017d46acb856054bb514ac2e30ca3c/assets/message-flow.svg" alt="Message delivery with a Redis authentication cache, PostgreSQL storage, RabbitMQ routing and a BullMQ worker retrying a push request. Timings are simulated.">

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

<img width="100%" src="https://raw.githubusercontent.com/delunsss2345/Delunsss2345/38a088b623017d46acb856054bb514ac2e30ca3c/assets/night.svg" alt="Claude and Codex on a rooftop above a pixel-art skyline at night.">

