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

## Projects & Agent Skills · 项目与技能

[**项目与技能**](https://ferryyer.github.io/#index) · [**工具下载**](https://ferryyer.github.io/#downloads) · [Projects & skills](https://ferryyer.github.io/#index/en) · [Downloads & demos](https://ferryyer.github.io/#downloads/en) · [Home](https://ferryyer.github.io)

**Try two statistics lessons · 免登录体验复习页**<br>
[**在线试学 · Chinese preview**](https://ferryyer.github.io/demos/sjtu-canvas-review/v1.2.0/) · [Demo ZIP · v1.2.0](https://github.com/Ferryyer/sjtu-canvas-review/releases/download/v1.2.0/review-demo-1.2.0.zip) · [SHA256SUMS](https://github.com/Ferryyer/sjtu-canvas-review/releases/download/v1.2.0/SHA256SUMS)<br>
Explore weighted means and medians with six practice questions. Print a worksheet with an optional answer key. For offline use, unzip and open `review-demo/index.html`. No account or Python needed.<br>
用虚构数据练习加权平均数和中位数，共六道自测题。打印时可勾选「附自测答案」。离线版解压后打开 `review-demo/index.html`，无需登录或安装 Python。

Use the project index to copy [Agent Skill](https://agentskills.io) commands. On the downloads page, **Check file** compares a package against the SHA-256 checksum for the displayed version. The file stays on your device.<br>
项目目录可复制技能安装命令。在下载页选择 **核验文件**，浏览器会比对所列版本的 SHA-256，文件不会上传。

<details>
<summary>Five more offline examples · 再试五个离线示例</summary>

Install the wheel and dependencies for the battery and QR demos. For the three ZIPs, unzip and run from the extracted project directory. The calendar and clock examples need IANA time zone data.<br>
电池模型与二维码示例需先安装 wheel 和依赖。另三个示例请解压 ZIP 后在项目目录运行，日历和时钟示例需要 IANA 时区数据。

- [battery-fast-charge-modeling](https://github.com/Ferryyer/battery-fast-charge-modeling) · Preview synthetic training splits / 预览合成训练分组<br>`battery-model --demo --check-input`
- [info-radar](https://github.com/Ferryyer/info-radar) · Preview a sample subscription list / 离线预览示例订阅<br>`python3 radar.py --import-opml examples/subscriptions.opml`
- [sjtu-calendar-sync](https://github.com/Ferryyer/sjtu-calendar-sync) · See multi-day events without signing in / 免登录预览跨日活动<br>`python3 scripts/sjtu_calendar_sync.py --demo`
- [ees-stay-monitor-skill](https://github.com/Ferryyer/ees-stay-monitor-skill) · Compare simulated clock times / 只比较模拟时间，不连接门户<br>`python3 -I -B scripts/check_window.py --demo`
- [qrwatch](https://github.com/Ferryyer/qrwatch) · Test repeat detection without screen capture or mail / 不截屏、不发邮件，体验重复检测<br>`python -m qrwatch --demo`

</details>

Projects marked **NC** use the PolyForm Noncommercial 1.0.0 license. 点击表中的 **NC** 查看各项目的非商用许可原文。

| Project | What it does | Tools & downloads |
| :--- | :--- | :--- |
| [**giwaxs-agent**](https://github.com/Ferryyer/giwaxs-agent) | Integrate calibrated GIWAXS frames, fit Bragg peaks and review orientation and phase candidates<br>用配套校准处理 GIWAXS 图像，拟合衍射峰并复核取向与候选物相 | `Python 3.11–3.13` · `pyFAI` · `SciPy` · `LangGraph`<br>[Wheel ↗](https://github.com/Ferryyer/giwaxs-agent/releases/latest)<br>[NC](https://github.com/Ferryyer/giwaxs-agent/blob/main/LICENSE) |
| [**battery-fast-charge-modeling**](https://github.com/Ferryyer/battery-fast-charge-modeling) | Preview cell splits, compare SOH models and audit lifetime estimates with a chosen observation window<br>预览训练和测试分组，比较 SOH 模型，自选观测窗口审计寿命估计 | `Python 3.10+` · `NumPy` · `SciPy`<br>[Wheel ↗](https://github.com/Ferryyer/battery-fast-charge-modeling/releases/latest)<br>[NC](https://github.com/Ferryyer/battery-fast-charge-modeling/blob/main/LICENSE) |
| [**multica-pr-autopilot**](https://github.com/Ferryyer/multica-pr-autopilot) | Deterministic PR delivery, `bwrap` read-only AI code review sandbox, batch `merge-tree` & Feishu CAS bridge<br>确定性 PR 交付、只读审查沙箱、批量合流与飞书交互审批引擎 | `Python` · `Git` · `bubblewrap` · `SQLite` |
| [**PaperQuay**](https://github.com/Ferryyer/PaperQuay) | Manage a local paper library and check PDFs before sending them to MinerU in this fork<br>在此分支管理本地论文库，上传至 MinerU 前检查 PDF 页数与大小 | `Electron` · `React` · `SQLite` |
| [**gpu-queue**](https://github.com/Ferryyer/gpu-queue) | Review SSH-backed GPU jobs in the web console or macOS workbench and start them explicitly<br>通过网页任务台或 Mac 工作台查看 SSH 队列，手动确认任务启动 | `Flutter` · `Python` · `SSH`<br>[Mac DMG ↗](https://github.com/Ferryyer/gpu-queue/releases/latest) |
| [**info-radar**](https://github.com/Ferryyer/info-radar) | Preview OPML imports, save RSS and Atom digests and search saved articles offline<br>预览 OPML 订阅，生成 RSS、Atom 和 arXiv 简报，离线检索已保存的文章 | `Python 3.10+` · `SQLite`<br>[ZIP ↗](https://github.com/Ferryyer/info-radar/releases/latest)<br>[NC](https://github.com/Ferryyer/info-radar/blob/main/LICENSE) |
| [**macos-cleaner**](https://github.com/Ferryyer/macos-cleaner) | Read-only macOS APFS disk diagnostics, copy-on-write clone accounting & mechanically gated cleanup<br>macOS 磁盘空间只读审计、APFS 克隆核算与门控清理校验 | `Python stdlib` · `APFS` · `macOS` |
| [**session-reader**](https://github.com/Ferryyer/session-reader) | Export individual Codex versions, Claude Code sessions and Paseo records to Markdown and JSONL<br>按版本导出 Codex 会话，或将 Claude Code 和 Paseo 记录转为可溯源的 Markdown 和 JSONL | `JSONL · Python 3.9+`<br>`Zstd · Python 3.14+`<br>[Wheel ↗](https://github.com/Ferryyer/session-reader/releases/latest) |
| [**antigravity-auto-title**](https://github.com/Ferryyer/antigravity-auto-title) | Standalone Paseo plugin & zero-dependency session title generator with manual-rename protection<br>支持手动改名保护的会话自动命名插件与生成器 | `TypeScript` · `Node.js` · `Python` |
| [**sjtu-canvas-review**](https://github.com/Ferryyer/sjtu-canvas-review) | Turn SJTU Canvas slides and subtitles into notes and printable lessons with offline math<br>从课件和字幕制作交互讲义，支持离线公式排版和打印自测 | `Python 3.12+` · `KaTeX`<br>[Wheel + ZIP ↗](https://github.com/Ferryyer/sjtu-canvas-review/releases/latest)<br>[Canvas 技能](https://github.com/Ferryyer/sjtu-canvas-review/tree/main/skills/sjtu-canvas-review) · [HTML 技能](https://github.com/Ferryyer/sjtu-canvas-review/tree/main/skills/sjtu-canvas-review-html) |
| [**sjtu-calendar-sync**](https://github.com/Ferryyer/sjtu-calendar-sync) | Preview multi-day events offline and sync SJTU schedules one way to iCloud or CalDAV<br>离线体验跨日活动预览，登录后将交大日程单向同步至 iCloud 或 CalDAV | `Python 3.11+` · `CalDAV`<br>[ZIP ↗](https://github.com/Ferryyer/sjtu-calendar-sync/releases/latest)<br>[NC](https://github.com/Ferryyer/sjtu-calendar-sync/blob/main/LICENSE) |
| [**ees-stay-monitor-skill**](https://github.com/Ferryyer/ees-stay-monitor-skill) | Guide a stay check on the official EU EES portal with optional status alerts<br>通过欧盟 EES 官方页面核对申根停留期，按需提示状态变化 | `Agent Skill` · `Python 3.9+`<br>[ZIP ↗](https://github.com/Ferryyer/ees-stay-monitor-skill/releases/latest) |
| [**qrwatch**](https://github.com/Ferryyer/qrwatch) | Preview QR detections on Windows and optionally send email alerts for new codes<br>在 Windows 桌面预览二维码检测结果，按摘要去重，可选邮件提醒 | `Python 3.11+` · `OpenCV` · `mss`<br>[Wheel ↗](https://github.com/Ferryyer/qrwatch/releases/latest) |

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

适用 Apple Silicon、macOS 13+。当前 DMG 未经 Apple 公证。请先核对同版校验和，退出旧应用后拖入 Applications。原有 SSH 配置与钥匙串保持不变。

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

小组件自动更新入口仍提供 **1.1.3**。若 1.1.2 更新器提示“安装包文件清单不符”，请查看
[1.1.4 手动修复步骤](https://github.com/Ferryyer/gpu-queue/blob/main/docs/widget-update-1.1.4.md)。
[小组件 ZIP 校验和](https://github.com/Ferryyer/gpu-queue/blob/main/downloads/SHA256SUMS)与上方 Mac 主程序的 DMG 校验和分开提供。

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
