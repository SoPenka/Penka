<a name="top"></a>
<div align="center">

[🇬🇧 English](README.en.md)　[🇮🇷 فارسی](README.fa.md)　[🇸🇦 العربية](README.ar.md)　[🇷🇺 Русский](README.ru.md)　**🇨🇳 中文**

<img src="docs/prism/hero.svg" width="100%" alt="Penka · Codex · UI / API / QA">

<a href="docs/SKILLS.md"><img width="48%" src="docs/prism/zh0.svg" alt="286 项技能"></a> <a href="plugins/penka/skills/penka-ui-lab/SKILL.md"><img width="48%" src="docs/prism/zh1.svg" alt="8 种界面风格"></a>

<a href="plugins/penka/skills/penka-blueprint/assets/starter/README.md"><img width="48%" src="docs/prism/zh2.svg" alt="6 个示例应用"></a> <a href="plugins/penka/skills/penka-typography-engineering/SKILL.md"><img width="48%" src="docs/prism/zh3.svg" alt="40 个波斯语字体文件"></a>

<h1 dir="ltr">Penka for Codex · 286 项 AI 编程技能</h1>
<p dir="ltr">Penka 帮助编程助手设计界面、审查 API、复现错误并验证修复。你可以从自己仓库中的一个任务开始，也可以在本地体验实时协作、自动化与数据库示例。</p>

<a href="https://github.com/SoPenka/Penka/raw/refs/heads/main/Penka-10.8.0-Public.zip"><img width="48%" src="docs/prism/zh4.svg" alt="⬇️ 下载 10.8.0 版本"></a> <a href="docs/SKILLS.md"><img width="48%" src="docs/prism/zh5.svg" alt="286 · Penka"></a>

