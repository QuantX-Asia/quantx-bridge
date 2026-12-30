"""
QuantX Bridge (QB) 外部 Python 双均线策略教学模板

安全说明：
- 本脚本默认开启演练模式（不实际发单），仅打印计算出的信号；
- 仅在传入 --live-order 时才会向绑定账户发送委托，请务必先在模拟盘充分测试！
- order_stock() 返回 -1 表示结果待确认或拒单，切勿直接循环重发，应通过回调或 query_stock_orders 核对。
"""

import argparse
import sys
import time
from typing import List

import quantx_bigqmt.auto  # 必须放在 xtquant 导入之前
from xtquant import xtconstant, xtdata
from xtquant.xttrader import XtQuantTrader, XtQuantTraderCallback
from xtquant.xttype import StockAccount


class DemoCallback(XtQuantTraderCallback):
    """注意：回调函数都在同一线程顺序执行，切勿在回调里做耗时 I/O 或 sleep。"""

    def on_stock_order(self, order):
        print(
            f"[委托回报] code={order.stock_code} id={order.order_id} "
            f"status={order.order_status} vol={order.order_volume}"
        )

    def on_stock_trade(self, trade):
        print(
            f"[成交回报] code={trade.stock_code} id={trade.order_id} "
            f"vol={trade.traded_volume} price={trade.traded_price}"
        )

    def on_order_error(self, order_error):
        print(f"[委托异常] id={order_error.order_id} err={order_error.error_msg}")


def extract_closes(bar_obj) -> List[float]:
    """兼容无 pandas（dict）与有 pandas（DataFrame）两种返回格式。"""
    if isinstance(bar_obj, dict):
        return [float(x) for x in (bar_obj.get("close") or [])]
    if hasattr(bar_obj, "empty") and not bar_obj.empty:
        return [float(x) for x in bar_obj["close"].tolist()]
    return []


def main() -> None:
    parser = argparse.ArgumentParser(description="QuantX Bridge 双均线外部策略模板")
    parser.add_argument("--account", required=True, help="已绑定的模拟或实盘资金账号")
    parser.add_argument("--stock", default="000001.SZ", help="测试标的（默认 000001.SZ）")
    parser.add_argument("--volume", type=int, default=100, help="委托股数（A 股最小 100 股）")
    parser.add_argument(
        "--live-order",
        action="store_true",
        help="显式开启实际发单（不加此参数时仅打印信号，不会下单）",
    )
    args = parser.parse_args()

    trader = XtQuantTrader("", int(time.time()) % 1000000)
    trader.register_callback(DemoCallback())
    trader.start()
    if trader.connect() != 0:
        print("[ERROR] 连接 QuantX Bridge 失败，请检查 QB 首页是否已点击「启动」。", file=sys.stderr)
        trader.stop()
        sys.exit(1)

    try:
        acc = StockAccount(args.account, "STOCK")
        trader.subscribe(acc)

        # 1. 增量下载并读取最近 25 根日线收盘价
        xtdata.download_history_data(args.stock, period="1d", incrementally=True)
        raw = xtdata.get_market_data_ex(
            ["close"],
            [args.stock],
            period="1d",
            count=25,
            dividend_type="none",
        )
        closes = extract_closes((raw or {}).get(args.stock))
        if len(closes) < 20:
            print(f"[WARN] {args.stock} 有效日线不足 20 根（当前 {len(closes)} 根），跳过判断。")
            return

        ma5 = sum(closes[-5:]) / 5.0
        ma20 = sum(closes[-20:]) / 20.0
        last_price = closes[-1]

        # 2. 查询当前持仓（QB 建议主动查询资金和持仓）
        pos = trader.query_stock_position(acc, args.stock)
        total_vol = getattr(pos, "volume", 0) if pos else 0
        can_use = getattr(pos, "can_use_volume", 0) if pos else 0
        print(
            f"[INFO] {args.stock} | 收盘={last_price:.2f} | MA5={ma5:.2f} | MA20={ma20:.2f} | "
            f"总持仓={total_vol} | 可卖={can_use}"
        )

        # 3. 简单金叉买入 / 死叉卖出逻辑
        if ma5 > ma20 and total_vol == 0:
            limit_price = round(last_price * 1.01, 2)
            if not args.live_order:
                print(f"[DRY-RUN] 触发买入信号: {args.stock} {args.volume} 股 @ {limit_price}（未实际发单）")
            else:
                oid = trader.order_stock(
                    acc,
                    args.stock,
                    xtconstant.STOCK_BUY,
                    args.volume,
                    xtconstant.FIX_PRICE,
                    limit_price,
                    "qb_ma_demo",
                    "ma_buy",
                )
                print(f"[ORDER] 发出买入委托, order_id={str(oid)}")
                if oid == -1:
                    print("[TIP] 返回 -1 表示结果待确认或拒单，请通过回调或 query_stock_orders 核对，切勿盲目重发。")
        elif ma5 < ma20 and can_use >= args.volume:
            limit_price = round(last_price * 0.99, 2)
            if not args.live_order:
                print(f"[DRY-RUN] 触发卖出信号: {args.stock} {args.volume} 股 @ {limit_price}（未实际发单）")
            else:
                oid = trader.order_stock(
                    acc,
                    args.stock,
                    xtconstant.STOCK_SELL,
                    args.volume,
                    xtconstant.FIX_PRICE,
                    limit_price,
                    "qb_ma_demo",
                    "ma_sell",
                )
                print(f"[ORDER] 发出卖出委托, order_id={str(oid)}")
        else:
            print("[INFO] 当前无交易触发条件。")

        if args.live_order:
            time.sleep(2)
    finally:
        trader.stop()


if __name__ == "__main__":
    main()
