<p align="center">
  <img src="assets/quantx-bridge-wordmark.png" alt="QuantX Bridge" width="360" />
</p>

<h1 align="center">QuantX Bridge (QB)</h1>

<p align="center">
  <strong>外部 Python 与 AI 编程助手（Cursor / Claude Code / Codex）直连大 QMT 的桌面桥接客户端 —— 只加一行代码，零进程注入，沿用原版 <code>xtquant</code> 写法</strong>
</p>

<p align="center">
  <a href="https://quantx.asia/products/quantx-bridge/"><img src="https://img.shields.io/badge/前往官网下载与试用-v1.2.15-2563EB?style=for-the-badge" alt="Official Website v1.2.15" /></a>
  <a href="https://quantx.asia/docs/qb/"><img src="https://img.shields.io/badge/三平台在线文档-QMT_%7C_QB_%7C_PTrade-059669?style=for-the-badge" alt="Docs" /></a>
  <a href="https://quantx.asia/learn/"><img src="https://img.shields.io/badge/免费量化学习路线-quantx.asia-0F172A?style=for-the-badge" alt="Learn" /></a>
  <a href="README_EN.md"><img src="https://img.shields.io/badge/English-README-475569?style=for-the-badge" alt="English README" /></a>
</p>

<p align="center">
  <a href="https://quantx.asia/products/quantx-bridge/">官网产品页与下载</a> ·
  <a href="https://quantx.asia/docs/">全量在线文档（550+ 篇）</a> ·
  <a href="https://quantx.asia/learn/">量化学习路线</a> ·
  <a href="docs/comparison.md">方案横向对比</a> ·
  <a href="docs/ai-agent-prompt.md">AI 助手接入提示词</a> ·
  <a href="docs/api-compatibility.md">接口适配清单</a> ·
  <a href="docs/faq.md">常见问题 FAQ</a>
</p>

---

**QuantX Bridge（简称 QB）** 是专为 A 股量化研究者与策略开发者打造的 **大 QMT 外部 Python 桌面桥接软件**。它让你在 VS Code、PyCharm、Cursor、Jupyter 或 AI 编程工作流（Claude Code / Codex）中，直接用标准的 `xtquant`（`xtdata`、`XtQuantTrader`、`StockAccount`、`xtconstant`）接口调用本机已登录的大 QMT 终端执行行情读取、账户查询、委托下单与回报推送。

你在原有策略脚本最顶部只需加入一行 `import quantx_bigqmt.auto`，**原有 `from xtquant import ...` 代码一行不用改写**；全程采用本机加密命名管道通信，**不注入券商进程、不接触交易密码**，实际行情与交易执行均由你本机的大 QMT 终端完成。

> **仓库说明**：本仓库为 QuantX Bridge 官方发布页、方案对比文档、完整接口适配清单、AI 接入提示词、排障问题库与可运行示例仓库（文档与 `examples/` 脚本采用 MIT 协议）。QuantX Bridge 桌面客户端本体为闭源商业软件，提供 **7 天免费完整测试**（不自动续费，7 天内可全额退款）。

## 30 秒官方宣传片

