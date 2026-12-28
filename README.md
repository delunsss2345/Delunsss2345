<picture>
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/delunsss2345/Delunsss2345/a4c68be5907898447c2d24b4c094e4fe0ce16c64/assets/light.svg">
  <img width="100%" src="https://raw.githubusercontent.com/delunsss2345/Delunsss2345/a4c68be5907898447c2d24b4c094e4fe0ce16c64/assets/dark.svg" alt="Phạm Thanh Huy — Full-stack developer focused on backend and real-time systems in Ho Chi Minh City">
</picture>

<p align="center">
  <a href="https://github.com/pulls?q=is%3Apr+is%3Amerged+author%3Adelunsss2345">Merged PRs ↗</a> · <a href="mailto:okhuy495@gmail.com">Email ↗</a>
</p>

## What happens if this runs twice?

A worker sends a notification, crashes before it commits its Kafka offset, then reads the same event again. How do you keep one message from turning into two alerts?

<img width="100%" src="https://raw.githubusercontent.com/delunsss2345/Delunsss2345/a4c68be5907898447c2d24b4c094e4fe0ce16c64/assets/message-flow.svg" alt="Example microservices flow. The gateway checks authentication. The message service writes to PostgreSQL and publishes to Kafka for realtime delivery, search indexing and notifications.">

I’d give each event a stable ID and use it as an idempotency key when the notification provider supports it.

## Merged patches

| Merged PR | What I changed |
| --- | --- |
| [thiserror #474](https://github.com/dtolnay/thiserror/pull/474) | Added support for Unicode field names in Rust error format strings. |
| [thiserror #473](https://github.com/dtolnay/thiserror/pull/473) | Fixed how the parser reads field shorthand after the `..` range operator. |
| [Lumen #1419](https://github.com/lucid-softworks/lumen/pull/1419) | Made an async test wait for destroy hooks instead of guessing that 5 ms was enough. |
| [Lumen #1428](https://github.com/lucid-softworks/lumen/pull/1428) | Preserved the cancellation reason in `AbortError.cause`, even when it was `0`. |

<details>
<summary>Full stack, from the browser to production</summary>

| Layer | Tools |
| --- | --- |
| Languages | TypeScript, JavaScript, Go, Rust, Java |
| Web | React, Next.js, Tailwind CSS, shadcn/ui, TanStack Query, Zustand |
| APIs | Express, NestJS, Socket.IO, Zod, Swagger, Passport |
| Storage | PostgreSQL, MySQL, MongoDB, Prisma, TypeORM |
| Messaging | Redis Pub/Sub, BullMQ, Kafka, RabbitMQ |
| Testing | Jest, Playwright |
| Infrastructure | AWS, Terraform, Docker, Kubernetes, Nginx, GitHub Actions |
| Observability | OpenTelemetry, Grafana, Prometheus, Loki, Tempo |

</details>

**Open to backend and full-stack internships in Ho Chi Minh City.**  
[okhuy495@gmail.com](mailto:okhuy495@gmail.com)
