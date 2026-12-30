# QuantX Bridge 接口适配清单（v1.2.15 / Runtime 1.2.18）

QuantX Bridge 的接入方式是在策略脚本第一行加入 `import quantx_bigqmt.auto`，其余代码沿用标准 `xtquant` 写法。本清单基于 `QMT Runtime 1.2.18`（v1.2.14 逐项核对，v1.2.15 沿用同一桥接核心）整理。

常用的股票行情、下单、撤单、查询与异步回报接口均可直接使用；期货期权、千档盘口、银证转账、智能算法单等暂不支持，详见下文第五部分。

- **已实测（32 个）**：已在真实大 QMT 终端完成验证。
- **已适配（60 个）**：代码已完成兼容适配，尚未在所有券商终端逐一实测，建议先在模拟账户确认。

---

## 一、行情接口（`xtdata`）

| 接口 | 状态 | 说明 |
| --- | --- | --- |
| `get_full_tick` | 已实测 | 获取全推盘口 Tick 快照，支持大批量分批拉取 |
| `get_instrument_detail` | 已实测 | 获取证券合约详情（涨跌停价、代码状态等） |
| `get_instrument_type` | 已实测 | 获取证券品种类型标记 |
| `get_market_data` | 已实测 | 按字段字典结构获取历史 K 线数据（无 pandas 环境建议改用 `get_market_data_ex`） |
| `get_market_data_ex` | 已实测 | 按证券代码字典结构获取历史 K 线数据（**推荐主力接口**） |
| `get_sector_list` | 已实测 | 获取所有板块名称列表 |
| `get_stock_list_in_sector` | 已实测 | 获取指定板块内的证券代码列表 |
| `gmd` | 已实测 | `get_market_data` 的简写别名 |
| `gmd2` | 已实测 | `get_market_data_ex` 的简写别名 |
| `gsl` | 已实测 | `get_stock_list_in_sector` 的简写别名 |
| `subscribe_quote` | 已实测 | 订阅单只证券实时 Tick 或 K 线回调 |
| `subscribe_whole_quote` | 已实测 | 订阅全市场或指定代码列表的实时 Tick 推送 |
| `unsubscribe_quote` | 已实测 | 取消指定订阅号的行情订阅 |
| `add_sector` | 已适配 | 向自定义板块追加证券代码列表 |
| `datetime_to_timetag` | 已适配 | 将日期时间字符串转为毫秒时间戳 |
| `download_cb_data` | 已适配 | 下载可转债基础数据 |
| `download_financial_data` | 已适配 | 同步下载财务数据 |
| `download_financial_data2` | 已适配 | 带回调下载财务数据 |
| `download_history_data` | 已适配 | 同步下载单只证券历史行情数据 |
| `download_history_data2` | 已适配 | 批量下载多只证券历史行情数据 |
| `download_index_weight` | 已适配 | 下载指数成分股权重数据 |
| `download_sector_data` | 已适配 | 下载板块分类及成分数据 |
| `get_cb_info` | 已适配 | 查询可转债基本信息 |
| `get_divid_factors` | 已适配 | 获取证券区间除权除息因子（部分环境下可能返回空字典，建议实测确认） |
| `get_etf_info` | 已适配 | 查询单只 ETF 申赎及成分信息 |
| `get_financial_data` | 已适配 | 读取本地已下载的财务数据 |
| `get_holidays` | 已适配 | 获取交易所节假日列表 |
| `get_index_weight` | 已适配 | 查询指数成分股权重 |
| `get_industry` | 已适配 | 查询行业分类成分股 |
| `get_l2_order` | 已适配 | 查询 Level2 逐笔委托（需要 Level2 行情权限） |
| `get_l2_quote` | 已适配 | 查询 Level2 十档快照（需要 Level2 行情权限） |
| `get_l2_transaction` | 已适配 | 查询 Level2 逐笔成交（需要 Level2 行情权限） |
| `get_local_data` | 已适配 | 读取本地缓存的历史行情数据（部分大 QMT 终端返回空，建议改用 `get_market_data_ex`） |
| `get_market_data3` | 已适配 | 历史 K 线扩展查询（转发至 `get_market_data_ex`） |
| `get_market_data_ex_ori` | 已适配 | 获取原始历史 K 线数据（转发至 `get_market_data_ex`） |
| `get_market_data_ori` | 已适配 | 获取原始历史 K 线数据（转发至 `get_market_data`） |
| `get_stock_type` | 已适配 | 判断证券所属类型 |
| `get_trade_times` | 已适配 | 获取证券交易时段信息（部分终端需原生行情服务支持） |
| `get_trading_calendar` | 已适配 | 获取市场交易日历 |
| `get_trading_dates` | 已适配 | 获取市场交易日期列表 |
| `getDividFactors` | 已适配 | 获取单日除权除息因子（驼峰别名） |
| `gld` | 已适配 | `get_local_data` 的简写别名 |
| `gmd3` | 已适配 | `get_market_data3` 的简写别名 |
| `is_stock_type` | 已适配 | 判断证券是否属于指定分类标签 |
| `remove_sector` | 已适配 | 删除自定义板块 |
| `run` | 已适配 | 阻塞保持行情订阅事件循环运行 |
| `subscribe_quote2` | 已适配 | 带复权参数的单只证券行情订阅 |
| `supply_history_data` | 已适配 | 补充下载历史行情数据 |
| `t2d` | 已适配 | `timetag_to_datetime` 的简写别名 |
| `tick_age_seconds` | 已适配 | 计算 Tick 数据距当前时间的延迟秒数 |
| `timetag_to_datetime` | 已适配 | 将毫秒时间戳转为日期时间字符串 |
| `timetagToDateTime` | 已适配 | 将毫秒时间戳转为日期时间字符串（驼峰别名） |

