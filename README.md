<div align="center">

<a href="https://ferryyer.github.io">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Ferryyer/Ferryyer/main/assets/hero-dark.svg"/>
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Ferryyer/Ferryyer/main/assets/hero-light.svg"/>
    <img alt="Ferryyer — 愿你岁岁年年，奔走在你的热爱中。" src="https://raw.githubusercontent.com/Ferryyer/Ferryyer/main/assets/hero-light.svg" width="100%"/>
  </picture>
</a>

</div>

<br/>

## Open Source & Agent Skills

Install any project's [Agent Skill](https://agentskills.io) with `npx skills add Ferryyer/<repo>` · Interactive stage at [**ferryyer.github.io ↗**](https://ferryyer.github.io)

| Project | What it does | Stack |
| :--- | :--- | :--- |
| [**giwaxs-agent**](https://github.com/Ferryyer/giwaxs-agent) | Deterministic 8-node multi-agent GIWAXS scattering, crystal orientation & perovskite phase analysis<br>掠入射广角 X 射线散射多智能体分析与钙钛矿相鉴定管线 | `Python` · `pyFAI` · `SciPy` · `lmfit` · `LangGraph` |
| [**battery-fast-charge-modeling**](https://github.com/Ferryyer/battery-fast-charge-modeling) | Reproducible Li-ion fast-charging SOH/EoL degradation modeling, Pareto optimization & leakage audit<br>可复现锂电池快充寿命建模、Pareto 寻优与结论对抗审计 | `Python` · `scikit-learn` · `Pareto` |
| [**multica-pr-autopilot**](https://github.com/Ferryyer/multica-pr-autopilot) | Deterministic PR delivery, `bwrap` read-only AI code review sandbox, batch `merge-tree` & Feishu CAS bridge<br>确定性 PR 交付、只读审查沙箱、批量合流与飞书交互审批引擎 | `Python` · `Git` · `bubblewrap` · `SQLite` |
| [**PaperQuay**](https://github.com/Ferryyer/PaperQuay) | Local-first AI paper workspace with keyless MinerU PDF→Markdown, cover grid, Zotero & local RAG<br>支持免 Key MinerU 轻量解析与封面网格的本地 AI 论文工作台 | `Electron` · `React` · `TypeScript` · `SQLite` |
| [**gpu-queue**](https://github.com/Ferryyer/gpu-queue) | Inspire Queue: SSH-backed GPU task queue, web console, macOS widget & unified workbench<br>个人 SSH GPU 任务队列、网页任务台与 Mac 统一工作台 | `Dart` · `Flutter` · `Python` · `SSH` |
| [**info-radar**](https://github.com/Ferryyer/info-radar) | Zero-paid-API, zero-dependency Python stdlib RSS/Atom/arXiv radar with SQLite dedup & daily briefings<br>零付费 API 纯标准库信息雷达与每日 Markdown 简报 | `Python stdlib` · `SQLite` |
| [**macos-cleaner**](https://github.com/Ferryyer/macos-cleaner) | Read-only macOS APFS disk diagnostics, copy-on-write clone accounting & mechanically gated cleanup<br>macOS 磁盘空间只读审计、APFS 克隆核算与门控清理校验 | `Python stdlib` · `APFS` · `macOS` |
| [**session-reader**](https://github.com/Ferryyer/session-reader) | Read-only local transcript discovery, snapshot-bounded JSONL export & traceable Markdown rendering<br>本地智能体会话只读提取与溯源 Markdown 渲染工具 | `Python stdlib` · `SQLite` · `CLI` |
| [**antigravity-auto-title**](https://github.com/Ferryyer/antigravity-auto-title) | Standalone Paseo plugin & zero-dependency session title generator with manual-rename protection<br>支持手动改名保护的会话自动命名插件与生成器 | `TypeScript` · `Node.js` · `Python` |
| [**sjtu-calendar-sync**](https://github.com/Ferryyer/sjtu-calendar-sync) | Preview-first one-way campus schedule sync to iCloud / Apple Calendar / CalDAV<br>预览优先的日程单向 CalDAV / iCloud 同步工具 | `Python` · `CalDAV` |
| [**ees-stay-monitor-skill**](https://github.com/Ferryyer/ees-stay-monitor-skill) | Privacy-safe checker & quiet recurring monitor for official EU EES Schengen 90/180-day stay limits<br>隐私安全的欧盟 EES 申根停留期核查与静默监控 | `Agent Skill` |
| [**qrwatch**](https://github.com/Ferryyer/qrwatch) | Privacy-safe desktop QR-code watcher with dry-run defaults, SHA-256 dedup & SMTP alerts<br>默认 Dry-Run、SHA-256 去重的隐私安全桌面二维码巡检 | `Python` · `OpenCV` · `mss` |

---

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Ferryyer/Ferryyer/output/github-contribution-grid-snake-dark.svg"/>
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Ferryyer/Ferryyer/output/github-contribution-grid-snake.svg"/>
  <img alt="contribution-snake" src="https://raw.githubusercontent.com/Ferryyer/Ferryyer/output/github-contribution-grid-snake.svg"/>
</picture>

</div>

---

## Inspire Queue · 统一桌面应用

**[下载最新 Mac 版本与 SHA-256 校验和](https://github.com/Ferryyer/gpu-queue/releases/latest)** · [源码仓库](https://github.com/Ferryyer/gpu-queue)

适用 Apple Silicon、macOS 13+。下载 DMG，退出旧应用后拖入 Applications；SSH 配置与钥匙串保持原有设置。

<details>
<summary><b>GPU 任务台 · macOS 桌面小组件（旧版安装与更新）</b></summary>

<br>

**[独立项目 · 源码与文档](https://github.com/Ferryyer/gpu-queue)**

在桌面查看自己的 GPU 任务概况；打开网页可查看队列和步骤进度、调整顺序、开始或停止任务。

**[⬇ 下载 macOS 桌面小组件（ZIP）](https://raw.githubusercontent.com/Ferryyer/gpu-queue/main/downloads/GPU-Queue-Widget-1.1.3-macOS.zip)**

1. 在 Mac 上下载并解压整个文件夹，双击 **安装桌面小组件.command**。
2. 按提示选择已有的个人 SSH 配置；需要登录时，点击面板的“完成登录”。
3. 安装后会创建桌面入口，之后每次登录 Mac 都会自动打开并尝试连接服务器。

已安装小组件，只想开启自启动：双击新版包中的 **开启开机自启动.command**。关闭自启动则双击 **关闭开机自启动.command**。

小组件用于连接本人的服务器，需要已有的 SSH 访问权限。任务数据留在服务器；安装包不包含密码、私钥或任务记录。GPU 任务仍需在网页点击“开始”，关闭小组件不会停止已经运行的任务。

#### 软件更新

当前版本：**1.1.3**。本版改善小组件字体与系统深色模式下的控件显示一致性。

网页排版修复已在独立仓库更新；桌面插件升级不会更新服务器网页，网页服务需同步新版源码。

- 面板新增 **检查更新**，打开更新窗口后可查看新版说明、点击 **下载并安装**。
- 启动时及每隔 6 小时检查 GitHub，有新版时显示提示；安装由你点击决定。
- 升级保留 SSH 配置、窗口位置和自启动选择，服务器任务继续运行。
- 旧更新器如提示“安装包文件路径无效”，请退出面板及更新窗口，下载新版 ZIP、完整解压后双击安装器覆盖安装一次。

更新状态、文件校验、安装失败回退、自启动及连接逻辑检查通过；Mac 原生窗口和完整升级过程尚未在实机验证。

旧插件的更新信息和历史安装包继续保留在此主页仓库，兼容已安装版本；完整源码、测试及新版下载现已集中到独立项目。

</details>

<br/>

<div align="center">

<a href="https://ferryyer.github.io">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Ferryyer/Ferryyer/main/assets/footer-dark.svg"/>
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Ferryyer/Ferryyer/main/assets/footer-light.svg"/>
    <img alt="愿你岁岁年年奔走在你的热爱中" src="https://raw.githubusercontent.com/Ferryyer/Ferryyer/main/assets/footer-light.svg" width="100%"/>
  </picture>
</a>

</div>
