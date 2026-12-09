<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg" />
  <img src="assets/header-light.svg" alt="Juan Naranjo: Cloud, full-stack and security developer in Toronto, open January 2027" width="100%" />
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/typing-dark.svg" />
  <img src="assets/typing-light.svg" alt="Cloud &amp; DevOps: Terraform on AWS, k3s, Docker, GitHub Actions / Full-stack: React, TypeScript, Node, MySQL, Python / Security: Security+, TryHackMe top 4%, ransomware recovery" width="100%" />
</picture>

**Cloud & DevOps · Full-Stack Developer · Security-minded**

I build web applications, then build and secure the infrastructure they run on, as code.

📍 Toronto, ON · 🎓 Mohawk College, Dec 2026 · ✅ **Open to full-time roles from January 2027**

Hybrid, on-site or remote · No sponsorship needed (Post-Graduation Work Permit)

[![Portfolio](https://img.shields.io/badge/Portfolio-juanpnaranjo.com-00F0FF?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgZmlsbD0ibm9uZSIgc3Ryb2tlPSJ3aGl0ZSIgc3Ryb2tlLXdpZHRoPSIyIj48Y2lyY2xlIGN4PSIxMiIgY3k9IjEyIiByPSIxMCIvPjxwYXRoIGQ9Ik0yIDEyaDIwTTEyIDJhMTUgMTUgMCAwIDEgMCAyME0xMiAyYTE1IDE1IDAgMCAwIDAgMjAiLz48L3N2Zz4%3D)](https://juanpnaranjo.com)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Juan_Naranjo-7A2EE8?style=for-the-badge)](https://www.linkedin.com/in/juan-naranjo-a7a72b276/)
[![Email](https://img.shields.io/badge/Email-juan%40juanpnaranjo.com-FF2E9C?style=for-the-badge&logo=protonmail&logoColor=white)](mailto:juan@juanpnaranjo.com)

[![AWS Certified Solutions Architect – Associate](https://img.shields.io/badge/AWS-Solutions_Architect_Associate-FF9900?style=flat-square)](https://www.credly.com/badges/06570130-286d-4e0d-994d-436bc341c647/public_url)
[![CompTIA Security+](https://img.shields.io/badge/CompTIA-Security%2B-C8202F?style=flat-square&logo=comptia&logoColor=white)](https://www.credly.com/badges/28bf80cd-31ca-46cc-ace3-8d305c52766f/public_url)
[![Microsoft Azure Fundamentals](https://img.shields.io/badge/Azure-AZ--900-0078D4?style=flat-square)](https://www.credly.com/badges/70016af8-3ecc-41fb-abbf-7f4b13a818e6/public_url)
[![TryHackMe top 4%](https://img.shields.io/badge/TryHackMe-Top_4%25_·_76_rooms_·_12_badges-FCEE0A?style=flat-square)](https://tryhackme.com/p/JuanNP)

</div>

## ✨ At a glance

- ☁️ **Cloud, DevOps & full-stack:** Terraform on AWS, k3s, Docker, React, TypeScript, Node. Shipped **3 production sites for paying clients** as a freelancer (Apr 2025 – Oct 2026) and ran the Linux servers they live on (NGINX, PM2, TLS)
- 🛡️ **Security:** CompTIA Security+, TryHackMe top 4%, PortSwigger Web Security Academy · 🥇 1st place, Terraform challenge, AWS Student Community Day (Sheridan College)
- 🧯 **Incident response:** during my IT internship at Sertecpet (Quito), the company was hit by the BlackSuit ransomware group; I spent the rest of the summer restoring virtual machines, rebuilding backups and getting data back to the people who needed it
- 🧭 **How I work:** secrets never live in code, and every project below says plainly what is built and what is still in progress

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/divider-dark.svg" />
  <img src="assets/divider-light.svg" alt="" width="100%" />
</picture>
</p>

## 🔋 Featured: BEE, Battery Estimated Expectation

**[Build map](https://map.lowbee.app)** · ![In progress](https://img.shields.io/badge/In_progress-D29922?style=flat-square) 6 of 9 phases done · ![Private](https://img.shields.io/badge/Private_code-6E7681?style=flat-square) · hosted on a **Hostinger VPS**

A free iPhone web app that predicts what time your battery will run low and alerts the people who would worry at 10%. I run it on single-node k3s on a Hostinger VPS, built since November 2026 with one contributor and planned in Linear. In simulation it was off by **48 minutes** on average over eight hours, against **179** for a straight-line estimate.

```mermaid
flowchart LR
    phone["iPhone<br/>iOS Shortcut"] -- "battery level only" --> gw
    weather["Environment Canada<br/>GeoMet API"] -. "weather" .-> worker
    subgraph vps["Hostinger VPS · single-node k3s"]
        gw["Gateway<br/>only way in (network policies)"] --> api["Node API"]
        api --> db[("MySQL<br/>raw readings kept 30 days")]
        worker["Forecast worker<br/>learns each phone's day, hour by hour"] --> db
        worker --> alert["10% alert<br/>to family"]
    end
    tf["Terraform<br/>DNS + cluster add-ons"] -. "manages" .-> vps
    ci["CI<br/>scan + pin every image by digest"] -. "deploys" .-> api
    wg["WireGuard"] -. "private access" .- vps

    classDef ext fill:#E7ECF3,stroke:#6E7681,color:#1F2328
    classDef app fill:#673DE6,stroke:#3D1F9E,color:#ffffff
    classDef sec fill:#DD344C,stroke:#A1162B,color:#ffffff
    classDef db fill:#2E73B8,stroke:#1B4F80,color:#ffffff
    class phone,weather,tf ext
    class gw,api,worker,alert app
    class ci,wg sec
    class db db
    style vps fill:#F1ECFF,stroke:#673DE6,stroke-width:2px,color:#1F2328
```

**Security by design:** no passwords and no location data, tokens stored only as hashes, and the app stays private behind WireGuard while the public build map tracks progress. The CI pipeline scans every image and pins it by digest; its first scan caught a critical CVE in the base image.

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/divider-dark.svg" />
  <img src="assets/divider-light.svg" alt="" width="100%" />
</picture>
</p>

## 🚀 Projects

![Live](https://img.shields.io/badge/Live-2EA043?style=flat-square) ![In progress](https://img.shields.io/badge/In_progress-D29922?style=flat-square) ![Code](https://img.shields.io/badge/Code-1F6FEB?style=flat-square) ![Private](https://img.shields.io/badge/Private-6E7681?style=flat-square)

| | Project | Status | What it shows |
|---|---|---|---|
| ☁️ | [client-hosting-iac](https://github.com/Pedriux0/client-hosting-iac) | ![In progress](https://img.shields.io/badge/In_progress-D29922?style=flat-square) | Terraform on AWS: two-AZ VPC, ALB + ACM, WAFv2, EC2 Auto Scaling web tier with ECR, private RDS, KMS, Secrets Manager; checked in CI |
| ☁️ | [BEE build map](https://map.lowbee.app) | ![In progress](https://img.shields.io/badge/In_progress-D29922?style=flat-square) | Battery forecast service on single-node k3s on a Hostinger VPS, provisioned with Terraform, built with a collaborator |
| 🛡️ | [cloudguard](https://github.com/Pedriux0/cloudguard) | ![Live](https://img.shields.io/badge/Live-2EA043?style=flat-square) | Read-only AWS audit CLI: 12 checks (11 mapped to CIS, 1 to AWS FSBP), MFA-session support, 64 tests · [demo](https://github.com/Pedriux0/cloudguard/blob/main/docs/demo.gif) |
| 🛡️ | [aiops-agent](https://github.com/Pedriux0/aiops-agent) | ![Live](https://img.shields.io/badge/Live-2EA043?style=flat-square) | Z-score + Isolation Forest anomaly detection; a policy engine routes each incident to AUTO, CONFIRM or ESCALATE, with phone push alerts · [video](https://youtu.be/aRi1Jj5Dbv0) |
| 💻 | [inventory-ordering-portal](https://github.com/Pedriux0/inventory-ordering-portal) | ![Live](https://img.shields.io/badge/Live-2EA043?style=flat-square) | Capstone: 3 user roles, 221 tests in a 6-job GitHub Actions pipeline on pull requests · [live site](https://inventoryorderingportal.cloud) |
| 💻 | [daily-bugle-newsroom](https://github.com/Pedriux0/daily-bugle-newsroom) | ![Live](https://img.shields.io/badge/Live-2EA043?style=flat-square) | Personal newsroom from publisher RSS (GNews and Google News as fallbacks), YouTube Data API and NYC Open Data, $0 per visit; caches serve the last good copy when a source fails |
| 💻 | [juanpnaranjo.com](https://juanpnaranjo.com) | ![Live](https://img.shields.io/badge/Live-2EA043?style=flat-square) | My portfolio, built and run on my own VPS: React, Vite, a hand-written WebGL background, enforced CSP, self-hosted fonts, a hardened contact form and verified client reviews; no trackers |
| 💻 | [rolling-die-inventory](https://github.com/Pedriux0/rolling-die-inventory) | ![Code](https://img.shields.io/badge/Code-1F6FEB?style=flat-square) | Board game store inventory: Express + SQLite web app, a manager area behind bcrypt login, Discord slash commands on the same database and a live socket.io dashboard |
| 🎮 | [flappy-kiro](https://github.com/Pedriux0/flappy-kiro) | ![Live](https://img.shields.io/badge/Live-2EA043?style=flat-square) | A browser game built in an afternoon to find out what an agentic IDE is actually good at · [play](https://pedriux0.github.io/flappy-kiro/) |
| ☁️ | [Beer-Demand-Planning-Mini-Stack](https://github.com/Pedriux0/Beer-Demand-Planning-Mini-Stack) | ![In progress](https://img.shields.io/badge/In_progress-D29922?style=flat-square) | Demand forecasting pipeline (pandas, scikit-learn) and a React dashboard, with its own CI pipeline; dashboard not published yet |
| 🤖 | My Own Local LLM AGENT; Delman | ![Private](https://img.shields.io/badge/Private-6E7681?style=flat-square) | My private AI assistant, running a local model on my own hardware (~59 tokens/s). The agent is capped at 6 steps and 60 seconds, refuses any tool not on its allowlist, and passed 12 of 12 prompt-injection tests |

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/divider-dark.svg" />
  <img src="assets/divider-light.svg" alt="" width="100%" />
</picture>
</p>

## 🤝 Client work (freelance, Apr 2025 – Oct 2026)

| Client | What I delivered |
|---|---|
| **Spotless Clean Ing** | Booking website for a commercial cleaner in Hamilton and the GTA; the first version raised online bookings by **30%**. Rebuilt in Astro with one shared layout, eight city pages for local search and images cut from 48 MB to under 10 MB |
| **Hamilton Burger Fest** | Event website whose traffic passed 3× its free hosting quota (17.3 GB against 5.5 GB) |
| **MAIT** | Membership platform: multi-tenant auth with admin, editor and user roles, Stripe Checkout and billing webhooks, deployed with Docker behind NGINX |

Recommendations from these clients are on my [LinkedIn](https://www.linkedin.com/in/juan-naranjo-a7a72b276/).

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/divider-dark.svg" />
  <img src="assets/divider-light.svg" alt="" width="100%" />
</picture>
</p>

## 🧰 Tech

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/tech-dark.svg?v=2" />
  <img src="assets/tech-light.svg?v=2" alt="Cloud and infrastructure: AWS, Terraform, Docker, Kubernetes (k3s), Hostinger VPS, Linux, NGINX, GitHub Actions. Languages and frameworks: TypeScript, JavaScript, Python, React, Node, Express, SQL (MySQL). Security: IAM least privilege, secrets management, CIS benchmarks, web security testing, TLS and hardening." width="100%" />
</picture>

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/divider-dark.svg" />
  <img src="assets/divider-light.svg" alt="" width="100%" />
</picture>
</p>

## 🐍 Contributions

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Pedriux0/Pedriux0/output/snake-dark.svg" />
  <img src="https://raw.githubusercontent.com/Pedriux0/Pedriux0/output/snake-light.svg" alt="A snake eating my GitHub contribution graph" width="100%" />
</picture>

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/divider-dark.svg" />
  <img src="assets/divider-light.svg" alt="" width="100%" />
</picture>
</p>

<div align="center">

I believe life, privacy and data deserve protecting, and I build that way.

**[juanpnaranjo.com](https://juanpnaranjo.com) · [LinkedIn](https://www.linkedin.com/in/juan-naranjo-a7a72b276/) · juan@juanpnaranjo.com**

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/footer-dark.svg" />
  <img src="assets/footer-light.svg" alt="" width="100%" />
</picture>

</div>
