<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg" />
  <img src="assets/header-light.svg" alt="Juan Naranjo: Cloud, full-stack and security developer in Toronto, open January 2027" width="100%" />
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/typing-dark.svg" />
  <img src="assets/typing-light.svg" alt="Cloud &amp; DevOps: Terraform on AWS, k3s, Docker, GitHub Actions / Full-stack: React, TypeScript, Node, MySQL, Python / Security: Security+, TryHackMe top 4%, ransomware recovery" width="100%" />
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/intro/panel-dark.svg" />
  <img src="assets/intro/panel-light.svg" alt="Cloud and DevOps, full-stack developer, security-minded. I build web applications, then build and secure the infrastructure they run on, as code. Toronto, ON. Mohawk College, December 2026. Open to full-time roles from January 2027. Hybrid, on-site or remote. No sponsorship needed (Post-Graduation Work Permit)." width="100%" />
</picture>

<a href="https://juanpnaranjo.com"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/intro/btn-portfolio-dark.svg" /><img src="assets/intro/btn-portfolio-light.svg" alt="Portfolio: juanpnaranjo.com" width="32%" /></picture></a> <a href="https://www.linkedin.com/in/juan-naranjo-a7a72b276/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/intro/btn-linkedin-dark.svg" /><img src="assets/intro/btn-linkedin-light.svg" alt="LinkedIn: Juan Naranjo" width="32%" /></picture></a> <a href="mailto:juan@juanpnaranjo.com"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/intro/btn-email-dark.svg" /><img src="assets/intro/btn-email-light.svg" alt="Email: juan@juanpnaranjo.com" width="32%" /></picture></a>

<a href="https://www.credly.com/badges/06570130-286d-4e0d-994d-436bc341c647/public_url"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/intro/cert-aws-dark.svg?v=2" /><img src="assets/intro/cert-aws-light.svg?v=2" alt="AWS Certified Solutions Architect – Associate (verify on Credly)" width="24%" /></picture></a> <a href="https://www.credly.com/badges/28bf80cd-31ca-46cc-ace3-8d305c52766f/public_url"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/intro/cert-security-dark.svg?v=2" /><img src="assets/intro/cert-security-light.svg?v=2" alt="CompTIA Security+ (verify on Credly)" width="24%" /></picture></a> <a href="https://www.credly.com/badges/70016af8-3ecc-41fb-abbf-7f4b13a818e6/public_url"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/intro/cert-azure-dark.svg?v=2" /><img src="assets/intro/cert-azure-light.svg?v=2" alt="Microsoft Azure Fundamentals AZ-900 (verify on Credly)" width="24%" /></picture></a> <a href="https://tryhackme.com/p/JuanNP"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/intro/cert-thm-dark.svg?v=2" /><img src="assets/intro/cert-thm-light.svg?v=2" alt="TryHackMe top 4%: 76 rooms, 12 badges" width="24%" /></picture></a>

</div>

## ✨ At a glance

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/glance-dark.svg" />
  <img src="assets/glance-light.svg" alt="Cloud, DevOps &amp; Full-Stack: 3 production sites for paying clients. Freelance, Apr 2025 – Oct 2026. Terraform on AWS, k3s, Docker, React, TypeScript and Node, and I ran the Linux servers they live on (NGINX, PM2, TLS). Security: Top 4% on TryHackMe. CompTIA Security+ and PortSwigger Web Security Academy. 1st place, Terraform challenge, AWS Student Community Day (Sheridan College). Incident Response: BlackSuit ransomware recovery. IT intern at Sertecpet (Quito) when the company was hit. I spent the rest of the summer restoring virtual machines, rebuilding backups and getting data back to the people who needed it. How I Work: 0 secrets in code. Secrets never live in code, and every project below says plainly what is built and what is still in progress." width="100%" />
</picture>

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

