<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/header-dark.svg">
  <img src="./assets/header-light.svg" width="100%" alt="KeelBismarck — full-stack and systems engineer, Moscow, UTC+3">
</picture>

I build products end to end: Telegram bots with payments and admin panels, Android and Windows clients, network tools that keep working on restricted connections, and tooling for AI coding agents. Several of these projects serve real users every day, so I care about tests, clear failure modes and boring deploys.

Open to full-time and contract work. [Telegram](https://t.me/bismark_dev) · [contact@keelbismark.space](mailto:contact@keelbismark.space) · Discord `justkeel.6707`

## Open source

| Project | What it does | Built with | Usage |
| :--- | :--- | :--- | :--- |
| [**Q.E.D.**](https://github.com/keelbismark/qed) | Engineering rules for AI coding agents and a zero-dependency CLI (`npx qed-standard check`) that mechanically checks 12 of them: empty catches, requests without timeouts, hardcoded secrets | JavaScript, Node.js | <!--m:qed_npm-->1,490<!--/m--> npm downloads last month |
| [**OpenAntigravity**](https://github.com/keelbismark/OpenAntigravity) | Portable utility that routes only Google Antigravity's model traffic through a proxy and picks the fastest node by latency; the rest of the system stays direct | Rust | <!--m:oag_downloads-->462<!--/m--> downloads across <!--m:oag_releases-->42<!--/m--> releases |
| [**tg-ws-proxy-android**](https://github.com/keelbismark/tg-ws-proxy-android) | Android app that bypasses Telegram throttling through WebSocket and Fake TLS without a VPN; the network core is written in Go and shipped as a shared library | Go, Kotlin | <!--m:tgws_downloads-->190<!--/m--> APK downloads, <!--m:tgws_stars-->4<!--/m--> stars |
| [**FTB Skies 2: Aero RU**](https://github.com/keelbismark/ftb-skies-2-aero-ru) | Complete Russian translation of the modpack: 3,328 quest strings, 943 UI strings and 331 guide pages, with installers for Windows and Linux | Shell, PowerShell | <!--m:ftb_downloads-->397<!--/m--> downloads |
| [**vldtech-mcp**](https://github.com/keelbismark/vldtech-mcp) | MCP server that lets AI assistants search a catalog of free tiers, trials and promo codes with filters and a TTL cache | TypeScript | |
| [**AuthNotMeTG**](https://github.com/keelbismark/AuthNotMeTG) | Two-factor login for Paper/Spigot servers through a Telegram bot, with trusted devices, recovery codes and a plugin API | Java | |

## Products in private repositories

The source code is closed. I can walk through it on a call.

- **Bismark VPN** — a VPN subscription service: an aiogram bot, a FastAPI backend, a Vue 3 admin panel and Telegram WebApp, PostgreSQL, Redis and encrypted backups to S3, covered by 971 pytest tests.
- **BismarkVPN Client** — a Windows client for the same service on .NET 8 and WPF. It imports subscriptions, generates the proxy core config and keeps per-node statistics in SQLite.
- **LidFlow** — lead qualification SaaS for small businesses in Russia, built on Next.js 16, Prisma and PostgreSQL with YooKassa recurring payments.
- **keel/shop** — a digital goods storefront with a Next.js front end, a plain Node.js API and a Telegram checkout bot that delivers orders automatically.
- **locksim-tui** — a pin tumbler lock simulator in Rust with a 0.5 ms physics step. The picking state machine sees only sensor readings through a hardware abstraction layer.

## Stack

| Area | Tools |
| :--- | :--- |
| Languages | Python, TypeScript, Kotlin, Go, Rust, C#, Java |
| Backend | FastAPI, aiogram, Telethon, Node.js, PostgreSQL, Redis |
| Clients | Next.js, React, Vue 3, Jetpack Compose, WPF, ratatui |
| Operations | Docker Compose, Caddy, Traefik and Dokploy, GitHub Actions, Arch Linux |

<sub>Usage numbers refresh weekly from the GitHub and npm APIs via <a href="update.py">update.py</a>. Last change: <!--m:updated-->2026-12-07<!--/m-->.</sub>
