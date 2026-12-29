<p>
<picture>
  <source media="(prefers-color-scheme: dark) and (max-width: 600px)" srcset="assets/hero-dark-mobile.svg">
  <source media="(max-width: 600px)" srcset="assets/hero-light-mobile.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg">
  <img src="assets/hero-light.svg" width="100%" alt="Adeleke Kehinde. Software engineer. I build AI systems and the backends they depend on.">
</picture>
</p>

I'm a software engineer in Lagos, Nigeria. I work on backends, full products, and AI features for teams that act on what the software tells them.

- **Hitech Construction**: the AI layer and operations modules of the company's internal system
- **THCO**: client products, including Oyela and TASCK OS
- **Larkwave**: backend services for a fintech platform, in C# and ASP.NET Core

## AI that asks before it changes anything

At Hitech I designed and built the AI layer over an internal system of more than 30 apps. Eight department agents answer questions, and a coordinator sends each question to the right one.

<p>
<picture>
  <source media="(prefers-color-scheme: dark) and (max-width: 600px)" srcset="assets/flow-dark-mobile.svg">
  <source media="(max-width: 600px)" srcset="assets/flow-light-mobile.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/flow-dark.svg">
  <img src="assets/flow-light.svg" width="100%" alt="A question goes to a coordinator, then to one of eight department agents, then through the access of the person asking. Counts come from the database, blocked records stay blocked, and changes wait for a person to approve them.">
</picture>
</p>

- **Permissions live in code, not in the prompt.** An agent reads records as the person asking, with that person's access.
- **People approve every change.** Agents can only suggest one. Nothing is saved until someone signs it off, and a log keeps the history.
- **Counts are counted.** Spreadsheets become real rows, so "how many" is answered by a database query.
- **It is tested.** More than 700 automated tests cover the AI layer.

<sub>The drawing uses simplified examples. The system is private, so there is no code to link here.</sub>

## Live now

<p>
  <a href="https://oyela.ai"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/oyela-dark.svg"><img src="assets/oyela-light.svg" width="49%" alt="Oyela, family assessments with AI written reports. Opens oyela.ai"></picture></a>
  <a href="https://23-web.vercel.app"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/twenty3-dark.svg"><img src="assets/twenty3-light.svg" width="49%" alt="TWENTY3, a fashion label with a shop and an AI stylist. Opens the shop"></picture></a>
</p>

I built and manage Oyela at THCO: React, FastAPI, MongoDB, Claude, Stripe and Paystack. TWENTY3 is designed and built by me, in React.

## More work

| Project | What it is | My part |
| :-- | :-- | :-- |
| **TASCK OS** | Clients, briefs and approvals for creative work, in one system | Built and manage it |
| **IHS Procure** | Vendor onboarding for IHS Towers | Frontend, with other engineers |
| **Talent Nation** | A fellowship platform for AI engineers | Frontend and some backend |

## Code you can read

**[Deep research agent](https://github.com/hexkoda23/Deep-research-agent)** · Python<br>
Breaks a question into smaller ones, searches the web, scores its sources, checks what is missing, then writes an answer with citations.

**[Wallet transfer API](https://github.com/hexkoda23/wallet-money-transfer)** · C#, ASP.NET Core, PostgreSQL<br>
Moves money between wallets. Row locks stop two transfers from spending the same balance, and an idempotency key stops a retry from paying twice.

## What I work with

- **Backend**: Python, Django, FastAPI, C#, ASP.NET Core, NestJS
- **AI**: Claude, OpenAI, multi agent systems, document search (RAG)
- **Frontend**: TypeScript, React, Next.js, HTMX, Tailwind
- **Data and delivery**: PostgreSQL, pgvector, MongoDB, Redis, Docker, Azure DevOps

## Say hello

[Portfolio](https://adeleke-kehinde-portfolio.vercel.app) · [LinkedIn](https://www.linkedin.com/in/kehinde-adeleke-668889331) · [kehindeadeleke92@gmail.com](mailto:kehindeadeleke92@gmail.com)