<table>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/Pedriux0/cloudguard"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/project-cloudguard-dark.svg" /><img src="assets/cards/project-cloudguard-light.svg" alt="01 CloudGuard. Public code. Finds 12 common AWS misconfigurations and can&#x27;t change a thing in your account. 2026 · solo build. Built with Python, AWS IAM, CIS Benchmark, MFA." width="100%" /></picture></a>
<br /><sub><a href="https://github.com/Pedriux0/cloudguard">Code</a> · <a href="https://github.com/Pedriux0/cloudguard/blob/main/docs/demo.gif">Demo</a></sub>
</td>
<td width="50%" valign="top">
<a href="https://inventoryorderingportal.cloud"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/project-inventory-dark.svg" /><img src="assets/cards/project-inventory-light.svg" alt="02 Inventory &amp; Ordering Portal. Live. 221 tests in a six-job GitHub Actions pipeline, run on every pull request. Hamilton, ON, Capstone · v2.4.0 live. Built with React, Node, MariaDB, Cypress." width="100%" /></picture></a>
<br /><sub><a href="https://inventoryorderingportal.cloud">Live site</a> · <a href="https://github.com/Pedriux0/inventory-ordering-portal">Code</a></sub>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/project-delman-dark.svg" /><img src="assets/cards/project-delman-light.svg" alt="03 Delman. Private · phase 5 of 10. A private AI assistant on my own hardware, passed 12 of 12 prompt-injection tests. Since Nov 2026 · planned in Linear. Built with TypeScript, Node, Ollama, LangGraph.js." width="100%" /></picture>
<br /><sub>🔒 Code is in a private repo</sub>
</td>
<td width="50%" valign="top">
<a href="https://github.com/Pedriux0/rolling-die-inventory"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/project-rolling-die-dark.svg" /><img src="assets/cards/project-rolling-die-light.svg" alt="04 The Rolling Die. Public code. Board game store inventory with a Discord bot that answers from live stock. Oct 2026 · college project. Built with Express, SQLite, Discord.js, socket.io." width="100%" /></picture></a>
<br /><sub><a href="https://github.com/Pedriux0/rolling-die-inventory">Code</a></sub>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/Pedriux0/client-hosting-iac"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/project-client-hosting-dark.svg" /><img src="assets/cards/project-client-hosting-light.svg" alt="05 Client Hosting, as Code. In progress. Multi-AZ AWS hosting as Terraform, with a database the internet can&#x27;t reach. 2026 · code validated, not applied yet. Built with Terraform, AWS, VPC, Secrets Manager." width="100%" /></picture></a>
<br /><sub><a href="https://github.com/Pedriux0/client-hosting-iac">Code</a> · <a href="https://github.com/Pedriux0/client-hosting-iac/blob/main/DECISIONS.md">Decisions</a></sub>
</td>
<td width="50%" valign="top">
<a href="https://daily-bugglespiderman.com/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/project-daily-bugle-dark.svg" /><img src="assets/cards/project-daily-bugle-light.svg" alt="06 Daily Bugle Newsroom. Live. A live news site that costs $0 per visit: free data sources and a local AI model. 2026 · personal project. Built with React, Express.js, Ollama, RSS." width="100%" /></picture></a>
<br /><sub><a href="https://daily-bugglespiderman.com/">Live site</a> · <a href="https://github.com/Pedriux0/daily-bugle-newsroom">Code</a></sub>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/Pedriux0/Beer-Demand-Planning-Mini-Stack"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/project-beer-demand-dark.svg" /><img src="assets/cards/project-beer-demand-light.svg" alt="07 Beer Demand Planning. In progress. Forecasts demand per product and turns it into a weekly production plan. 2026 · solo build. Built with Python, pandas, scikit-learn, React." width="100%" /></picture></a>
<br /><sub><a href="https://github.com/Pedriux0/Beer-Demand-Planning-Mini-Stack">Code</a></sub>
</td>
<td width="50%" valign="top">
<a href="https://juanpnaranjo.com"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/project-portfolio-dark.svg" /><img src="assets/cards/project-portfolio-light.svg" alt="08 Developer Portfolio. Live. Run on my own VPS: enforced CSP, self-hosted fonts and contact form, no trackers. 2026 · solo build. Built with React, Vite, Tailwind CSS, Node." width="100%" /></picture></a>
<br /><sub><a href="https://juanpnaranjo.com">Live site</a></sub>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/Pedriux0/aiops-agent"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/project-aiops-dark.svg" /><img src="assets/cards/project-aiops-light.svg" alt="09 AIOps Agent. Public code. Anomaly detection with confidence-tiered incident response. Prototype. Built with Python, FastAPI, scikit-learn, Claude API." width="100%" /></picture></a>
<br /><sub><a href="https://github.com/Pedriux0/aiops-agent">Code</a> · <a href="https://youtu.be/aRi1Jj5Dbv0">Video</a></sub>
</td>
<td width="50%" valign="top">
<a href="https://pedriux0.github.io/flappy-kiro/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/project-flappy-kiro-dark.svg" /><img src="assets/cards/project-flappy-kiro-light.svg" alt="10 Flappy Kiro. Live. Built in an afternoon to see what an agentic IDE is good at. 2026 · solo build. Built with JavaScript, Canvas, Kiro." width="100%" /></picture></a>
<br /><sub><a href="https://pedriux0.github.io/flappy-kiro/">Play</a> · <a href="https://github.com/Pedriux0/flappy-kiro">Code</a></sub>
</td>
</tr>
</table>

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/divider-dark.svg" />
  <img src="assets/divider-light.svg" alt="" width="100%" />
</picture>
</p>

## 🤝 Client work (freelance, Apr 2025 – Oct 2026)

<table>
<tr>
<td width="50%" valign="top">
<a href="https://multilateralliance.com"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/client-mait-dark.svg" /><img src="assets/cards/client-mait-light.svg" alt="01 MAIT Platform. Client · live. Production SaaS serving real users, with role-based access and Stripe billing. Freelance client project. Built with NestJS, Next.js, Stripe, Docker." width="100%" /></picture></a>
<br /><sub><a href="https://multilateralliance.com">Live site</a></sub>
</td>
<td width="50%" valign="top">
<a href="https://www.hamiltonburgerfest.com"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/client-burgerfest-dark.svg" /><img src="assets/cards/client-burgerfest-light.svg" alt="02 Hamilton Burger Fest. Client · live. Festival platform whose traffic passed 3× its hosting quota: 17.3 GB against 5.5 GB. Hamilton, ON, Sep 2026. Built with React, TypeScript, Supabase." width="100%" /></picture></a>
<br /><sub><a href="https://www.hamiltonburgerfest.com">Live site</a></sub>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://www.spotlessclean.ca"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cards/client-spotless-dark.svg" /><img src="assets/cards/client-spotless-light.svg" alt="03 Spotless Clean Ing. Client · live. First version raised online bookings by 30%; Astro rebuild cut images from 48 MB to under 10 MB. Hamilton &amp; GTA, Oct 2026 rebuild. Built with Astro, Tailwind CSS, SEO." width="100%" /></picture></a>
<br /><sub><a href="https://www.spotlessclean.ca">Live site</a></sub>
</td>
<td width="50%" valign="middle" align="center">
<b>Client recommendations</b><br /><sub>Written by these clients, on my <a href="https://www.linkedin.com/in/juan-naranjo-a7a72b276/">LinkedIn</a></sub>
</td>
</tr>
</table>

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
