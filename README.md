<picture>
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/delunsss2345/Delunsss2345/a4c68be5907898447c2d24b4c094e4fe0ce16c64/assets/light.svg">
  <img width="100%" src="https://raw.githubusercontent.com/delunsss2345/Delunsss2345/a4c68be5907898447c2d24b4c094e4fe0ce16c64/assets/dark.svg" alt="Phạm Thanh Huy — Full-stack developer focused on backend and real-time systems in Ho Chi Minh City">
</picture>

<p align="center">
  <a href="https://github.com/pulls?q=is%3Apr+is%3Amerged+author%3Adelunsss2345">Merged PRs ↗</a> · <a href="mailto:okhuy495@gmail.com">Email ↗</a>
</p>

## What happens if this runs twice?

A BullMQ worker sends a push notification, then crashes before it marks the job complete. If another worker picks up the stalled job, how do you keep the user from getting two alerts?

<img width="100%" src="https://raw.githubusercontent.com/delunsss2345/Delunsss2345/1bd26bb13b0fecb54aa8723443593d0afba64411/assets/message-flow.svg" alt="The gateway calls Auth and Message over gRPC. Message saves to PostgreSQL and publishes to RabbitMQ. Realtime, Search and Notify consume the event. Notify queues a BullMQ job in Redis for a push worker.">

I’d use the same idempotency key for every attempt to send that notification, assuming the push provider supports it. The key identifies the notification and recipient, so a retry still counts as the same delivery.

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
| APIs | Express, NestJS, Socket.IO, gRPC, Zod, Swagger, Passport |
| Storage | PostgreSQL, MySQL, MongoDB, Prisma, TypeORM |
| Messaging | Redis Pub/Sub, BullMQ, RabbitMQ |
| Testing | Jest, Playwright |
| Infrastructure | AWS, Terraform, Docker, Kubernetes, Nginx, GitHub Actions |
| Observability | OpenTelemetry, Grafana, Prometheus, Loki, Tempo |

</details>

**Open to backend and full-stack internships in Ho Chi Minh City.**  
[okhuy495@gmail.com](mailto:okhuy495@gmail.com)