---

## 二、交易接口（`XtQuantTrader`）

| 接口 | 状态 | 说明 |
| --- | --- | --- |
| `cancel_order_stock` | 已实测 | 按委托号同步撤单，`0` 表示指令已发出，`-1` 表示失败 |
| `cancel_order_stock_async` | 已实测 | 按委托号异步撤单，立即返回请求序号 |
| `connect` | 已实测 | 建立与 QB 通道的连接，返回 `0` 表示成功 |
| `order_stock` | 已实测 | 同步下单，返回文本型委托号；拒单或结果待确认返回 `-1` |
| `order_stock_async` | 已实测 | 异步下单，立即返回请求序号，结果由回调通知 |
| `query_stock_asset` | 已实测 | 查询普通股票账户资金与总资产 |
| `query_stock_orders` | 已实测 | 查询当日委托列表，支持仅查可撤委托 |
| `query_stock_positions` | 已实测 | 查询当日全部持仓列表 |
| `query_stock_trades` | 已实测 | 查询当日成交列表 |
| `register_callback` | 已实测 | 注册交易回报回调对象 |
| `start` | 已实测 | 启动交易客户端内部事件线程 |
| `stop` | 已实测 | 停止交易客户端并清理连接 |
| `subscribe` | 已实测 | 订阅指定资金账户的交易回报 |
| `cancel_order_stock_batch` | 已适配 | 批量撤单，一次提交多笔委托号并逐笔返回 `0/-1`（QB 扩展） |
| `cancel_order_stock_sysid` | 已适配 | 按市场与柜台合同号同步撤单 |
| `cancel_order_stock_sysid_async` | 已适配 | 按市场与柜台合同号异步撤单 |
| `order_stock_batch` | 已适配 | 批量提交多笔委托，单批默认上限 20 笔（QB 扩展） |
| `order_stock_result` | 已适配 | 同步下单并返回含委托号和状态的完整结果字典（QB 扩展） |
| `query_account_infos` | 已适配 | 查询已连接资金账户列表（返回字典，账号字段为 `m_strAccountID`） |
| `query_account_infos_async` | 已适配 | 异步查询已连接资金账户列表 |
| `query_stock_asset_async` | 已适配 | 异步查询普通股票账户资金与总资产 |
| `query_stock_order` | 已适配 | 按委托号查询单笔委托详情 |
| `query_stock_orders_async` | 已适配 | 异步查询当日委托列表 |
| `query_stock_position` | 已适配 | 按证券代码查询单只持仓 |
| `query_stock_positions_async` | 已适配 | 异步查询当日全部持仓列表 |
| `query_stock_trades_async` | 已适配 | 异步查询当日成交列表 |
| `run_forever` | 已适配 | 阻塞保持交易回调线程持续运行 |
| `set_relaxed_response_order_enabled` | 已适配 | 兼容原版响应顺序开关（空操作） |
| `unsubscribe` | 已适配 | 取消订阅指定资金账户的交易回报 |

---

## 三、回调接口（`XtQuantTraderCallback`）

| 接口 | 状态 | 说明 |
| --- | --- | --- |
| `on_cancel_error` | 已实测 | 撤单失败错误回调 |
| `on_cancel_order_stock_async_response` | 已实测 | 异步撤单应答回调 |
| `on_order_error` | 已实测 | 委托失败或柜台拒单错误回调 |
| `on_order_stock_async_response` | 已实测 | 异步下单应答回调 |
| `on_stock_order` | 已实测 | 委托状态变化推送回调 |
| `on_stock_trade` | 已实测 | 成交回报推送回调 |
| `on_account_status` | 已适配 | 账户状态变化回调 |
| `on_connected` | 已适配 | 连接建立回调 |
| `on_disconnected` | 已适配 | 连接断开回调 |
| `on_stock_asset` | 已适配 | 资金变动推送回调（大 QMT 不主动推送，请改用主动查询） |
| `on_stock_position` | 已适配 | 持仓变动推送回调（大 QMT 不主动推送，请改用主动查询） |

---

## 四、两融和港股通账户

