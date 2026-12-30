"""
QuantX Bridge (QB) 1 分钟 K 线高速采集与落盘工具
- 使用 QB 推荐的 get_market_data_ex + 不复权 (dividend_type="none") 分批拉取
- 内置失败自动重试 + 拆半兜底 + 基础数据展开清洗
- 默认落盘至 SQLite WAL（主键 (code, time) 自动去重、幂等增量更新），同时支持 per_csv / merged_csv / gz_csv

真机实测参考（v1.2.14）：
- 热态扫沪深 300（72,300 根 1m K 线）约 1.78 s（168.7 股/秒）
- SQLite WAL 增量落盘约 76.6 ms
"""

import argparse
import csv
import gzip
import os
import sqlite3
import sys
import time
from typing import Dict, List, Optional, Tuple

import quantx_bigqmt.auto  # noqa: F401  必须放在 xtquant 导入之前
from xtquant import xtdata

FIELDS = ["time", "open", "high", "low", "close", "volume", "amount"]


def init_sqlite(db_path: str) -> sqlite3.Connection:
    os.makedirs(os.path.dirname(os.path.abspath(db_path)), exist_ok=True)
    conn = sqlite3.connect(db_path, timeout=30.0)
    conn.execute("PRAGMA journal_mode=WAL")
    conn.execute("PRAGMA synchronous=NORMAL")
    conn.execute("PRAGMA temp_store=MEMORY")
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS kline_1m (
            code TEXT NOT NULL,
            time INTEGER NOT NULL,
            open REAL,
            high REAL,
            low REAL,
            close REAL,
            volume REAL,
            amount REAL,
            PRIMARY KEY (code, time)
        ) WITHOUT ROWID
        """
    )
    conn.commit()
    return conn


def iter_clean_rows(data_dict: Dict) -> Tuple[int, int, List[Tuple]]:
    """展开 dict / DataFrame 结构并做轻量清洗，返回 (有效股数, 有效 K 线数, rows 列表)。"""
    valid_stocks = 0
    rows: List[Tuple] = []
    for code, d in (data_dict or {}).items():
        if d is None:
            continue
        if isinstance(d, dict):
            ts = d.get("time") or []
            n = len(ts)
            if n == 0:
                continue
            o = d.get("open") or [0.0] * n
            h = d.get("high") or [0.0] * n
            l = d.get("low") or [0.0] * n
            c = d.get("close") or [0.0] * n
            v = d.get("volume") or [0.0] * n
            a = d.get("amount") or [0.0] * n
            valid_stocks += 1
            for i in range(n):
                rows.append((code, int(ts[i]), float(o[i]), float(h[i]), float(l[i]), float(c[i]), float(v[i]), float(a[i])))
        elif hasattr(d, "empty") and not d.empty:
            # 兼容安装了 pandas 时返回 DataFrame 的场景
            valid_stocks += 1
            for row in d[FIELDS].itertuples(index=False, name=None):
                rows.append((code, int(row[0]), float(row[1]), float(row[2]), float(row[3]), float(row[4]), float(row[5]), float(row[6])))
    return valid_stocks, len(rows), rows


def fetch_chunk_with_retry(
    codes: List[str],
    count: int,
    start_time: str,
    end_time: str,
    dividend_type: str,
    retries: int = 3,
) -> Dict:
    last_err = None
    for attempt in range(1, retries + 1):
        try:
            kwargs = {
                "field_list": FIELDS,
                "stock_list": codes,
                "period": "1m",
                "dividend_type": dividend_type,
            }
            if start_time or end_time:
                kwargs["start_time"] = start_time
                kwargs["end_time"] = end_time
            else:
                kwargs["count"] = count
            res = xtdata.get_market_data_ex(**kwargs)
            if isinstance(res, dict):
                return res
            raise RuntimeError(f"Unexpected response type: {type(res).__name__}")
        except Exception as exc:
            last_err = exc
            if attempt < retries:
                time.sleep(0.3 * attempt)

    # 整批失败时自动拆半兜底，防止单只异常标的拖垮整批
    if len(codes) > 1:
        mid = len(codes) // 2
        left = fetch_chunk_with_retry(codes[:mid], count, start_time, end_time, dividend_type, retries=2)
        right = fetch_chunk_with_retry(codes[mid:], count, start_time, end_time, dividend_type, retries=2)
        left.update(right)
        return left

    print(f"[WARN] 标的 {codes[0]} 拉取失败: {last_err}", file=sys.stderr)
    return {}


def save_rows(
    fmt: str,
    out_path: str,
    rows: List[Tuple],
    conn: Optional[sqlite3.Connection] = None,
) -> float:
    t0 = time.perf_counter()
    if fmt == "sqlite":
        assert conn is not None
        with conn:
            conn.executemany(
                "INSERT OR REPLACE INTO kline_1m VALUES (?,?,?,?,?,?,?,?)",
                rows,
            )
    elif fmt == "per_csv":
        os.makedirs(out_path, exist_ok=True)
        grouped: Dict[str, List[Tuple]] = {}
        for r in rows:
            grouped.setdefault(r[0], []).append(r[1:])
        for code, rlist in grouped.items():
            fpath = os.path.join(out_path, f"{code}.csv")
            with open(fpath, "w", newline="", encoding="utf-8") as f:
                w = csv.writer(f)
                w.writerow(FIELDS)
                w.writerows(rlist)
    elif fmt == "merged_csv":
        os.makedirs(os.path.dirname(os.path.abspath(out_path)), exist_ok=True)
        write_header = not os.path.exists(out_path) or os.path.getsize(out_path) == 0
        with open(out_path, "a", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            if write_header:
                w.writerow(["code"] + FIELDS)
            w.writerows(rows)
    elif fmt == "gz_csv":
        os.makedirs(os.path.dirname(os.path.abspath(out_path)), exist_ok=True)
        with gzip.open(out_path, "at", newline="", encoding="utf-8", compresslevel=1) as f:
            w = csv.writer(f)
            w.writerows(rows)
    return (time.perf_counter() - t0) * 1000.0


def main() -> None:
    parser = argparse.ArgumentParser(description="QuantX Bridge 1 分钟 K 线高速采集工具")
    parser.add_argument("--sector", default="沪深300", help="板块名，例如 沪深300 / 沪深A股")
    parser.add_argument("--codes", default="", help="逗号分隔的自定义标的，如 000001.SZ,600519.SH（优先于 --sector）")
    parser.add_argument("--limit", type=int, default=0, help="限制最多采集前 N 只股票（0=全部）")
    parser.add_argument("--count", type=int, default=241, help="按条数拉取（默认 241 = 1 个交易日）")
    parser.add_argument("--start-time", default="", help="开始日期时间，例如 20261224")
    parser.add_argument("--end-time", default="", help="结束日期时间，例如 20261225")
    parser.add_argument("--dividend", default="none", choices=["none", "front", "back", "front_ratio", "back_ratio"])
    parser.add_argument("--batch-size", type=int, default=50, help="每批拉取股数（推荐 50~100）")
    parser.add_argument("--download-first", action="store_true", help="拉取前先调用 download_history_data2 补齐历史")
    parser.add_argument("--format", default="sqlite", choices=["sqlite", "per_csv", "merged_csv", "gz_csv"])
    parser.add_argument(
        "--out",
        default="./data/kline_1m.sqlite3",
        help="输出路径（sqlite/merged_csv/gz_csv 为文件路径，per_csv 为目录路径）",
    )
    args = parser.parse_args()

    if args.codes.strip():
        stock_list = [c.strip() for c in args.codes.split(",") if c.strip()]
    else:
        stock_list = list(xtdata.get_stock_list_in_sector(args.sector) or [])
    if args.limit > 0:
        stock_list = stock_list[: args.limit]
    if not stock_list:
        print("[ERROR] 股票池为空，请检查 QuantX Bridge 连接或板块名称。", file=sys.stderr)
        sys.exit(1)

    if args.dividend != "none":
        print(
            f"[TIP] 当前使用 dividend={args.dividend}，QMT 端实时复权耗时约为不复权(none)的 65 倍，"
            f"大批量采集建议改为 --dividend none。",
            flush=True,
        )

    if args.download_first and args.start_time:
        t_dl = time.perf_counter()
        print(f"[INFO] 正在补充下载 {len(stock_list)} 只标的 1m 历史数据...", flush=True)
        xtdata.download_history_data2(
            stock_list,
            period="1m",
            start_time=args.start_time,
            end_time=args.end_time,
        )
        print(f"[INFO] 补充下载完成，耗时 {time.perf_counter() - t_dl:.2f}s", flush=True)

    conn = init_sqlite(args.out) if args.format == "sqlite" else None
    if args.format in ("merged_csv", "gz_csv") and os.path.exists(args.out):
        os.remove(args.out)

    total_batches = (len(stock_list) + args.batch_size - 1) // args.batch_size
    total_valid_stocks = 0
    total_bars = 0
    total_fetch_ms = 0.0
    total_save_ms = 0.0
    t_all0 = time.perf_counter()

    for b_idx in range(total_batches):
        chunk = stock_list[b_idx * args.batch_size : (b_idx + 1) * args.batch_size]
        t_f0 = time.perf_counter()
        res = fetch_chunk_with_retry(
            chunk,
            count=args.count,
            start_time=args.start_time,
            end_time=args.end_time,
            dividend_type=args.dividend,
        )
        fetch_ms = (time.perf_counter() - t_f0) * 1000.0
        valid_stocks, bar_cnt, rows = iter_clean_rows(res)
        save_ms = save_rows(args.format, args.out, rows, conn=conn) if rows else 0.0

        total_valid_stocks += valid_stocks
        total_bars += bar_cnt
        total_fetch_ms += fetch_ms
        total_save_ms += save_ms
        print(
            f"  [Batch {b_idx+1:2d}/{total_batches}] stocks={valid_stocks}/{len(chunk)} "
            f"bars={bar_cnt:5d} | fetch={fetch_ms:6.1f}ms | save={save_ms:5.1f}ms",
            flush=True,
        )

    wall_s = max(time.perf_counter() - t_all0, 1e-6)
    if conn is not None:
        db_rows = conn.execute("SELECT COUNT(*) FROM kline_1m").fetchone()[0]
        db_codes = conn.execute("SELECT COUNT(DISTINCT code) FROM kline_1m").fetchone()[0]
        conn.close()
        db_info = f" | DB 累计: {db_codes} 股 / {db_rows} 根"
    else:
        db_info = ""

    print(
        f"\n[DONE] 采集完成: {total_valid_stocks}/{len(stock_list)} 股, {total_bars} 根 1m K 线 | "
        f"总耗时={wall_s:.2f}s (拉取={total_fetch_ms/1000:.2f}s, 保存={total_save_ms/1000:.2f}s) | "
        f"速度={total_valid_stocks/wall_s:.1f} 股/秒{db_info}"
    )
    print(f"[OUT] {os.path.abspath(args.out)}")


if __name__ == "__main__":
    main()
