# QuantX Bridge 示例脚本

本目录包含可直接运行的外部 Python 示例脚本，覆盖从环境自检、高速 1 分钟 K 线落库到完整策略模板的典型用法。

运行前请确认：
1. 已安装并启动 QuantX Bridge（v1.2.14），首页状态已点 **「启动」**；
2. 大 QMT 内的桥接策略正在运行；
3. 当前终端已切换到 QB 配置好的 Python 解释器环境。

| 脚本 | 说明 | 是否下单 |
| --- | --- | --- |
| [`01_quick_check.py`](01_quick_check.py) | 一键只读连通性自检：检查导入、Tick/K 线行情、账户列表、资金与持仓查询 | 否（纯只读） |
| [`02_fetch_1m_sqlite.py`](02_fetch_1m_sqlite.py) | 1 分钟 K 线分批采集与落盘工具（支持 SQLite WAL / CSV / Gzip，内置重试与拆批） | 否（纯只读） |
| [`03_ma_strategy_demo.py`](03_ma_strategy_demo.py) | 双均线外部策略模板，演示回调注册、持仓查询与模拟委托（默认 `DRY_RUN=True`） | 默认演练，显式开启后才下单 |

```powershell
# 示例 1：只读自检（无需传账号也可先测行情，传 --account 可同时测资金和持仓）
python examples/01_quick_check.py --account YOUR_ACCOUNT_ID

# 示例 2：高速拉取沪深 300 当日 1 分钟 K 线并存入 SQLite WAL
python examples/02_fetch_1m_sqlite.py --sector 沪深300 --count 241 --out ./data/kline_1m.sqlite3

# 示例 3：演练双均线策略（默认只打印信号，不发单）
python examples/03_ma_strategy_demo.py --account YOUR_ACCOUNT_ID --stock 000001.SZ
```
