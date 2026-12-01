<div align="center">

# Juan Pablo Naranjo

**Cloud & DevOps · Full-Stack Developer · Security-minded**

I build web applications, then build and secure the infrastructure they run on, as code.

📍 Toronto, ON · 🎓 Mohawk College, Dec 2026 · ✅ **Open to full-time roles from January 2027**

[![Portfolio](https://img.shields.io/badge/Portfolio-juanpnaranjo.com-0A66C2?style=for-the-badge)](https://juanpnaranjo.com)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Juan_Naranjo-0A66C2?style=for-the-badge)](https://www.linkedin.com/in/juan-naranjo-a7a72b276/)
[![Email](https://img.shields.io/badge/Email-juan%40juanpnaranjo.com-0A66C2?style=for-the-badge)](mailto:juan@juanpnaranjo.com)

[![AWS Certified Solutions Architect – Associate](https://img.shields.io/badge/AWS-Solutions_Architect_Associate-FF9900?style=flat-square)](https://www.credly.com/badges/06570130-286d-4e0d-994d-436bc341c647/public_url)
[![CompTIA Security+](https://img.shields.io/badge/CompTIA-Security%2B-C8202F?style=flat-square)](https://www.credly.com/badges/28bf80cd-31ca-46cc-ace3-8d305c52766f/public_url)
[![Microsoft Azure Fundamentals](https://img.shields.io/badge/Azure-AZ--900-0078D4?style=flat-square)](https://www.credly.com/badges/70016af8-3ecc-41fb-abbf-7f4b13a818e6/public_url)

</div>

## At a glance

- **Cloud & IaC:** Terraform on AWS (VPC, ALB + ACM, WAFv2, private RDS, KMS, Secrets Manager), k3s, Docker, Linux, NGINX
- **Full-stack:** React, TypeScript, Node, Express, MySQL, Python. Shipped and maintain **3 client sites** as a freelancer (Apr 2025 – Oct 2026)
- **Security:** CompTIA Security+, TryHackMe top 4%, PortSwigger Web Security Academy
- **Recognition:** 🥇 1st place, Terraform challenge, AWS Student Community Day (Sheridan College)
- **How I work:** secrets never live in code, and every project below says plainly what is built and what is still in progress

## Featured: Client Hosting as Code

**[client-hosting-iac](https://github.com/Pedriux0/client-hosting-iac)** · 🟡 In progress (code only, nothing applied yet)

The AWS environment I'd want for hosting small-business client sites, written entirely in Terraform: a two-AZ VPC, a private database, TLS at the load balancer, a web application firewall, and encryption keys and secrets kept out of the code.

```mermaid
flowchart LR
    user["Visitor"] --> alb["Application Load Balancer<br/>TLS certificate from ACM"]
    waf["WAFv2 web ACL"] -. "filters requests" .- alb
    subgraph vpc["VPC across 2 availability zones"]
        alb
        rds[("RDS MySQL<br/>private subnets")]
    end
    sm["Secrets Manager<br/>database credentials"]
    kms["KMS key"] -. "encrypts" .-> rds
    kms -. "encrypts" .-> sm
```

<!-- CI_CHECKS_START -->
**Planned for CI:** a cost gate that fails a pull request when the estimated monthly bill passes an approved ceiling, and a check that fails if anything except the load balancer is open to the internet.
<!-- CI_CHECKS_END -->

Design decisions and trade-offs are written up in [DECISIONS.md](https://github.com/Pedriux0/client-hosting-iac/blob/main/DECISIONS.md).

## Projects

🟢 Live · 🟡 In progress · 🔒 Private

### Cloud & DevOps

| Project | Status | What it shows |
|---|---|---|
| [client-hosting-iac](https://github.com/Pedriux0/client-hosting-iac) | 🟡 | Terraform on AWS: two-AZ VPC, ALB + ACM, WAFv2, private RDS, KMS, Secrets Manager |
| [BEE build map](https://map.lowbee.app) | 🟡 | Battery forecast service on single-node k3s, provisioned with Terraform, built with a collaborator |
| [Beer-Demand-Planning-Mini-Stack](https://github.com/Pedriux0/Beer-Demand-Planning-Mini-Stack) | 🟢 | Small data stack with its own CI pipeline |

### Security

| Project | Status | What it shows |
|---|---|---|
| [cloudguard](https://github.com/Pedriux0/cloudguard) | 🟢 | Read-only AWS audit CLI: 12 checks (11 mapped to CIS, 1 to AWS FSBP), MFA-session support, 64 tests |
| [aiops-agent](https://github.com/Pedriux0/aiops-agent) | 🟢 | Anomaly detection that routes every action to AUTO, CONFIRM or ESCALATE |

### Full-stack

| Project | Status | What it shows |
|---|---|---|
| [inventory-ordering-portal](https://github.com/Pedriux0/inventory-ordering-portal) | 🟢 | Capstone: 3 user roles, 221 tests in a 6-job GitHub Actions pipeline on pull requests |
| [daily-bugle-newsroom](https://github.com/Pedriux0/daily-bugle-newsroom) | 🟢 | Personal newsroom from publisher RSS (GNews and Google News as fallbacks), YouTube Data API and NYC Open Data, $0 per visit; caches serve the last good copy when a source fails |
| [juanpnaranjo.com](https://juanpnaranjo.com) | 🟢 | My portfolio: React, Vite, Tailwind |

### AI

| Project | Status | What it shows |
|---|---|---|
| Delman | 🔒 | My private AI assistant, running a local model on my own hardware (~59 tokens/s). The agent is capped at 6 steps and 60 seconds, refuses any tool not on its allowlist, and passed 12 of 12 prompt-injection tests |

## Client work (freelance, Apr 2025 – Oct 2026)

| Client | What I delivered |
|---|---|
| **Spotless Clean** | Booking website; the client reports **30% more online bookings** |
| **Hamilton Burger Fest** | Event website whose traffic passed 3× its free hosting quota (17.3 GB against 5.5 GB) |
| **MAIT** | Business website, built and maintained |

Recommendations from these clients are on my [LinkedIn](https://www.linkedin.com/in/juan-naranjo-a7a72b276/).

## Tech

**Cloud & infrastructure:** AWS · Terraform · Docker · Kubernetes (k3s) · Linux · NGINX · GitHub Actions
**Languages & frameworks:** TypeScript · JavaScript · Python · React · Node · Express · SQL (MySQL)
**Security:** IAM least privilege · secrets management · CIS benchmarks · web security testing

---

<div align="center">

I believe life, privacy and data deserve protecting, and I build that way.

**[juanpnaranjo.com](https://juanpnaranjo.com) · [LinkedIn](https://www.linkedin.com/in/juan-naranjo-a7a72b276/) · juan@juanpnaranjo.com**

</div>
