<a name="top"></a>
<div align="center">

**🇬🇧 English** · [🇮🇷 فارسی](README.fa.md) · [🇸🇦 العربية](README.ar.md) · [🇷🇺 Русский](README.ru.md) · [🇨🇳 中文](README.zh.md)

<br>
<img src="penka-logo.png" width="116" alt="Penka">

<h1>Penka</h1>
<p dir="ltr"><strong>From the first screen to the final regression test</strong></p>

<img alt="Version 10.6.1" src="https://img.shields.io/badge/version-10.6.1-7558F5?style=for-the-badge">
<img alt="270 skills" src="https://img.shields.io/badge/skills-270-00A9A5?style=for-the-badge">
<img alt="40 Persian font files" src="https://img.shields.io/badge/Persian%20font%20files-40-C85584?style=for-the-badge">

[**⬇️ Download version 10.6.1**](https://github.com/SoPenka/Penka/raw/refs/heads/main/Penka-10.6.1-Public.zip)　·　**Free for now**

[🧩 Capabilities](#skills)　 [🛍️ Showcase](#vitrin)　 [💬 Try a prompt](#examples)　 [🚀 Quick start](#start)

</div>

---

<div dir="ltr">

Penka is a collection of 270 specialist guides for AI assistants. Each skill focuses on a specific task. For a checkout redesign, you can start by mapping the purchase flow, refine the form on mobile, then write tests for failed payments.

<a name="vitrin"></a>

## 🛍️ Showcase · Vitrin storefront

<a href="vitrin-en-light.jpg"><img src="vitrin-en-light.jpg" width="100%" alt="Home in light mode"></a>

<table dir="ltr">
<tr><td width="50%" align="center"><a href="vitrin-en-dark.jpg"><img src="vitrin-en-dark.jpg" width="100%" alt="Home in dark mode"></a><br><b>Home in dark mode</b></td><td width="50%" align="center"><a href="vitrin-en-product.jpg"><img src="vitrin-en-product.jpg" width="100%" alt="Product details"></a><br><b>Product details</b></td></tr>
</table>

Compare the product cards across themes, then open the detail view to see how descriptions and specifications sit alongside purchase options. Choose a flag above to see the same screens in another language. Products, orders and payments are simulated.

<a name="skills"></a>

## 🧩 Capabilities

| Project area | What to ask Penka to do |
| :--- | :--- |
| 🎨 **UI design** | Decide where price, swatches and the buy button belong on a product page. Include loading and sold-out states. |
| 🧩 **Frontend** | Turn a layout into reusable React components, centralize spacing and color in CSS, and respect reduced-motion preferences. |
| 🌐 **Localization** | Check mixed Persian text, numbers and product codes. Review arrow direction and field alignment when switching between RTL and LTR. |
| ⚙️ **Backend & data** | Define request and response examples for an order API, document validation errors and model the relationship between orders and line items. |
| 🔌 **WordPress** | Review role permissions and check whether a plugin change affects other users’ accounts. |
| 🧪 **Testing & debugging** | Reproduce an issue, trace it to the code and write a regression test that fails before the fix and passes afterwards. |
| 📦 **Release planning** | Summarize changes, review dependencies and document deployment and rollback steps. |

<a name="examples"></a>

## 💬 Try a prompt

Include the relevant files, project constraints and a clear way to verify the result.

<details open>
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

<a name="start"></a>

## 🚀 Quick start

### Install from GitHub with Codex CLI

Use a recent Codex CLI with `codex plugin marketplace` and Git. Run these commands in a terminal. No ZIP extraction is needed.

<div dir="ltr">

```sh
codex plugin marketplace add SoPenka/Penka --ref main --json
codex plugin add parsa-dev-studio@penka-public --json
codex plugin list --json
```

</div>

Check `installed` for `parsa-dev-studio@penka-public`, version `10.6.1` and `enabled: true`. Penka is the display name.

**Refresh the marketplace and reinstall from the updated catalog**

<div dir="ltr">

```sh
codex plugin marketplace upgrade penka-public --json
codex plugin add parsa-dev-studio@penka-public --json
codex plugin list --json
```

</div>

### Manual ZIP download · other compatible hosts

[**⬇️ Download version 10.6.1**](https://github.com/SoPenka/Penka/raw/refs/heads/main/Penka-10.6.1-Public.zip)

1. Download and extract the package.
2. Use a compatible host that supports loading plugin skills and follow its instructions.
3. Describe your project, constraints and desired outcome. Select relevant skills when the host supports selection.
4. Review changes and run project-specific tests before deployment.

> ℹ️ Installation depends on whether your AI host supports this plugin package or its skills. The ChatGPT plugin directory listing has not been submitted or approved, so public store installation is unavailable.

---

<details>
<summary><b>📋 Release details & licensing</b></summary>

### 🆕 Penka 10.6.1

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

### 🆕 Release notes · 9.0.0

Penka identity and icon, renamed Penka skills, 203 skills and a public typography collection with 40 Persian font files.

### 📌 Important details

Skills provide instructions, not guaranteed results or independent access to every tool. Capabilities and tools depend on your host and configuration. The Vitrin demo uses sample data and simulated payment. The public package excludes 17 font files with unresolved redistribution permissions.

### 🤝 Rights and support

Original Penka material is provided for use without permission to modify or redistribute. Third-party components retain their own licenses. For support, email [parsa.nanakar@gmail.com](mailto:parsa.nanakar@gmail.com).

</details>

</div>

<p align="center"><a href="#top">↑ Back to top</a></p>
