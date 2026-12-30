# 常见问题与排障指南（FAQ）

本页整理了 QuantX Bridge 实际使用中最常遇到的连接、行情、下单与性能问题。遇到异常时，建议按以下顺序排查；仍未解决欢迎提交 [GitHub Issue](https://github.com/QuantX-Asia/quantx-bridge/issues) 或联系客服微信 `muber-`。

---

## 1. `trader.connect()` 失败或一直超时

按以下 4 步逐一核对：

1. **确认大 QMT 里的桥接策略正在运行**：检查大 QMT 策略列表，确认桥接策略未报错、未停止。
2. **确认 QB 首页已点击「启动」**：仅打开 QB 软件不够，必须在首页确认连接就绪后点击 **「启动」**。
3. **检查 Python 环境是否匹配**：确认运行脚本的 Python 解释器就是 QB「配置」页里设置的环境，且脚本第一行已写 `import quantx_bigqmt.auto`。
4. **运行 QB 内置自检**：在 QB 客户端中执行分项自检，定位具体是行情、交易、账号绑定还是授权项未通过。

---

## 2. 为什么 `get_market_data` 或 `get_local_data` 返回空？

在部分大 QMT 终端或默认无 `pandas` 的策略环境下，`get_market_data` 和 `get_local_data` 容易返回空列表 `[]` 或空字典 `{}`。

**解决方法**：统一改用以下推荐写法：

```python
import quantx_bigqmt.auto
from xtquant import xtdata

xtdata.download_history_data("000001.SZ", period="1d", incrementally=True)
data = xtdata.get_market_data_ex(
    ["time", "open", "high", "low", "close", "volume"],
    ["000001.SZ"],
    period="1d",
    count=20,
    dividend_type="none",
)
```

---

## 3. `order_stock()` 返回 `-1` 是下单失败了吗？

**不一定。**

为了压低外部策略的阻塞延迟，QB 默认采用快速非阻塞转发模式：委托已经向大 QMT 发出，但如果柜台尚未在极短窗口内返回合同号，函数会返回 `-1`（表示**结果待确认**）。

- **切勿在看到 `-1` 后直接循环重发委托**，否则可能造成重复下单。
- 正确做法：通过 `on_stock_order` 回调或调用 `query_stock_orders()` 核对是否已经报单。
- 如果你的旧策略强依赖同步拿到合同号，可以在运行脚本前设置环境变量：
  ```powershell
  $env:QUANTX_ORDER_WAIT_SETTLEMENT = "1"
  ```

---

## 4. 调用 `query_account_infos()` 取账号报 `QXB_ACCOUNT_MISMATCH`

在 QB 环境中，`query_account_infos()` 返回的是字典结构，**资金账号字段名为 `m_strAccountID`**。如果误取了其他字段传给 `StockAccount(...)`，就会触发 `QXB_ACCOUNT_MISMATCH`。

正确写法示例：

```python
infos = trader.query_account_infos()
for item in infos:
    acct_id = item["m_strAccountID"] if isinstance(item, dict) else getattr(item, "account_id", "")
    print("已连接资金账号:", acct_id)
```

---

## 5. 批量拉取 1 分钟 K 线非常慢，甚至超时？

90% 的情况是因为传入了 `dividend_type="front"` 或 `"back"`。

在 1.2.14 真机实测中，大 QMT 端对 1 分钟 K 线做实时前/后复权（`front` / `back`）比不复权（`none`）**慢约 65 倍**（10 只股约 3.9 秒 vs 60 毫秒），且不会缓存。

**推荐做法**：
- 大股票池（如沪深 300 / 全市场）一律使用 `dividend_type="none"` 分批采集（每批 `50~100` 股）；
- 实测热态扫沪深 300（72,300 根 1m K 线）仅需 **1.78 秒**；
- 可直接使用仓库内置的采集工具 [`examples/02_fetch_1m_sqlite.py`](../examples/02_fetch_1m_sqlite.py)。

---

## 6. 查询或 Ping 延迟偏高（200–300 ms）

请检查大 QMT 桥接策略的运行模式：

- **定时器模式（默认推荐）**：实测本机通道 Ping 约 **5 ms**。
- **旧线程轮询模式**：实测 Ping 约 **200–300 ms**。

升级到 `v1.2.14` 后默认已启用定时器优化，无需手工切回线程模式。

---

## 7. 安装或运行后提示完整性校验失败 / 连接超时

请检查是否曾经右键使用 **「以管理员身份运行」** 启动过安装程序或 QB 主程序。

提权运行会导致程序目录下的缓存文件归属权变为管理员，后续普通用户启动时无法正常读写或校验失败。请始终使用**普通用户权限**安装与运行 QuantX Bridge。

---

## 8. 策略回调很慢导致后续回报堆积怎么办？

`XtQuantTraderCallback` 中的 `on_stock_order` / `on_stock_trade` 都在同一个回调线程中顺序执行。

**最佳实践**：
- 不要在回调函数里做耗时操作（例如直接发飞书/微信 HTTP 请求、写重型数据库或 `time.sleep`）；
- 回调函数中只做轻量入队（如 `queue.Queue().put_nowait(event)`），由独立后台线程消费处理。

---

## 9. 策略中途断开重连后，会漏掉成交回报吗？

QB 在策略与通道短时断开重连后支持**自动补发回报**（单个频道最多缓存 2000 条或 4 MB）。如果断线期间产生的回报超过缓存上限，QB 会明确提示 `SDK_RECEIPT_GAP`，提醒策略端主动调用 `query_stock_orders` / `query_stock_trades` 做全量对账。

---

## 10. 升级 QB 新版本后，QMT 里的桥接策略要重贴吗？

近期版本（例如 `1.2.14 -> 1.2.15`）在线升级不改动 QMT 侧桥接核心（Runtime 1.2.18），升级后大 QMT 里的桥接策略**无需重新粘贴或重跑**；仅当发布说明中明确标注桥接协议变更时，才需要按提示重新复制一次。

---

## 11. 打开代理软件后，大 QMT 里的 Python 策略全部停止？

代理软件开启「系统代理」会影响大 QMT 内置 Python 引擎的本地通信，导致策略全部停止。

**解决方法**：将代理软件切换为 **TUN 模式**，并关闭「系统代理」。