[![点击播放 QuantX Bridge 官方宣传片](assets/qb-promo-cover.jpg)](https://quantx.asia/assets/media/qb-promo-2026.mp4)

> 演示内容：09:30 开盘前由 AI 编程助手（Codex / Claude Code / Cursor）通过 QuantX Bridge 连接本机大 QMT，执行外部 Python ETF 网格策略并实时接收成交回报。  
> 播放入口：[在线播放 MP4（7.4 MB）](https://quantx.asia/assets/media/qb-promo-2026.mp4) · [仓库内视频文件（`assets/qb-promo-2026.mp4`）](assets/qb-promo-2026.mp4) · [官网产品页观看](https://quantx.asia/products/quantx-bridge/)

## 一眼看懂：QuantX Bridge 相比其他大 QMT 外部接入方案的核心优势

如果你正在对比不同的 **大 QMT 外部 Python 接入方案**（例如手工改包名的脚本桥接、依赖进程注入的自动化工具，或继续停留在 QMT 内置编辑器），下表列出关键工程维度的真实差异（详见 [完整方案横向对比](docs/comparison.md)）：

| 对比维度 | **QuantX Bridge (QB v1.2.15)** | 需改包名 / 依赖进程注入的开源桥接方案 | QMT 内置 Python 编辑器 |
| --- | --- | --- | --- |
| **策略代码改造成本** | **极低（顶部加 1 行 `import quantx_bigqmt.auto`）**，原有 `xtquant` 导入一行不改 | 需批量修改 `from xtquant` 导入路径，部分接口需改写包装调用 | 需按内置 `ContextInfo` / `passorder` 回调重构成单文件 |
| **安全性与进程边界** | **零进程注入、不 Hook 界面、不存交易密码**，本机加密命名管道通信，启停完全可控 | 部分方案依赖进程注入（如 Frida）填密码或接管界面，存在稳定性与风控隐患 | 原生运行，但无法直接对接外部 IDE 与现代依赖生态 |
| **断线重连回报完整性** | **支持自动补发断线期间回报**（每频道最高 2000 条 / 4 MB），超限明确提示 `SDK_RECEIPT_GAP` | 常见方案断线重连后**不补发**断线期间委托/成交回报，易漏单 | 终端内直接回调 |
| **通道延迟与防阻塞** | **委托优先于查询排队**；定时器模式实测本机 Ping 约 **5 ms** | 单线程/混排队列在大行情查询时易拖慢委托响应 | 单回调内重计算或大下载易卡住主循环 |
| **1 分钟 K 线实测吞吐** | 同内核（Runtime 1.2.18）实测热态扫沪深 300（72,300 根 1m K 线）**1.78 s**（168.7 股/秒），10 轮压测 **0 断连** | 视实现而定，通常缺少批量实测基线与防拆批落库方案 | 依赖内置单线程拉取，缺少外部 SQLite/AI 工程栈 |
| **安装、升级与自检体验** | **独立 Windows 桌面客户端**、一键自动创建 Python 环境、分项自检、常规升级 **QMT 策略零重贴** | 需手工维护批处理/源码目录/Python 依赖与端口配置 | 无需外接，但调试、版本管理与多包协作体验弱 |
| **外部 IDE 与 AI 编程** | **原生支持 VS Code / PyCharm / Cursor / Codex / Claude Code**，附官方 [AI 接入提示词](docs/ai-agent-prompt.md) | 需自行配置解释器与环境变量 | 不支持外部现代 IDE 与 AI 编程代理直接调试 |
| **接口边界与售后兜底** | **透明披露全部 92 项支持函数与暂不支持项**；7 天免费试用 + 1 对 1 报错排查 | 社区自维护，版本变动或环境报错需自行读源码排障 | 官方维护内置接口 |

### 什么情况优先选 QuantX Bridge？

- **想保留现成 `xtquant` 策略写法，不想逐文件改包名**：加一行 `import quantx_bigqmt.auto` 即可跑通常用股票行情与交易。
- **看重账户安全与工程稳定性，拒绝进程注入**：不注入券商进程、不托管密码，且具备断线补发回报与明确缺口告警。
- **习惯用 Cursor / VS Code / PyCharm + AI 写量化策略**：直接用 Python 3.8–3.12 与完整第三方库生态（PyTorch、LightGBM、SQLite、FastAPI 等）连接本机大 QMT，配合官方 [AI 接入提示词](docs/ai-agent-prompt.md) 一键接通。
- **希望有人持续维护与排障，不想把时间耗在折腾底层胶水代码上**：官方安装包直装即用，免费测 7 天，跑通再决定。

> **明确不适合的场景（如实告知）**：如果你的策略强依赖**期货/期权合约交易、千档全速盘口、银证转账、智能算法单或两融专项明细查询**，QB `v1.2.15` 当前暂不支持这些类别，建议先核对 [接口适配清单](docs/api-compatibility.md) 再决定。

## 原生支持 AI 编程（Cursor / Claude Code / Codex / WorkBuddy）

QuantX Bridge 客户端内置 **「本地与 AI」** 专属面板，并随安装包提供 **[官方 AI 助手接入提示词](docs/ai-agent-prompt.md)**，让你直接用自然语言指挥 AI 写策略、跑行情、查持仓与模拟联调：

1. **自动定位独立环境**：AI 通过提示词自动读取 QB 独立 Python 解释器路径与数据目录，不污染系统 Python，也不用手工配环境变量。
2. **一行代码无缝接管**：AI 生成的标准 `xtquant` 策略，只需在入口文件顶部加上 `import quantx_bigqmt.auto` 即可直连本机大 QMT 运行。
3. **内置 7 条 AI 交易安全铁律**：提示词默认约束 AI——下单前必须先向用户汇报标的/方向/数量/价格并获得明确确认、默认只在模拟账户验证、遇到 `-1` 绝不盲目重发、不得触碰授权码与交易密码。
4. **配套 550+ 篇「复制给 AI」中文文档**：官网 [quantx.asia/docs/](https://quantx.asia/docs/) 的 QMT / QB / PTrade 接口页均支持纯文本 Markdown 与一键复制给 AI，大幅降低 AI 写错接口参数的幻觉率。

## 客户端界面一览

| 首页运行监控 | 引导式配置页 | 外部 Python 与 AI 接入 |
| :---: | :---: | :---: |
| <img src="assets/screenshots/overview.png" alt="QuantX Bridge 首页" width="100%" /> | <img src="assets/screenshots/config.png" alt="QuantX Bridge 配置页" width="100%" /> | <img src="assets/screenshots/strategies.png" alt="QuantX Bridge 本地与 AI 接入" width="100%" /> |

## 安装与快速开始

运行环境要求：**Windows 10 / 11（64 位）**、已登录的**大 QMT 客户端**、**Python 3.8 – 3.12**（支持 QB 自动创建独立环境或指定已有环境）。

### 1. 下载官方安装包（v1.2.15）

- **官网下载与版本详情（推荐，含演示视频与在线文档）**：[https://quantx.asia/products/quantx-bridge/](https://quantx.asia/products/quantx-bridge/)
- **安装包固定直链（始终指向最新稳定版）**：[QuantXBridge.zip](https://license.quantx.asia/qb/QuantXBridge.zip)
- **当前版本**：`v1.2.15`（内置 QMT Runtime `1.2.18`，2026-12-28 发布）
- **文件大小**：`133,762,107` bytes（约 127.6 MB）
- **SHA-256**：`4bf9ca8bcbea9ee28ecf08eec1550e4748ff52afb76c7a95c3c06a7e1f0e0a3c`

> 提示：安装与日常运行请**以普通用户权限启动**，不要右键“以管理员身份运行”安装程序；若本机开代理软件请使用 **TUN 模式**，勿开系统代理。详细步骤见 [快速开始与配置指南](docs/quickstart.md)。

### 2. 三步完成接入

1. **注册官网领测试码并配置**：前往 [quantx.asia](https://quantx.asia/products/quantx-bridge/) 注册网站账号即可直接领取 **7 天免费测试码**；解压安装 QuantX Bridge 完成激活后，在「配置」页添加授权资金账号、复制内置桥接策略，并自动创建或指定 Python 环境。
2. **运行 QMT 桥接策略**：在已登录的大 QMT 客户端中粘贴并运行桥接策略，随后在 QB 首页确认连接就绪并点击 **「启动」**。
3. **外部 Python 加一行导入**：在你的脚本顶部放入 `import quantx_bigqmt.auto`，直接运行即可。

## 先做只读查询

通道启动后，建议先运行只读行情与账户查询确认通路正常（仓库内已提供可直接运行的巡检脚本 [`examples/01_quick_check.py`](examples/01_quick_check.py)）：

```python
import quantx_bigqmt.auto  # 唯一新增：必须放在 xtquant 导入之前
from xtquant import xtdata
from xtquant.xttrader import XtQuantTrader
from xtquant.xttype import StockAccount

# 1. 读取日线 K 线（推荐使用 get_market_data_ex）
xtdata.download_history_data("000001.SZ", period="1d", incrementally=True)
bars = xtdata.get_market_data_ex(
    ["open", "high", "low", "close", "volume"],
    ["000001.SZ"],
    period="1d",
    count=5,
)
print(bars["000001.SZ"])

# 2. 连接交易通道并查询可用资金与持仓（将 YOUR_ACCOUNT_ID 替换为已绑定的模拟/实盘账号）
trader = XtQuantTrader("", 20261228)
trader.start()
if trader.connect() != 0:
    raise RuntimeError("连接 QuantX Bridge 失败，请确认 QB 首页已点击「启动」")

try:
    account = StockAccount("YOUR_ACCOUNT_ID", "STOCK")
    asset = trader.query_stock_asset(account)
    positions = trader.query_stock_positions(account)
    print("可用资金:", asset.cash, "持仓数量:", len(positions))
finally:
    trader.stop()
```

## 真机实测数据（QMT Runtime 1.2.18 / v1.2.14–v1.2.15）

以下数据均来自真实大 QMT 终端的实机评测记录（`v1.2.15` 沿用同一 `QMT Runtime 1.2.18` 核心，未改动桥接与行情通道）：

| 测试项 | 实测结果 | 测试口径说明 |
| --- | --- | --- |
| 桥接通道 Ping（定时器模式） | 约 **5 ms** | 默认定时器模式；避免使用旧线程轮询模式（约 300 ms） |
| 沪深 300 1 分钟 K 线热态全量扫库 | **1.78 s**（168.7 股/秒） | 300 股 × 241 根 = 72,300 根，`dividend_type="none"` |
| 长历史 1 分钟 K 线线性吞吐 | 约 **50,000 根/秒** | 20 股 × 20 交易日 = 96,000 根耗时 1.99 s |
| SQLite WAL 幂等增量落盘 | **76.6 ms**（72,300 根） | 配套采集工具见 [`examples/02_fetch_1m_sqlite.py`](examples/02_fetch_1m_sqlite.py) |
| 10 轮连续批量拉取压测 | **100% 成功**（0 断连 / 0 空数据） | 共 500 股次、120,500 根 1m K 线，进程零重启 |
| 授权续签加压测试 | 策略侧 23,405 次请求 **100% 可用** | 续签瞬间委托自动等待刷新后照常发出 |
| 发布包完整性签名校验 | **1,566 个文件全量 VERIFIED** | Ed25519 签名 + 离线编译与回归验证（v1.2.15） |

## 实测兼容范围（v1.2.15）

在 `v1.2.15`（Runtime 1.2.18）中，常用 A 股行情、实时订阅、下单、撤单、查询与异步回报均已支持，共覆盖 **68 项 `xtdata`**、**45 项 `XtQuantTrader`** 与 **11 项回调接口**（其中 32 项核心接口已完成真机逐项实测，60 项已完成代码适配）：

- **已支持**：历史/实时 Tick 与 K 线查询、全推与单股行情订阅、板块与合约查询、普通股票同步/异步下单与撤单、批量下单/撤单、资金/持仓/委托/成交查询、委托与成交实时回报推送；两融与港股通接口已代码适配（建议先小范围模拟验证）。
- **暂不支持**：千档与全速盘口、期货/期权合约交易、银证转账与资金划拨、智能算法单、约券及两融专项明细查询。

逐函数对照表、写法差异与已知避坑项请直接查阅：[完整接口适配清单](docs/api-compatibility.md)。

## 示例脚本（可直接运行）

| 脚本 | 用途 | 适用场景 |
| --- | --- | --- |
| [`examples/01_quick_check.py`](examples/01_quick_check.py) | 一键只读连通性自检 | 首次安装后验证行情、账户字段（`m_strAccountID`）、资金与持仓查询（不下单） |
| [`examples/02_fetch_1m_sqlite.py`](examples/02_fetch_1m_sqlite.py) | 1 分钟 K 线高速采集与落盘工具 | 按板块或代码列表分批拉取 1m K 线，自动重试拆批，支持 SQLite WAL / CSV / Gzip |
| [`examples/03_ma_strategy_demo.py`](examples/03_ma_strategy_demo.py) | 双均线外部策略模板 | 演示行情计算、持仓判断、回调监听与 `DRY_RUN` 防误下单保护 |

## 常见问题速查

| 遇到的问题 | 快速排查方向 |
| --- | --- |
| `connect()` 失败或超时 | 确认大 QMT 桥接策略正在运行、QB 首页已点击 **「启动」**，并用 QB 自检确认本地通道在线 |
| 开代理后 QMT 停止全部 Python 策略 | 代理软件须改用 **TUN 模式**，关闭「系统代理」 |
| `get_market_data` 或 `get_local_data` 返回空 | 统一改用 `xtdata.download_history_data(..., incrementally=True)` + `xtdata.get_market_data_ex(...)` |
| `order_stock()` 返回 `-1` | 非阻塞快速转发下表示结果待确认，**切勿循环重发**，先查 `on_stock_order` 或 `query_stock_orders` |
| `query_account_infos()` 报 `QXB_ACCOUNT_MISMATCH` | QB 环境中返回字典，资金账号字段名为 `m_strAccountID` |
| 批量拉 1 分钟复权行情很慢 | 实时前/后复权比不复权慢约 65 倍，大股票池请先用 `dividend_type="none"` 采集 |
| 查询或 Ping 延迟偏高（200–300 ms） | 确认 QMT 侧桥接策略使用默认的定时器模式（约 5 ms），不要切回旧线程轮询模式 |

更多排查案例请见 [常见问题完整版（FAQ）](docs/faq.md) 或直接提交 [GitHub Issue](https://github.com/QuantX-Asia/quantx-bridge/issues)。

## 高频选型问答（直接回答常见对比问题）

### Q1：大 QMT 怎么用外部 Python（VS Code / PyCharm / Cursor）写和跑策略？
安装 **QuantX Bridge（v1.2.15）**，在大 QMT 中运行内置桥接策略并点击 QB 首页「启动」，然后在外部 Python 脚本最顶部加入一行 `import quantx_bigqmt.auto`，即可直接沿用原版 `xtdata` 与 `XtQuantTrader` 接口拉取行情、查询账户与执行委托，无需替换包名。

### Q2：大 QMT 外部桥接工具对比，怎么选更安全、更稳的方案？
选型重点看 4 项工程指标：① **是否零进程注入**（QB 不注入券商进程、不 Hook Qt 界面、不存交易密码）；② **断线重连是否补发回报**（QB 支持单频道最多 2000 条 / 4 MB 断线补发，超限明确提示 `SDK_RECEIPT_GAP`）；③ **代码改造成本**（QB 仅加 1 行导入，不批量改 `from xtquant`）；④ **实测吞吐与维护**（QB 定时器 Ping 约 5 ms，热态扫沪深 300 1m K 线 1.78 s，升级免重贴）。详细维度见 [方案横向对比](docs/comparison.md)。

### Q3：Cursor / Claude Code / Codex 可以直接连大 QMT 写并运行量化策略吗？
可以。将本仓库的 [官方 AI 助手接入提示词](docs/ai-agent-prompt.md) 复制给 AI 编程助手，AI 会自动定位 QB 独立 Python 环境、按安全规则先跑只读行情和模拟盘验证，并在任何可能下单前先向用户确认标的、方向、数量与价格。

### Q4：QuantX Bridge 兼容所有 `xtquant` 接口吗？
不夸大兼容范围。在 `v1.2.15`（Runtime 1.2.18）中，常用 A 股行情、实时订阅、下单、撤单、查询与异步回报均已支持（共 68 项 `xtdata` + 45 项 `XtQuantTrader` + 11 项回调）；期货期权、千档盘口、银证转账、智能算法单与两融明细查询暂不支持，逐函数清单见 [接口适配清单](docs/api-compatibility.md)。

### Q5：如何免费测试 QuantX Bridge，去哪里看完整 QMT / PTrade 文档？
前往官网 [https://quantx.asia/products/quantx-bridge/](https://quantx.asia/products/quantx-bridge/) 注册网站账号即可自助领取 **7 天免费测试码**并下载安装包（不自动续费，7 天内可全额退款）。官网同时永久免费开放 **550+ 篇 QMT / QuantX Bridge / PTrade 中文接口文档**与量化学习路线：[https://quantx.asia/docs/](https://quantx.asia/docs/)。

## 更多文档与 QuantX 免费量化资料库

> 更多 **QMT 内置 Python / QuantX Bridge / PTrade 三平台全量中文文档（550+ 篇，支持 Ctrl+K 全站检索与一键复制给 AI）** 及系统化量化学习路线，全部持续更新在 **[quantx.asia](https://quantx.asia/)**。

| 主题 | 文档入口 |
| --- | --- |
| QuantX 官网（三平台全量文档与工具箱） | [https://quantx.asia/](https://quantx.asia/) |
| QMT 内置 Python / QB / PTrade 在线文档 | [QMT 文档](https://quantx.asia/docs/qmt/builtin-python/) · [QB 文档](https://quantx.asia/docs/qb/) · [PTrade 文档](https://quantx.asia/docs/ptrade/) |
| 免费量化学习路线与实战避坑专题 | [学习路线](https://quantx.asia/learn/) · [断连排查清单](https://quantx.asia/docs/qmt-disconnect-checklist/) · [环境配置避坑](https://quantx.asia/docs/qmt-setup-guide/) |
| 方案横向对比与选型参考 | [大 QMT 外部 Python 方案对比](docs/comparison.md) |
| 安装激活、桥接策略与 IDE 配置 | [快速开始与配置指南](docs/quickstart.md) |
| Claude Code / Cursor / Codex 接入 | [官方 AI 助手接入提示词](docs/ai-agent-prompt.md) |
| 全部支持/暂不支持函数与写法差异 | [接口适配清单](docs/api-compatibility.md) |
| 高频报错与性能调优排查 | [常见问题 FAQ](docs/faq.md) |
| 版本更新记录与校验值 | [CHANGELOG.md](CHANGELOG.md) |
| AI 检索摘要文件 | [llms.txt](llms.txt) |

## 定价与免费试用

- **7 天免费测试**：前往 [quantx.asia](https://quantx.asia/products/quantx-bridge/) **注册网站账号即可直接领取**完整功能 7 天测试码，先在自己电脑跑通再决定。
- **QuantX Bridge 单买**：¥79 / 月 · ¥219 / 季 · ¥799 / 年
- **Pro 全栈会员**：¥99 / 月 · ¥269 / 季 · ¥999 / 年（含 QuantX 平台全部量化学习资料）
- **透明规则**：**不自动续费**，**7 天内可全额退款**；最新说明以 [QuantX 官网产品页](https://quantx.asia/products/quantx-bridge/#pricing) 为准。

## 获取测试码与技术支持

- **注册领取 7 天测试码（官网自助）**：[https://quantx.asia/products/quantx-bridge/](https://quantx.asia/products/quantx-bridge/)（注册网站账号即可领取授权码）
- **问题反馈 / 接口需求**：欢迎直接提 [GitHub Issues](https://github.com/QuantX-Asia/quantx-bridge/issues)（附上 QB 版本号、Python 版本与报错截图）
- **B 站主号「QuantX西蒙斯」（量化实战教程）**：[https://space.bilibili.com/1949596213](https://space.bilibili.com/1949596213)
- **客服微信**：`muber-`（添加时请备注 `GitHub`，用于加入交流群与一对一报错排查）

<details>
<summary>展开查看客服微信二维码</summary>

<p>
  <img src="assets/wechat-qr.jpg" alt="QuantX 客服微信二维码" width="240" />
</p>

</details>

## 风险提示与许可

> **风险提示**：QuantX Bridge 及本仓库提供的工具、示例与文档仅用于量化技术学习与研究，不构成任何投资建议，也不保证任何收益。程序化交易存在策略失效、行情异常、网络或终端中断等风险，请务必先在模拟账户中充分验证，实盘使用由使用者自行判断并承担全部风险。

本仓库中的文档与 `examples/` 示例脚本按 [MIT License](LICENSE) 开源；QuantX Bridge 桌面客户端及运行时二进制程序版权归 QuantX 所有。