[**⬇️ 下载 10.8.0 版本**](https://github.com/SoPenka/Penka/raw/refs/heads/main/Penka-10.8.0-Public.zip)　·　**目前免费**

[安装](#start)  ·  [技能](#skills)  ·  [协作实验室](#live)  ·  [案例](#vitrin)  ·  [提示词](#examples)  ·  [常见问题](#faq)  ·  [版本记录](#releases)

</div>

<div dir="ltr">

<a name="start"></a>

<img src="docs/prism/s0.svg" width="100%" alt="">

## 🚀 从 GitHub 安装 Penka

请安装 Git 和支持插件的 Codex CLI。我们已在全新的 Codex CLI 0.172.0-alpha.2 配置中使用以下命令安装并启用 10.8.0 版。

<div dir="ltr">

```sh
codex plugin marketplace add SoPenka/Penka --ref main --json
codex plugin add parsa-dev-studio@penka-public --json
codex plugin list --json
```

</div>

在 `installed` 列表中确认 `parsa-dev-studio@penka-public` 的版本为 `10.8.0`，且状态为 `enabled: true`。插件显示名称为 Penka。

<details>
<summary><b>📦 更新、验证与下载 ZIP</b></summary>

**刷新插件市场并从更新后的目录重新安装**

<div dir="ltr">

```sh
codex plugin marketplace upgrade penka-public --json
codex plugin add parsa-dev-studio@penka-public --json
codex plugin list --json
```

</div>

### 其他兼容环境可手动下载 ZIP

[**⬇️ 下载 10.8.0 版本**](https://github.com/SoPenka/Penka/raw/refs/heads/main/Penka-10.8.0-Public.zip)

1. 下载并解压压缩包。
2. 使用支持加载技能的兼容环境并遵循其说明。
3. 描述项目、限制和目标，在支持时选择相关技能。
4. 部署前审查修改并运行项目测试。

<div dir="ltr">

SHA-256 · Penka-10.8.0-Public.zip

~~~text
6f784b4e6d0174e0b6df0ffc289f57a53140104a58f9335f0b644e148fb23e19
~~~

</div>

</details>

安装后，在开发环境中选择 Penka，先尝试一项具体任务。

> 让仪表盘实时显示库存，断网时保存尚未发送的修改。用两个账号同时编辑同一件商品，并展示如何解决冲突。

<a name="skills"></a>

<img src="docs/prism/s1.svg" width="100%" alt="">

## 🧩 为项目选择合适的技能

每个链接都会打开指南或可运行的示例。模式规划工具会根据任务推荐一组相关指南。

### <img src="docs/prism/i7.svg" width="35" alt=""> 项目诊断

检查项目结构和工具，在独立副本中复现错误并验证修复。

[Doctor](plugins/penka/skills/penka-doctor/SKILL.md) · [AutoFix](plugins/penka/skills/penka-autofix/SKILL.md) · [Modes](plugins/penka/skills/penka-modes/SKILL.md)

### <img src="docs/prism/i8.svg" width="35" alt=""> 界面设计与无障碍

比较八种风格，导出 CSS 变量，在深浅主题和两种文字方向下检查移动端布局。

[UI Lab](plugins/penka/skills/penka-ui-lab/SKILL.md) · [Liquid Glass](plugins/penka/skills/penka-design-collection/SKILL.md) · [RTL](plugins/penka/skills/penka-persian-rtl-advanced/SKILL.md)

### <img src="docs/prism/i9.svg" width="35" alt=""> 网站与移动开发

将 React 或 Next.js 页面接入 API，审查 WordPress 权限，设计移动端离线体验。

[React](plugins/penka/skills/react-expert/SKILL.md) · [WordPress](plugins/penka/skills/wordpress-pro/SKILL.md) · [Mobile](plugins/penka/skills/penka-mobile-desktop/SKILL.md)

### <img src="docs/prism/i10.svg" width="35" alt=""> 数据库

设计表关系，检查 SQLite 和 PostgreSQL 索引，并演练备份恢复。

[SQLite](plugins/penka/skills/penka-database/SKILL.md) · [PostgreSQL](plugins/penka/skills/postgres-pro/SKILL.md) · [Redis](plugins/penka/skills/penka-redis-core/SKILL.md)

### <img src="docs/prism/i11.svg" width="35" alt=""> 软件安全

发布前审查角色权限、会话过期、密钥管理和依赖项。

[Access](plugins/penka/skills/penka-access-control-security/SKILL.md) · [Sessions](plugins/penka/skills/penka-session-guardian/SKILL.md) · [Review](plugins/penka/skills/penka-secure-code-review/SKILL.md)

### <img src="docs/prism/i12.svg" width="35" alt=""> 数据与自动化

核对 CSV 文件，识别表格中的重复标识符，用测试数据验证 n8n 工作流。

[Data Studio](plugins/penka/skills/penka-data-studio/SKILL.md) · [n8n](plugins/penka/skills/using-n8n-skills-official/SKILL.md) · [Automation](plugins/penka/skills/penka-automation-lab/SKILL.md)

### <img src="docs/prism/i13.svg" width="35" alt=""> 测试与发布

对比页面截图，执行回归测试，检查发布证据与回滚步骤。

[Visual QA](plugins/penka/skills/penka-visual-qa/SKILL.md) · [Inspector](plugins/penka/skills/penka-inspector/SKILL.md) · [Benchmark](plugins/penka/skills/penka-benchmark/SKILL.md)

**[🗂️ 浏览全部 286 项技能](docs/SKILLS.md)**

### 🎨 [本地设计](plugins/penka/skills/penka-local-design/scripts/README.md)

新增 16 个本地设计流程，涵盖需求整理、设计变量、多页原型、组件模板、静态快照和无声视频。使用 Python 3.10 以上版本，无需额外包或外部账号。编译组件仍需对应的开发环境。

<a name="live"></a>

## ⚡ 通过 WebSocket 和 SSE 实时协作

<img src="docs/prism/pulse.svg" width="100%" alt="WebSocket · 1,000 · p95 256.83 ms">

在两个浏览器配置中打开共享表格，分别在线和离线修改同一单元格，比较并选择要保留的值。还可以实时调整协作者权限。示例包含持久化队列、历史记录和独立的 Yjs 文本合并演示。

[运行示例](plugins/penka/skills/penka-realtime-engineering/lab/README.md) · [通信方式](plugins/penka/skills/penka-realtime-engineering/INTEGRATION.md) · [测试报告](plugins/penka/skills/penka-realtime-engineering/VALIDATION.md)

> **本地测试**<br>
> 同一台机器上的两个进程将一次更新送达 1000 个 WebSocket 连接。95% 的连接在 256.83 毫秒内收到更新。生产环境的吞吐量需要单独测试。

<a name="vitrin"></a>

<img src="docs/prism/s3.svg" width="100%" alt="">

## 🛍️ Vitrin · 多语言商店

对比首页主题并查看商品详情。选择页面顶部的语言即可切换截图。订单和付款均为模拟数据。

<a href="vitrin-zh-light.jpg"><img src="vitrin-zh-light.jpg" alt="Vitrin · 浅色主题" width="100%"></a>

<table><tr><td width="50%" align="center"><a href="vitrin-zh-dark.jpg"><img src="vitrin-zh-dark.jpg" alt="Vitrin · 深色主题" width="100%"></a><br><sub>深色主题</sub></td><td width="50%" align="center"><a href="vitrin-zh-product.jpg"><img src="vitrin-zh-product.jpg" alt="Vitrin · 商品详情与规格" width="100%"></a><br><sub>商品详情与规格</sub></td></tr></table>

<a name="examples"></a>

<img src="docs/prism/s4.svg" width="100%" alt="">

## 💬 可直接使用的提示词

请附上相关文件，说明项目限制和验收标准。

<details>
<summary><b>🎨 优化移动端</b></summary>

> 请在 360 像素宽度下检查商品页。保留品牌配色，让价格和购买按钮更醒目，避免超长商品名导致横向滚动。展示两种主题的效果。

</details>

<details>
<summary><b>🛒 修复购物车问题</b></summary>

> 快速连点两次会重复添加商品。请复现问题，追踪请求直至 API，并为重复点击和网络中断编写测试。

</details>

<details>
<summary><b>🔎 发布前检查</b></summary>

> 请仅使用键盘完成中文和英文注册流程。逐项说明问题的严重程度、复现步骤和修复建议，另列出无法执行的检查。

</details>

<a name="faq"></a>

## <img src="docs/prism/i5.svg" width="32" alt=""> 常见问题

<details>
<summary><b>Penka 包含 AI 模型吗？</b></summary>

模型、工具和权限由运行环境提供。Penka 包含指南、脚本和示例。运行前请检查代码。

</details>

<details>
<summary><b>不用 Codex 也能使用吗？</b></summary>

部分环境支持加载完整插件或单独的技能。请遵循相应环境的安装说明。Penka 暂未在 ChatGPT 公共插件商店上架。

</details>

<details>
<summary><b>使用是否免费？</b></summary>

目前可以免费使用。Penka 原创内容不允许修改或再分发。第三方组件保留各自的许可条款。

</details>

<a name="releases"></a>

## <img src="docs/prism/i6.svg" width="32" alt=""> 版本记录

<details>
<summary><b>10.8.0 · 10.7.0 · 10.6.1 · 10.6.0 · 10.5.0 · 10.4.0</b></summary>

### Penka 10.8.0

新增 16 个本地设计流程，涵盖需求整理、设计变量、多页原型、组件模板、静态快照和无声视频。使用 Python 3.10 以上版本，无需额外包或外部账号。编译组件仍需对应的开发环境。

### Penka 10.7.0

按屏幕宽度检测对齐、间距与内容裁切，支持按标识直接选择技能，并优先检查响应式布局。已在本地浏览器中验证两个书写方向的 36 个场景。

### Penka 10.6.1

浏览器测试现已兼容现有内容安全策略。

[Live Lab](plugins/penka/skills/penka-realtime-engineering/lab/README.md)

### Penka 10.6.0

新增实时协作实验室，支持离线编辑、冲突处理、在线状态、权限更新和历史回放。已完成一次更新向 1000 个本地连接的分发测试。

[Live Lab](plugins/penka/skills/penka-realtime-engineering/lab/README.md)

### Penka 10.5.0

六个模板均支持实时更新。新增面向应用和服务的 WebSocket 与 SSE 事件流，支持按序重放，并提供本地测试。

[Realtime](plugins/penka/skills/penka-realtime-engineering/INTEGRATION.md) · [Validation](plugins/penka/skills/penka-realtime-engineering/VALIDATION.md)

### Penka 10.4.0

去重路由、可选的指南字节预算、经确认的本地项目记录和发布检查。界面实验室支持八种样式的 CSS 变量导出。

[Validation](plugins/penka/skills/penka-benchmark/VALIDATION-10.4.md)

</details>

<details>
<summary><b>10.3.0 → 9.0.0</b></summary>

### Penka 10.3.0

已实测 Google 表格范围检查、ClamAV 官方签名及六个模板的本地 HTTPS 和数据恢复。AWS KMS 与 Power BI 仅完成模拟测试。

[Validation](plugins/penka/skills/penka-benchmark/VALIDATION-10.3.md)

### Penka 10.2.0

已测试 MySQL、MongoDB、Redis、Google 表格和 ClamAV。新增的 AWS KMS 与 Power BI 适配器使用模拟服务验证。请参阅本地模型比较与测试限制。

[Validation](plugins/penka/skills/penka-benchmark/VALIDATION.md)

### Penka 10.1.0

270 项技能 · 随机公开标识符、会话管理、密码哈希升级、可选管理员动态口令、通行密钥二次验证、聊天通知、PostgreSQL 元数据检查和本地密码学测试。升级前请备份示例数据库。旧会话将失效。部署前请单独审核本地示例。

[Security](plugins/penka/skills/penka-security/SKILL.md) · [PQC](plugins/penka/skills/penka-post-quantum/SKILL.md) · [Migration](plugins/penka/skills/penka-blueprint/assets/starter/README.md)

### Penka 10.0.0

255 项技能 · SQLite 健康检查、表关系图、备份验证和副本中的波斯语文本清理。包含五个来源的七份数据库指南、综合项目报告、六种界面风格和六个本地团队示例。请使用测试数据。在线服务和模型对比需要另行配置。

[Database Lab](plugins/penka/skills/penka-database/SKILL.md) · [Team demos](plugins/penka/skills/penka-blueprint/assets/starter/README.md)

### Penka 9.13.0

在独立的 Git 副本中测试修复、比较成对运行结果并检查发布条件。包含六个本地单用户模板、三种界面风格、截图对比、表格核对、n8n 工作流及编程示例。比较模型前需自行配置运行命令。

设计风格库 · 可以请 Penka 为标签栏应用透明混合液态玻璃，也可以先咨询设计建议。仅在你选定后应用。

[Liquid Glass · HTML](plugins/penka/skills/penka-design-collection/assets/clear-hybrid/Liquid-Glass-Day-Night.html) · [📖](plugins/penka/skills/penka-design-collection/assets/clear-hybrid/Liquid-Glass-Day-Night.md)

### 9.0.0 更新

全新 Penka 名称和图标、重命名的技能、203 项技能，以及 40 个公开波斯语字体文件。

</details>

### 📌 重要说明

技能是指导说明，不保证结果或独立访问所有工具。可用功能取决于环境。Vitrin 使用演示数据和模拟支付。公开包不包含 17 个再分发权限未明确的字体文件。

### 🤝 使用权与支持

Penka 原创内容可供使用，未授予修改或重新分发的许可。第三方组件遵循各自的许可证。支持邮箱：[parsa.nanakar@gmail.com](mailto:parsa.nanakar@gmail.com)。

</div>

---

<div align="center">

<a href="#top">↑ 返回顶部</a>　·　<a href="mailto:parsa.nanakar@gmail.com">支持</a>　·　<a href="https://github.com/SoPenka/Penka">GitHub</a>

</div>
