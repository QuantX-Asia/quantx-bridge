<p align="center">
  <img src="assets/quantx-bridge-wordmark.png" alt="QuantX Bridge" width="320" />
</p>

<h1 align="center">QuantX Bridge (QB)</h1>

<p align="center">
  <strong>Connect External Python (VS Code / PyCharm / Cursor) to Local China A-Share QMT with One Line of Code</strong>
</p>

<p align="center">
  <a href="README.md">中文文档</a> ·
  <a href="https://license.quantx.asia/qb/QuantXBridge.zip">Download Windows Installer (v1.2.14)</a> ·
  <a href="https://quantx.asia/products/quantx-bridge/">Official Website</a> ·
  <a href="https://quantx.asia/docs/qb/">Online Docs</a> ·
  <a href="docs/api-compatibility.md">API Matrix</a>
</p>

---

**QuantX Bridge (QB)** is a Windows desktop bridge for quantitative researchers trading China A-shares with standard QMT terminals. By adding a single line — `import quantx_bigqmt.auto` — at the top of your script, your existing external Python code (`xtquant`, `xtdata`, `XtQuantTrader`, `StockAccount`) communicates transparently with your local QMT client without rewriting imports or modifying broker binaries.

> **Repository Scope**: This repository hosts official release notes, compatibility tables, troubleshooting guides, and runnable Python examples (MIT licensed). The QuantX Bridge desktop application itself is closed-source commercial software with a **7-day free trial** (no auto-renewal, 7-day full refund).

## Key Highlights

- **One-Line Integration**: Keep your existing `from xtquant import xtdata` and `XtQuantTrader` code intact — just prepend `import quantx_bigqmt.auto`.
- **Modern Python Ecosystem**: Run Python 3.8–3.12 in VS Code, PyCharm, Cursor, or AI coding workflows with any scientific/ML packages.
- **No Process Injection**: Uses local encrypted named-pipe IPC without injecting into or patching the QMT terminal. Never asks for your trading password.
- **Verified Stability & Throughput (v1.2.14)**:
  - ~**5 ms** local timer-mode bridge ping
  - **1.78 s** warm full scan of CSI 300 1-minute bars (72,300 bars, 168.7 stocks/s) via `get_market_data_ex`
  - **76.6 ms** idempotent SQLite WAL save for 72,300 bars ([`examples/02_fetch_1m_sqlite.py`](examples/02_fetch_1m_sqlite.py))
  - Automatic order/trade receipt replay on reconnect (up to 2,000 events / 4 MB per channel, explicit `SDK_RECEIPT_GAP` notice if exceeded)
- **Honest Compatibility Disclosure**: 68 `xtdata` functions, 45 `XtQuantTrader` methods, and 11 callbacks supported in v1.2.14; unsupported categories (futures/options, L2-1000, bank transfers, smart algos) are explicitly listed in [API Compatibility](docs/api-compatibility.md).

## Quick Start

1. Download the official Windows package: [QuantXBridge.zip (v1.2.14)](https://license.quantx.asia/qb/QuantXBridge.zip)
   - SHA-256: `060dfd61df17fb639d590bf4d5c11c787c4553a5a0d4879dee25f145cb0caeb6`
2. Install as a standard user (do not run Setup as Administrator), activate a 7-day trial, copy the built-in bridge script into your logged-in QMT terminal, and click **Start** in QuantX Bridge.
3. Run a read-only check in your external Python script:

```python
import quantx_bigqmt.auto
from xtquant import xtdata

xtdata.download_history_data("000001.SZ", period="1d", incrementally=True)
bars = xtdata.get_market_data_ex(
    ["open", "high", "low", "close", "volume"],
    ["000001.SZ"],
    period="1d",
    count=5,
)
print(bars["000001.SZ"])
```

See [examples/](examples/) for full runnable scripts, [docs/api-compatibility.md](docs/api-compatibility.md) for the complete function matrix, and [docs/faq.md](docs/faq.md) for troubleshooting.

## Support & Links

- Website: [https://quantx.asia/products/quantx-bridge/](https://quantx.asia/products/quantx-bridge/)
- Documentation: [https://quantx.asia/docs/qb/](https://quantx.asia/docs/qb/)
- Issue Tracker: [GitHub Issues](https://github.com/QuantX-Asia/quantx-bridge/issues)
- Support WeChat (for 7-day trial code): `muber-` (note `GitHub`)

## Disclaimer

QuantX Bridge and all scripts/docs in this repository are strictly for quantitative technology research and engineering study. Nothing here constitutes investment advice or return guarantees. Always test thoroughly on a simulated account first.
