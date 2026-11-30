# Ferryyer

Open-source research pipelines, privacy-first automation tools, and modular [Agent Skills](https://agentskills.io) compatible with Claude Code, Codex, Cursor, Antigravity, Gemini CLI, and OpenCode.

## Open Source & Agent Skills · 开源项目与智能体技能索引

Install any project's Agent Skill directly with `npx skills add <repo>`:

| Project | Domain & Capability | Install Agent Skill |
| :--- | :--- | :--- |
| **[giwaxs-agent](https://github.com/Ferryyer/giwaxs-agent)** | Deterministic `pyFAI`/`SciPy`/`lmfit` + LangGraph 8-node multi-agent GIWAXS scattering & perovskite phase analysis pipeline<br>掠入射广角 X 射线散射（GIWAXS）确定性多智能体分析与钙钛矿相鉴定管线 | `npx skills add Ferryyer/giwaxs-agent` |
| **[battery-fast-charge-modeling](https://github.com/Ferryyer/battery-fast-charge-modeling)** | Reproducible Li-ion battery fast-charging SOH/EoL modeling, multi-objective Pareto protocol optimization & adversarial leakage audit<br>可复现锂离子电池快充寿命建模、Pareto 多目标寻优与结论对抗审计管线 | `npx skills add Ferryyer/battery-fast-charge-modeling` |
| **[PaperQuay](https://github.com/Ferryyer/PaperQuay)** | Local-first Electron + React + SQLite AI paper workspace fork with keyless MinerU PDF-to-Markdown parsing & PDF cover grid<br>支持免 Key MinerU 轻量 PDF 解析与封面网格的本地优先 AI 论文工作台 | `npx skills add Ferryyer/PaperQuay` |
| **[info-radar](https://github.com/Ferryyer/info-radar)** | Zero-paid-API, zero-dependency Python stdlib RSS/Atom/arXiv feed filter, SQLite deduplicator & Markdown briefing generator<br>零付费 API、纯 Python 标准库 RSS/Atom 信息雷达与每日 Markdown 简报 | `npx skills add Ferryyer/info-radar` |
| **[sjtu-calendar-sync](https://github.com/Ferryyer/sjtu-calendar-sync)** | Preview-first one-way SJTU (JAccount) schedule synchronization to iCloud / Apple Calendar / CalDAV<br>上海交通大学（JAccount）日程到 iCloud / CalDAV 的预览优先单向同步工具 | `npx skills add Ferryyer/sjtu-calendar-sync` |
| **[ees-stay-monitor-skill](https://github.com/Ferryyer/ees-stay-monitor-skill)** | Privacy-safe checker and quiet recurring monitor for official EU Entry/Exit System (EES) Schengen 90/180-day stay limits<br>欧盟 EES 官方申根停留期核查与静默变更监控 Skill | `npx skills add Ferryyer/ees-stay-monitor-skill` |
| **[gpu-queue](https://github.com/Ferryyer/gpu-queue)** | Inspire Queue: personal SSH-backed GPU task queue, web console, macOS widget & ServerBox unified desktop workbench<br>Inspire Queue：个人 GPU 任务队列、网页任务台与 Mac 统一工作台 | `npx skills add Ferryyer/gpu-queue` |

---

## Inspire Queue · 统一桌面应用

**[下载最新 Mac 版本与 SHA-256 校验和](https://github.com/Ferryyer/gpu-queue/releases/latest)** · [源码仓库](https://github.com/Ferryyer/gpu-queue)

适用 Apple Silicon、macOS 13+。下载 DMG，退出旧应用后拖入 Applications；SSH 配置与钥匙串保持原有设置。旧桌面小组件的安装与更新入口见下方。

## GPU 任务台 · macOS 桌面小组件

**[独立项目 · 源码与文档](https://github.com/Ferryyer/gpu-queue)**

在桌面查看自己的 GPU 任务概况；打开网页可查看队列和步骤进度、调整顺序、开始或停止任务。

**[⬇ 下载 macOS 桌面小组件（ZIP）](https://raw.githubusercontent.com/Ferryyer/gpu-queue/main/downloads/GPU-Queue-Widget-1.1.3-macOS.zip)**

1. 在 Mac 上下载并解压整个文件夹，双击 **安装桌面小组件.command**。
2. 按提示选择已有的个人 SSH 配置；需要登录时，点击面板的“完成登录”。
3. 安装后会创建桌面入口，之后每次登录 Mac 都会自动打开并尝试连接服务器。

已安装小组件，只想开启自启动：双击新版包中的 **开启开机自启动.command**。关闭自启动则双击 **关闭开机自启动.command**。

小组件用于连接本人的服务器，需要已有的 SSH 访问权限。任务数据留在服务器；安装包不包含密码、私钥或任务记录。GPU 任务仍需在网页点击“开始”，关闭小组件不会停止已经运行的任务。

### 软件更新

当前版本：**1.1.3**。本版改善小组件字体与系统深色模式下的控件显示一致性。

网页排版修复已在独立仓库更新；桌面插件升级不会更新服务器网页，网页服务需同步新版源码。

- 面板新增 **检查更新**，打开更新窗口后可查看新版说明、点击 **下载并安装**。
- 启动时及每隔 6 小时检查 GitHub，有新版时显示提示；安装由你点击决定。
- 升级保留 SSH 配置、窗口位置和自启动选择，服务器任务继续运行。
- 旧更新器如提示“安装包文件路径无效”，请退出面板及更新窗口，下载新版 ZIP、完整解压后双击安装器覆盖安装一次。

更新状态、文件校验、安装失败回退、自启动及连接逻辑检查通过；Mac 原生窗口和完整升级过程尚未在实机验证。

旧插件的更新信息和历史安装包继续保留在此主页仓库，兼容已安装版本；完整源码、测试及新版下载现已集中到独立项目。
