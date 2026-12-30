<a name="top"></a>
<div align="center">

**🇬🇧 English**　[🇮🇷 فارسی](README.fa.md)　[🇸🇦 العربية](README.ar.md)　[🇷🇺 Русский](README.ru.md)　[🇨🇳 中文](README.zh.md)

<img src="docs/prism/hero.svg" width="100%" alt="Penka · Codex · UI / API / QA">

<a href="docs/SKILLS.md"><img width="48%" src="docs/prism/en0.svg" alt="286 skills"></a> <a href="plugins/penka/skills/penka-ui-lab/SKILL.md"><img width="48%" src="docs/prism/en1.svg" alt="8 UI styles"></a>

<a href="plugins/penka/skills/penka-blueprint/assets/starter/README.md"><img width="48%" src="docs/prism/en2.svg" alt="6 starter apps"></a> <a href="plugins/penka/skills/penka-typography-engineering/SKILL.md"><img width="48%" src="docs/prism/en3.svg" alt="40 Persian font files"></a>

<h1 dir="ltr">Penka for Codex · 286 AI coding skills</h1>
<p dir="ltr">Penka helps coding agents design interfaces, review APIs, debug software and test changes. Start with a task in your own repository or explore the local demos for real-time collaboration, automation and database work.</p>

<a href="https://github.com/SoPenka/Penka/raw/refs/heads/main/Penka-10.8.0-Public.zip"><img width="48%" src="docs/prism/en4.svg" alt="⬇️ Download version 10.8.0"></a> <a href="docs/SKILLS.md"><img width="48%" src="docs/prism/en5.svg" alt="286 · Penka"></a>

