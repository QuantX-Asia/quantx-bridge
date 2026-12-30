"""
QuantX Bridge (QB) 一键只读连通性自检脚本（不下单，完全安全）

检查项：
1. import quantx_bigqmt.auto 与 xtquant 模块导入
2. 实时全推 Tick 快照（get_full_tick）
3. 历史日线 K 线拉取（download_history_data + get_market_data_ex）
4. 交易通道连接（XtQuantTrader.connect）
5. 已连接账户列表（正确读取 m_strAccountID 字段）
6. 指定账户资金与持仓查询（可选 --account）
"""

import argparse
import sys
import time

try:
    import quantx_bigqmt.auto  # 必须放在 xtquant 导入之前
    from xtquant import xtdata
    from xtquant.xttrader import XtQuantTrader
    from xtquant.xttype import StockAccount
except ImportError as exc:
    print(f"[FAIL] 导入失败: {exc}")
    print("请确认当前终端使用的是 QuantX Bridge 配置的 Python 解释器。")
    sys.exit(1)


def extract_account_id(item) -> str:
    if isinstance(item, dict):
        return str(item.get("m_strAccountID") or item.get("account_id") or "")
    return str(getattr(item, "account_id", "") or getattr(item, "m_strAccountID", ""))


def main() -> None:
    parser = argparse.ArgumentParser(description="QuantX Bridge 只读连通性自检")
    parser.add_argument("--stock", default="000001.SZ", help="测试行情用的证券代码（默认 000001.SZ）")
    parser.add_argument("--account", default="", help="可选：要查询资金和持仓的资金账号")
    parser.add_argument("--account-type", default="STOCK", help="账户类型：STOCK / CREDIT / HUGANGTONG / SHENGANGTONG")
    args = parser.parse_args()

    print("=== [1/4] 模块导入 ===")
    print("[OK] quantx_bigqmt.auto 与 xtquant 导入成功")

    print(f"\n=== [2/4] 实时 Tick 快照 ({args.stock}) ===")
    t0 = time.perf_counter()
    ticks = xtdata.get_full_tick([args.stock]) or {}
    tick = ticks.get(args.stock)
    dt_ms = (time.perf_counter() - t0) * 1000.0
    if tick:
        last_price = tick.get("lastPrice") if isinstance(tick, dict) else getattr(tick, "lastPrice", None)
        print(f"[OK] 获取 Tick 成功 ({dt_ms:.1f} ms) | lastPrice={last_price}")
    else:
        print(f"[WARN] Tick 返回为空 ({dt_ms:.1f} ms)，请确认大 QMT 行情在线或当前处于有效行情时段")

    print(f"\n=== [3/4] 日线 K 线读取 ({args.stock}) ===")
    t0 = time.perf_counter()
    xtdata.download_history_data(args.stock, period="1d", incrementally=True)
    bars = xtdata.get_market_data_ex(
        ["time", "open", "high", "low", "close", "volume"],
        [args.stock],
        period="1d",
        count=5,
        dividend_type="none",
    )
    dt_ms = (time.perf_counter() - t0) * 1000.0
    stock_bars = (bars or {}).get(args.stock)
    if stock_bars is not None and len(stock_bars) > 0:
        print(f"[OK] get_market_data_ex 读取成功 ({dt_ms:.1f} ms) | 返回类型={type(stock_bars).__name__}")
    else:
        print(f"[WARN] 日线返回为空 ({dt_ms:.1f} ms)")

    print("\n=== [4/4] 交易通道连接与只读账户查询 ===")
    session_id = int(time.time()) % 1000000
    trader = XtQuantTrader("", session_id)
    trader.start()
    try:
        rc = trader.connect()
        if rc != 0:
            print(f"[FAIL] trader.connect() 返回 {rc}。请确认大 QMT 桥接策略正在运行，且 QB 首页已点击「启动」。")
            sys.exit(2)
        print(f"[OK] 交易通道连接成功 (session_id={session_id})")

        infos = trader.query_account_infos() or []
        acct_ids = [aid for aid in (extract_account_id(x) for x in infos) if aid]
        print(f"[OK] query_account_infos 返回 {len(infos)} 条，已识别账号: {acct_ids or '（无）'}")

        target_account = args.account.strip() or (acct_ids[0] if acct_ids else "")
        if not target_account:
            print("[TIP] 未指定 --account 且未自动发现账号，跳过资金与持仓查询。")
            return

        acc = StockAccount(target_account, args.account_type)
        asset = trader.query_stock_asset(acc)
        positions = trader.query_stock_positions(acc) or []
        orders = trader.query_stock_orders(acc) or []

        if asset is not None:
            print(
                f"[OK] 账户 {target_account} | 总资产={getattr(asset, 'total_asset', 'N/A')} | "
                f"可用资金={getattr(asset, 'cash', 'N/A')} | 持仓数={len(positions)} | 当日委托数={len(orders)}"
            )
        else:
            print(f"[WARN] query_stock_asset({target_account}) 返回 None，请检查账号与授权绑定是否一致。")
    finally:
        trader.stop()

    print("\n[DONE] 只读连通性自检完成。")


if __name__ == "__main__":
    main()
