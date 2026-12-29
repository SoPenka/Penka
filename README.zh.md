<a name="top"></a>
<div align="center">

[🇬🇧 English](README.en.md) · [🇮🇷 فارسی](README.fa.md) · [🇸🇦 العربية](README.ar.md) · [🇷🇺 Русский](README.ru.md) · **🇨🇳 中文**

<br>
<img src="penka-logo.png" width="116" alt="Penka">

<h1>Penka</h1>
<p dir="ltr"><strong>从第一个界面到最后一次回归测试</strong></p>

<img alt="Version 10.6.1" src="https://img.shields.io/badge/version-10.6.1-7558F5?style=for-the-badge">
<img alt="270 skills" src="https://img.shields.io/badge/skills-270-00A9A5?style=for-the-badge">
<img alt="40 个波斯文字体文件" src="https://img.shields.io/badge/%E4%B8%AA%E6%B3%A2%E6%96%AF%E6%96%87%E5%AD%97%E4%BD%93%E6%96%87%E4%BB%B6-40-C85584?style=for-the-badge">

[**⬇️ 下载 10.6.1 版本**](https://github.com/SoPenka/Penka/raw/refs/heads/main/Penka-10.6.1-Public.zip)　·　**目前免费**

[🧩 功能一览](#skills)　 [🛍️ 项目展示](#vitrin)　 [💬 提示词示例](#examples)　 [🚀 快速上手](#start)

</div>

---

<div dir="ltr">

Penka 为 AI 助手提供 270 项专业技能，每项技能都围绕一项具体任务展开。例如，改进结账页面时，可以先梳理购买流程，再优化手机上的表单，最后为支付失败的场景编写测试。

<a name="vitrin"></a>

## 🛍️ 项目展示 · Vitrin 网上商店

<a href="vitrin-zh-light.jpg"><img src="vitrin-zh-light.jpg" width="100%" alt="浅色模式首页"></a>

<table dir="ltr">
<tr><td width="50%" align="center"><a href="vitrin-zh-dark.jpg"><img src="vitrin-zh-dark.jpg" width="100%" alt="深色模式首页"></a><br><b>深色模式首页</b></td><td width="50%" align="center"><a href="vitrin-zh-product.jpg"><img src="vitrin-zh-product.jpg" width="100%" alt="商品详情"></a><br><b>商品详情</b></td></tr>
</table>

对比两种主题下的商品卡片，再查看详情页如何安排商品说明、技术规格和购买选项。点击顶部的国旗即可查看相同页面的其他语言版本。商品、订单和支付均为模拟演示。

<a name="skills"></a>

## 🧩 功能一览

| 工作领域 | 可以请 Penka 做什么 |
| :--- | :--- |
| 🎨 **界面设计** | 安排商品价格、颜色选项和购买按钮的位置，并设计加载中和缺货时的页面状态。 |
| 🧩 **前端开发** | 将设计稿拆分为可复用的 React 组件，用 CSS 变量统一间距和颜色，并适配用户减少动态效果的偏好。 |
| 🌐 **多语言适配** | 检查中英文、数字和商品编号混排时的换行，切换到从右向左的语言时检查箭头方向和表单对齐方式。 |
| ⚙️ **后端与数据** | 为下单 API 提供请求和响应示例，列出校验错误，并设计订单与订单明细之间的关联。 |
| 🔌 **WordPress** | 审查不同角色的权限，检查插件改动是否会意外影响其他用户的账户。 |
| 🧪 **测试与调试** | 复现问题并定位代码中的原因，编写修复前失败、修复后通过的回归测试。 |
| 📦 **版本发布** | 汇总改动，检查依赖项，整理部署流程和回滚步骤。 |

<a name="examples"></a>

## 💬 提示词示例

请附上相关文件，说明项目限制和验收标准。

<details open>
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

<a name="start"></a>

## 🚀 快速上手

### 使用 Codex CLI 从 GitHub 安装

请先安装 Git 和支持 `codex plugin marketplace` 的 Codex CLI。在终端运行以下命令，无需解压 ZIP 文件。

<div dir="ltr">

```sh
codex plugin marketplace add SoPenka/Penka --ref main --json
codex plugin add parsa-dev-studio@penka-public --json
codex plugin list --json
```

</div>

在 `installed` 列表中确认 `parsa-dev-studio@penka-public` 的版本为 `10.6.1`，且状态为 `enabled: true`。插件显示名称为 Penka。

**刷新插件市场并从更新后的目录重新安装**

<div dir="ltr">

```sh
codex plugin marketplace upgrade penka-public --json
codex plugin add parsa-dev-studio@penka-public --json
codex plugin list --json
```

</div>

### 其他兼容环境可手动下载 ZIP

[**⬇️ 下载 10.6.1 版本**](https://github.com/SoPenka/Penka/raw/refs/heads/main/Penka-10.6.1-Public.zip)

1. 下载并解压压缩包。
2. 使用支持加载技能的兼容环境并遵循其说明。
3. 描述项目、限制和目标，在支持时选择相关技能。
4. 部署前审查修改并运行项目测试。

> ℹ️ 下载 ZIP。安装方式取决于 AI 环境是否支持该插件包或技能。公开版本尚未提交至 ChatGPT 插件目录，也未获得审核批准。

---

<details>
<summary><b>📋 版本与许可</b></summary>

### 🆕 Penka 10.6.1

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

### 🆕 9.0.0 更新

全新 Penka 名称和图标、重命名的技能、203 项技能，以及 40 个公开波斯语字体文件。

### 📌 重要说明

技能是指导说明，不保证结果或独立访问所有工具。可用功能取决于环境。Vitrin 使用演示数据和模拟支付。公开包不包含 17 个再分发权限未明确的字体文件。

### 🤝 使用权与支持

Penka 原创内容可供使用，未授予修改或重新分发的许可。第三方组件遵循各自的许可证。支持邮箱：[parsa.nanakar@gmail.com](mailto:parsa.nanakar@gmail.com)。

</details>

</div>

<p align="center"><a href="#top">↑ 返回顶部</a></p>