[**⬇️ Download version 10.8.0**](https://github.com/SoPenka/Penka/raw/refs/heads/main/Penka-10.8.0-Public.zip)　·　**Free for now**

[Install](#start)  ·  [Explore skills](#skills)  ·  [Live lab](#live)  ·  [Showcase](#vitrin)  ·  [Prompts](#examples)  ·  [FAQ](#faq)  ·  [Release history](#releases)

</div>

<div dir="ltr">

<a name="start"></a>

<img src="docs/prism/s0.svg" width="100%" alt="">

## 🚀 Install Penka from GitHub

Use Git and a Codex CLI that supports plugins. These commands installed and enabled version 10.8.0 in a clean profile with Codex CLI 0.172.0-alpha.2.

<div dir="ltr">

```sh
codex plugin marketplace add SoPenka/Penka --ref main --json
codex plugin add parsa-dev-studio@penka-public --json
codex plugin list --json
```

</div>

Check `installed` for `parsa-dev-studio@penka-public`, version `10.8.0` and `enabled: true`. Penka is the display name.

<details>
<summary><b>📦 Update, verify or download the ZIP</b></summary>

**Refresh the marketplace and reinstall from the updated catalog**

<div dir="ltr">

```sh
codex plugin marketplace upgrade penka-public --json
codex plugin add parsa-dev-studio@penka-public --json
codex plugin list --json
```

</div>

### Manual ZIP download · other compatible hosts

[**⬇️ Download version 10.8.0**](https://github.com/SoPenka/Penka/raw/refs/heads/main/Penka-10.8.0-Public.zip)

1. Download and extract the package.
2. Use a compatible host that supports loading plugin skills and follow its instructions.
3. Describe your project, constraints and desired outcome. Select relevant skills when the host supports selection.
4. Review changes and run project-specific tests before deployment.

<div dir="ltr">

SHA-256 · Penka-10.8.0-Public.zip

~~~text
6f784b4e6d0174e0b6df0ffc289f57a53140104a58f9335f0b644e148fb23e19
~~~

</div>

</details>

After installation, select Penka in your host and try a focused task.

> Add live stock updates to this dashboard. Keep unsent changes after a disconnect. Have two users edit the same item and show how the conflict is resolved.

<a name="skills"></a>

<img src="docs/prism/s1.svg" width="100%" alt="">

## 🧩 Find the right skill for your project

Choose a starting point below. Each link opens a guide or a runnable example. The mode planner suggests a smaller set of relevant guides.

### <img src="docs/prism/i7.svg" width="35" alt=""> Project diagnostics

Inspect manifests and tools. Reproduce a bug in a disposable copy and test a focused fix.

[Doctor](plugins/penka/skills/penka-doctor/SKILL.md) · [AutoFix](plugins/penka/skills/penka-autofix/SKILL.md) · [Modes](plugins/penka/skills/penka-modes/SKILL.md)

### <img src="docs/prism/i8.svg" width="35" alt=""> UI design and accessibility

Compare eight design styles, export CSS variables and check mobile layouts in light, dark, RTL and LTR modes.

[UI Lab](plugins/penka/skills/penka-ui-lab/SKILL.md) · [Liquid Glass](plugins/penka/skills/penka-design-collection/SKILL.md) · [RTL](plugins/penka/skills/penka-persian-rtl-advanced/SKILL.md)

### <img src="docs/prism/i9.svg" width="35" alt=""> Web and mobile development

Connect React or Next.js screens to an API. Review WordPress permissions or plan offline mobile states.

[React](plugins/penka/skills/react-expert/SKILL.md) · [WordPress](plugins/penka/skills/wordpress-pro/SKILL.md) · [Mobile](plugins/penka/skills/penka-mobile-desktop/SKILL.md)

### <img src="docs/prism/i10.svg" width="35" alt=""> Databases

Model relationships, inspect SQLite, review PostgreSQL indexes and rehearse a restore.

[SQLite](plugins/penka/skills/penka-database/SKILL.md) · [PostgreSQL](plugins/penka/skills/postgres-pro/SKILL.md) · [Redis](plugins/penka/skills/penka-redis-core/SKILL.md)

### <img src="docs/prism/i11.svg" width="35" alt=""> Security

Review access by role, session expiry, secret handling and dependencies before deployment.

[Access](plugins/penka/skills/penka-access-control-security/SKILL.md) · [Sessions](plugins/penka/skills/penka-session-guardian/SKILL.md) · [Review](plugins/penka/skills/penka-secure-code-review/SKILL.md)

### <img src="docs/prism/i12.svg" width="35" alt=""> Data and automation

Reconcile CSV files, check spreadsheet keys and test n8n workflows with synthetic events.

[Data Studio](plugins/penka/skills/penka-data-studio/SKILL.md) · [n8n](plugins/penka/skills/using-n8n-skills-official/SKILL.md) · [Automation](plugins/penka/skills/penka-automation-lab/SKILL.md)

### <img src="docs/prism/i13.svg" width="35" alt=""> Testing and delivery

Compare screenshots, run regression checks and review release evidence and rollback steps.

[Visual QA](plugins/penka/skills/penka-visual-qa/SKILL.md) · [Inspector](plugins/penka/skills/penka-inspector/SKILL.md) · [Benchmark](plugins/penka/skills/penka-benchmark/SKILL.md)

**[🗂️ Browse the complete directory of 286 skills](docs/SKILLS.md)**

### 🎨 [Local design](plugins/penka/skills/penka-local-design/scripts/README.md)

16 local design workflows for briefs, design tokens, linked prototypes, component starters, static snapshots and silent walkthroughs. Python 3.10+ with no additional packages or service account. Framework builds require the matching toolchain.

<a name="live"></a>

## ⚡ Live collaboration with WebSocket and SSE

<img src="docs/prism/pulse.svg" width="100%" alt="WebSocket · 1,000 · p95 256.83 ms">

Open a shared board in two browser profiles. Edit the same cell offline and online, compare both versions, then change an editor’s permissions while connected. The lab includes a durable queue, history and a separate Yjs text merge example.

[Run the lab](plugins/penka/skills/penka-realtime-engineering/lab/README.md) · [Transport guide](plugins/penka/skills/penka-realtime-engineering/INTEGRATION.md) · [Test results](plugins/penka/skills/penka-realtime-engineering/VALIDATION.md)

> **Local tests**<br>
> One update reached 1,000 WebSocket connections across two processes on one machine. The 95th percentile was 256.83 ms. This single run does not predict production throughput.

<a name="vitrin"></a>

<img src="docs/prism/s3.svg" width="100%" alt="">

## 🛍️ Vitrin · Multilingual storefront

Explore the catalog, compare themes and open a product page. Select a language at the top to change the screenshots. Orders and payments use simulated data.

<a href="vitrin-en-light.jpg"><img src="vitrin-en-light.jpg" alt="Vitrin · Light storefront" width="100%"></a>

<table><tr><td width="50%" align="center"><a href="vitrin-en-dark.jpg"><img src="vitrin-en-dark.jpg" alt="Vitrin · Dark storefront" width="100%"></a><br><sub>Dark storefront</sub></td><td width="50%" align="center"><a href="vitrin-en-product.jpg"><img src="vitrin-en-product.jpg" alt="Vitrin · Product details and specifications" width="100%"></a><br><sub>Product details and specifications</sub></td></tr></table>

<a name="examples"></a>

<img src="docs/prism/s4.svg" width="100%" alt="">

## 💬 Prompts to try

Include the relevant files, project constraints and a clear way to verify the result.

<details>
<summary><b>🎨 Mobile redesign</b></summary>

> Review this product page at 360 px. Keep the brand colors, make the price and buy button easier to read, and prevent long titles from causing horizontal scrolling. Show both themes.

</details>

<details>
<summary><b>🛒 Cart bug</b></summary>

> A rapid double tap adds the item twice. Reproduce the issue, trace the request to the API and add tests for repeated taps and a dropped connection.

</details>

<details>
<summary><b>🔎 Release review</b></summary>

> Test sign-up in Persian and English using only the keyboard. For each issue, report severity, reproduction steps and a proposed fix. List any checks you could not run separately.

</details>

<a name="faq"></a>

## <img src="docs/prism/i5.svg" width="32" alt=""> FAQ

<details>
<summary><b>Does Penka include an AI model?</b></summary>

Your host supplies the model, tools and permissions. Penka supplies task guides, scripts and examples. Review scripts before running them on a trusted project.

</details>

<details>
<summary><b>Can I use Penka without Codex?</b></summary>

Compatible hosts can load the package or individual guides. Check their installation rules. Penka currently has no public listing in the ChatGPT plugin store.

</details>

<details>
<summary><b>Is it free to use?</b></summary>

Penka is currently free to use. Original Penka material may not be modified or redistributed. Third-party components retain their own licenses.

</details>

<a name="releases"></a>

## <img src="docs/prism/i6.svg" width="32" alt=""> Release history

<details>
<summary><b>10.8.0 · 10.7.0 · 10.6.1 · 10.6.0 · 10.5.0 · 10.4.0</b></summary>

### Penka 10.8.0

16 local design workflows for briefs, design tokens, linked prototypes, component starters, static snapshots and silent walkthroughs. Python 3.10+ with no additional packages or service account. Framework builds require the matching toolchain.

### Penka 10.7.0

Measure alignment, spacing and clipping at selected screen widths. Route explicit skill IDs directly and prioritize responsive layout checks. Tested on 36 local browser fixtures in both directions.

### Penka 10.6.1

Browser checks now use native assertions under the existing content security policy.

[Live Lab](plugins/penka/skills/penka-realtime-engineering/lab/README.md)

### Penka 10.6.0

Live collaboration lab with offline edits, conflict review, presence, permission updates and history. Tested one update across 1,000 local connections.

[Live Lab](plugins/penka/skills/penka-realtime-engineering/lab/README.md)

### Penka 10.5.0

Live updates in all six starters and a reusable WebSocket and SSE feed with ordered replay for applications and services. Includes browser tests and local delivery measurements.

[Realtime](plugins/penka/skills/penka-realtime-engineering/INTEGRATION.md) · [Validation](plugins/penka/skills/penka-realtime-engineering/VALIDATION.md)

### Penka 10.4.0

Deduplicated routing, optional guide budgets, approved local project notes and release checks. UI Lab now exports CSS tokens across eight styles.

[Validation](plugins/penka/skills/penka-benchmark/VALIDATION-10.4.md)

</details>

<details>
<summary><b>10.3.0 → 9.0.0</b></summary>

### Penka 10.3.0

Live Google Sheets range audit, official ClamAV signatures and local HTTPS recovery drills for all six starters. AWS KMS and Power BI checks remain simulated.

[Validation](plugins/penka/skills/penka-benchmark/VALIDATION-10.3.md)

### Penka 10.2.0

Integration checks for MySQL, MongoDB, Redis, Sheets and ClamAV. New AWS KMS and Power BI adapters were tested with simulated services. See the local model comparison and limits below.

[Validation](plugins/penka/skills/penka-benchmark/VALIDATION.md)

### Penka 10.1.0

270 skills · Random public record IDs, scoped sessions, password upgrades, optional admin TOTP, passkey step-up, chat notifications, a PostgreSQL metadata adapter and local cryptography checks. Existing sessions expire on upgrade. Back up the demo database first. Local examples require separate deployment review.

[Security](plugins/penka/skills/penka-security/SKILL.md) · [PQC](plugins/penka/skills/penka-post-quantum/SKILL.md) · [Migration](plugins/penka/skills/penka-blueprint/assets/starter/README.md)

### Penka 10.0.0

255 skills · SQLite health, schema maps, verified copies and Persian text cleanup. Seven adapted database guides from five publishers. Run integrated project reviews, compare six UI styles and explore six local team demos. Use synthetic data. Live services and model benchmarks require separate configuration.

[Database Lab](plugins/penka/skills/penka-database/SKILL.md) · [Team demos](plugins/penka/skills/penka-blueprint/assets/starter/README.md)

### Penka 9.13.0

Test candidate fixes on clean Git copies, compare paired runs, and inspect release checks. Try six local SQLite workflows, three UI styles, visual diffs, spreadsheet reconciliation, n8n fixtures and language examples. The templates are single-operator starters. Model comparisons require your own drivers.

Style collection · Ask for Clear Hybrid Liquid Glass on a tab bar or ask for design advice. The preset is applied only when you choose it.

[Liquid Glass · HTML](plugins/penka/skills/penka-design-collection/assets/clear-hybrid/Liquid-Glass-Day-Night.html) · [📖](plugins/penka/skills/penka-design-collection/assets/clear-hybrid/Liquid-Glass-Day-Night.md)

### Release notes · 9.0.0

Penka identity and icon, renamed Penka skills, 203 skills and a public typography collection with 40 Persian font files.

</details>

### 📌 Important details

Skills provide instructions, not guaranteed results or independent access to every tool. Capabilities and tools depend on your host and configuration. The Vitrin demo uses sample data and simulated payment. The public package excludes 17 font files with unresolved redistribution permissions.

### 🤝 Rights and support

Original Penka material is provided for use without permission to modify or redistribute. Third-party components retain their own licenses. For support, email [parsa.nanakar@gmail.com](mailto:parsa.nanakar@gmail.com).

</div>

---

<div align="center">

<a href="#top">↑ Back to top</a>　·　<a href="mailto:parsa.nanakar@gmail.com">Support</a>　·　<a href="https://github.com/SoPenka/Penka">GitHub</a>

</div>