两融账户使用 `StockAccount(资金账号, "CREDIT")`，港股通使用 `"HUGANGTONG"` 或 `"SHENGANGTONG"`（代码格式如 `00700.HGT` / `00700.SGT`）。以下接口代码均已适配，请先在模拟或小范围确认后再用于实盘：

- **信用账户（`CREDIT`）**：`order_stock`、`order_stock_async`、`cancel_order_stock`、`cancel_order_stock_async`、`cancel_order_stock_batch`、`query_stock_asset`、`query_stock_positions`、`query_stock_orders`、`query_stock_trades`
- **沪深港通账户（`HUGANGTONG` / `SHENGANGTONG`）**：`order_stock`、`cancel_order_stock`、`query_stock_positions`、`query_stock_orders`、`query_stock_trades`

---

## 五、当前暂不支持

| 类别 | 接口列表 |
| --- | --- |
| 千档、全速盘口、大单统计 | `subscribe_l2thousand`、`subscribe_l2thousand_queue`、`get_l2thousand_queue`、`get_order_rank`、`get_fullspeed_orderbook`、`get_broker_queue_data`、`get_transactioncount` |
| 期货、期权 | `get_main_contract`、`get_sec_main_contract`、`get_option_list`、`get_option_detail_data`、`get_option_undl_data`、`download_history_contracts`、`get_trading_contract_list`、`query_com_fund`、`query_com_position`、`query_position_statistics`、`ctp_transfer_*` 系列 |
| 交易时段、K 线全推 | `get_trading_period`、`get_all_trading_periods`、`get_kline_trading_period`、`get_all_kline_trading_periods`、`compute_coming_trading_calendar`、`get_full_kline`、`get_instrument_detail_list` |
| 可转债专项 | `bnd_get_conversion_price`、`bnd_get_call_info`、`bnd_get_put_info`、`bnd_get_amount_change` |
| 板块目录管理 | `create_sector_folder`、`reset_sector`、`remove_stock_from_sector` |
| 策略公式管理、表格数据 | `create_formula`、`import_formula`、`del_formula`、`get_formulas`、`bind_formula`、`generate_index_data`、`get_tabular_data`、`download_tabular_data`、`download_his_st_data`、`push_custom_data` |
| `xtdata` 行情连接管理 | `connect`、`disconnect`、`reconnect`、`get_quote_server_status`、`watch_quote_server_status`、`watch_xtquant_status` 等（QB 自动管理连接，删除这几行即可） |
| 资金划拨、银证转账 | `fund_transfer`、`secu_transfer`、`bank_transfer_in` / `out`、`query_bank_info`、`query_bank_amount`、`query_bank_transfer_stream`、`query_secu_account` |
| 智能算法单 | `smart_algo_order_async`、`query_smart_algo_task`、`cancel_smart_algo_task_async`、`get_smart_algo_param` |
| 两融明细查询 | `query_credit_detail`、`query_stk_compacts`、`query_credit_subjects`、`query_credit_slo_code`、`query_credit_assure` |
| 约券 | `smt_*` 系列、`query_appointment_info`、`query_smt_secu_info`、`query_smt_secu_rate` |
| 新股、账户状态 | `query_ipo_data`、`query_new_purchase_limit`、`query_account_status`（可调用但暂拿不到有效数据） |
| 其他 | `export_data`、`query_data`、`sync_transaction_from_external`、`set_timeout` |

---

## 六、写法差别与实测注意事项

1. **委托编号是文本类型**：`order_stock()` 返回的编号可以直接和 `-1` 等数字比较，但它本身不是 `int`。用它作为字典键（dict key）时，请统一使用 `str(order_id)`。
2. **资金和持仓请主动查询**：大 QMT 不主动推送 `on_stock_asset` / `on_stock_position`，请改用 `query_stock_asset` / `query_stock_positions` 定时或按事件主动查询；委托（`on_stock_order`）与成交（`on_stock_trade`）回报正常实时推送。
3. **`create_sector` 参数差异**：QB 中参数顺序为 `(板块名, 股票列表)`。
4. **`get_stock_list_in_sector` 参数范围**：仅支持传入板块名，不支持按历史日期取历史成分股。
5. **1 分钟批量采集建议**：大批量拉取 1 分钟 K 线请统一使用 `get_market_data_ex(..., dividend_type="none")`，每批 `50~100` 只标的；实测热态扫沪深 300 耗时约 `1.78s`，而实时前/后复权（`front` / `back`）在大 QMT 端约慢 65 倍。
6. **QB 额外提供的扩展接口**：`order_stock_batch`、`cancel_order_stock_batch`、`order_stock_result` 与 `business_id` 参数为 QB 扩展能力，不使用也不影响原有策略运行。

如需要其他接口支持，欢迎在 [GitHub Issues](https://github.com/QuantX-Asia/quantx-bridge/issues) 提交接口适配请求，写明函数名、使用场景与期望返回结构。
