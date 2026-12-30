<p align="center">
  <img src="assets/quantx-bridge-wordmark.png" alt="QuantX Bridge" width="360" />
</p>

<h1 align="center">QuantX Bridge (QB)</h1>

<p align="center">
  <strong>外部 Python 直连大 QMT 的桌面桥接客户端 —— 只加一行代码，沿用 <code>xtquant</code> 写法</strong>
</p>

<p align="center">
  <a href="https://license.quantx.asia/qb/QuantXBridge.zip"><img src="https://img.shields.io/badge/下载_Windows_安装包-v1.2.14-2563EB?style=for-the-badge" alt="Download v1.2.14" /></a>
  <a href="https://quantx.asia/products/quantx-bridge/"><img src="https://img.shields.io/badge/官网产品页-quantx.asia-0F172A?style=for-the-badge" alt="Website" /></a>
  <a href="https://quantx.asia/docs/qb/"><img src="https://img.shields.io/badge/在线接口文档-Docs-059669?style=for-the-badge" alt="Docs" /></a>
  <a href="README_EN.md"><img src="https://img.shields.io/badge/English-README-475569?style=for-the-badge" alt="English README" /></a>
</p>

<p align="center">
  <a href="https://license.quantx.asia/qb/QuantXBridge.zip">直接下载 v1.2.14</a> ·
  <a href="docs/quickstart.md">快速开始</a> ·
  <a href="docs/api-compatibility.md">接口适配清单（1.2.14）</a> ·
  <a href="docs/faq.md">常见问题 FAQ</a> ·
  <a href="examples/">示例脚本</a> ·
  <a href="CHANGELOG.md">版本日志</a>
</p>

---

**QuantX Bridge（简称 QB）** 让外部 Python（VS Code / PyCharm / Cursor / Jupyter / AI 编程助手）通过标准的 `xtquant`（`xtdata`、`XtQuantTrader`、`StockAccount`、`xtconstant`）接口直接调用本机大 QMT 的行情、查询、交易与回报推送。

你在原有策略脚本顶部只需加入一行 `import quantx_bigqmt.auto`，**原有 `xtquant` 导入语句与调用习惯无需改写**。实际行情数据与交易执行均由你本机已登录的券商大 QMT 终端完成。

> **说明**：本仓库为 QuantX Bridge 官方发布页、接口文档、排障问题库与公开示例脚本仓库。QuantX Bridge 桌面客户端为闭源商业软件（提供 **7 天免费测试**，不自动续费，7 天内可全额退款）；本仓库内的文档与 `examples/` 脚本采用 MIT 协议开放参考。

## 为什么用 QuantX Bridge

- **一行代码接入，不改原导入**：在策略第一行加上 `import quantx_bigqmt.auto`，其余 `from xtquant import xtdata`、`XtQuantTrader` 代码保持原样，不需要批量替换包名。
- **自由使用现代 Python 与 AI 编程**：脱离 QMT 内置编辑器的环境限制，在 VS Code / PyCharm / Cursor 中自由使用 Python 3.8–3.12 与第三方科学计算、机器学习及 AI 工具链。
- **不注入券商进程，无需交易密码**：采用本机命名管道加密通信，不注入、不修改大 QMT 主程序；首次启动联网核验授权与绑定账号，行情与委托转发全程在本机完成，启动与停止完全由你掌握。
- **高稳定通道与断线回报补发**：委托优先于查询排队；策略与 QB 断开重连后自动补发回报（单频道最高缓存 2000 条 / 4 MB，超出时给出 `SDK_RECEIPT_GAP` 明确提示）；软件升级后 QMT 侧桥接策略无需重新粘贴。
- **透明披露兼容范围**：不夸大兼容比例，明确区分「已实测 / 已适配 / 暂不支持」函数清单，避免写到一半踩坑。

## 客户端界面一览

| 首页运行监控 | 引导式配置页 | 外部 Python 与 AI 接入 |
| :---: | :---: | :---: |
| <img src="assets/screenshots/overview.png" alt="QuantX Bridge 首页" width="100%" /> | <img src="assets/screenshots/config.png" alt="QuantX Bridge 配置页" width="100%" /> | <img src="assets/screenshots/strategies.png" alt="QuantX Bridge 本地与 AI 接入" width="100%" /> |

## 安装与快速开始

运行环境要求：**Windows 10 / 11（64 位）**、已登录的**大 QMT 客户端**、**Python 3.8 – 3.12**（支持 QB 自动创建独立环境或指定已有环境）。

### 1. 下载官方安装包（v1.2.14）

- **官方固定直链（始终指向最新稳定版）**：[QuantXBridge.zip](https://license.quantx.asia/qb/QuantXBridge.zip)
- **当前版本**：`v1.2.14`（内含 `QuantXBridge-1.2.14-Setup.exe` 与使用说明）
- **文件大小**：`133,847,501` bytes（约 127.6 MB）
- **SHA-256**：`060dfd61df17fb639d590bf4d5c11c787c4553a5a0d4879dee25f145cb0caeb6`

> 提示：安装与日常运行请**以普通用户权限启动**，不要右键“以管理员身份运行”安装程序。详细图文步骤见 [快速开始与配置指南](docs/quickstart.md)。

### 2. 三步完成接入

1. **激活与配置**：解压并安装 QuantX Bridge，领取 7 天测试码完成激活；在「配置」页添加授权资金账号，复制内置桥接策略，配置或自动创建 Python 环境。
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

# 2. 连接交易通道并查询可用资金与持仓（将 ACCOUNT_ID 替换为已绑定的模拟/实盘账号）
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

## 真机实测数据（v1.2.14）

以下数据均来自真实大 QMT 终端的实机测试记录：

| 测试项 | 实测结果 | 说明 |
| --- | --- | --- |
| 桥接通道 Ping（定时器模式） | 约 **5 ms** | 默认定时器模式；避免使用旧线程轮询模式 |
| 沪深 300 1 分钟 K 线热态全量扫库 | **1.78 s**（168.7 股/秒） | 300 股 × 241 根 = 72,300 根，`dividend_type="none"` |
| 长历史 1 分钟 K 线吞吐 | 约 **50,000 根/秒** | 20 股 × 20 交易日 = 96,000 根耗时 1.99 s |
| SQLite WAL 幂等增量落盘 | **76.6 ms**（72,300 根） | 配套采集工具见 [`examples/02_fetch_1m_sqlite.py`](examples/02_fetch_1m_sqlite.py) |
| 10 轮连续批量拉取压测 | **100% 成功**（0 断连 / 0 空数据） | 共 500 股次、120,500 根 1m K 线，进程零重启 |
| 授权续签加压测试 | 策略侧 23,405 次请求 **100% 可用** | 续签窗口内委托自动等待刷新后照常发出 |

## 实测兼容范围（v1.2.14）

在 `v1.2.14` 中，常用 A 股行情、实时订阅、下单、撤单、查询与异步回报均已支持，共覆盖 **68 项 `xtdata`**、**45 项 `XtQuantTrader`** 与 **11 项回调接口**（其中 32 项核心接口已完成真机逐项实测，60 项已完成代码适配）：

- **已支持**：历史/实时 Tick 与 K 线查询、全推与单股行情订阅、板块与合约查询、普通股票同步/异步下单与撤单、批量下单/撤单、资金/持仓/委托/成交查询、委托与成交实时回报推送；两融与港股通接口已代码适配（建议先小范围模拟验证）。
- **暂不支持**：千档与全速盘口、期货/期权合约交易、银证转账与资金划拨、智能算法单、约券及两融专项明细查询。

逐函数对照表、写法差异与已知避坑项请直接查阅：[完整接口适配清单（v1.2.14）](docs/api-compatibility.md)。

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
| `get_market_data` 或 `get_local_data` 返回空 | 统一改用 `xtdata.download_history_data(..., incrementally=True)` + `xtdata.get_market_data_ex(...)` |
| `order_stock()` 返回 `-1` | 非阻塞快速转发下表示结果待确认，**切勿循环重发**，先查 `on_stock_order` 或 `query_stock_orders` |
| `query_account_infos()` 报 `QXB_ACCOUNT_MISMATCH` | QB 环境中返回字典，资金账号字段名为 `m_strAccountID` |
| 批量拉 1 分钟复权行情很慢 | 实时前/后复权比不复权慢约 65 倍，大股票池请先用 `dividend_type="none"` 采集 |
| 查询或 Ping 延迟偏高（200–300 ms） | 确认 QMT 侧桥接策略使用默认的定时器模式（约 5 ms），不要切回旧线程轮询模式 |

更多排查案例请见 [常见问题完整版（FAQ）](docs/faq.md) 或直接提交 [GitHub Issue](https://github.com/QuantX-Asia/quantx-bridge/issues)。

## 更多文档

| 主题 | 文档入口 |
| --- | --- |
| 安装激活、桥接策略与 IDE / AI 配置 | [快速开始与配置指南](docs/quickstart.md) |
| 全部支持/暂不支持函数与写法差异 | [接口适配清单（v1.2.14）](docs/api-compatibility.md) |
| 高频报错与性能调优排查 | [常见问题 FAQ](docs/faq.md) |
| 官网三平台全量文档（QMT / QB / PTrade） | [quantx.asia/docs/qb/](https://quantx.asia/docs/qb/) |
| 版本更新记录与校验值 | [CHANGELOG.md](CHANGELOG.md) |

## 定价与免费试用

- **7 天免费测试**：新用户免费领取完整功能 7 天测试码，跑通再决定。
- **QuantX Bridge 单买**：¥79 / 月 · ¥219 / 季 · ¥799 / 年
- **Pro 全栈会员**：¥99 / 月 · ¥269 / 季 · ¥999 / 年（含 QuantX 平台全部量化学习资料）
- **透明规则**：**不自动续费**，**7 天内可全额退款**；最新说明以 [QuantX 官网产品页](https://quantx.asia/products/quantx-bridge/#pricing) 为准。

## 领取测试码与技术支持

- **官网产品页**：[https://quantx.asia/products/quantx-bridge/](https://quantx.asia/products/quantx-bridge/)
- **问题反馈 / 接口需求**：欢迎直接提 [GitHub Issues](https://github.com/QuantX-Asia/quantx-bridge/issues)（附上 QB 版本号、Python 版本与报错截图）
- **B 站主页（量化实战教程）**：[https://space.bilibili.com/1949596213](https://space.bilibili.com/1949596213)
- **客服微信**：`muber-`（添加时请备注 `GitHub` 或 `测试码`，领取 7 天测试码与一对一报错排查）

<details>
<summary>展开查看客服微信二维码</summary>

<p>
  <img src="assets/wechat-qr.jpg" alt="QuantX 客服微信二维码" width="240" />
</p>

</details>

## 风险提示与许可

> **风险提示**：QuantX Bridge 及本仓库提供的工具、示例与文档仅用于量化技术学习与研究，不构成任何投资建议，也不保证任何收益。程序化交易存在策略失效、行情异常、网络或终端中断等风险，请务必先在模拟账户中充分验证，实盘使用由使用者自行判断并承担全部风险。

本仓库中的文档与 `examples/` 示例脚本按 [MIT License](LICENSE) 开源；QuantX Bridge 桌面客户端及运行时二进制程序版权归 QuantX 所有。
