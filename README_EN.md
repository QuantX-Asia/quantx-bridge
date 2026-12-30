<p align="center">
  <img src="assets/quantx-bridge-wordmark.png" alt="QuantX Bridge" width="320" />
</p>

<h1 align="center">QuantX Bridge (QB)</h1>

<p align="center">
  <strong>Zero-Injection Desktop Bridge Connecting External Python (VS Code / PyCharm / Cursor) to Local China A-Share QMT in One Line of Code</strong>
</p>

<p align="center">
  <a href="README.md">中文文档</a> ·
  <a href="https://license.quantx.asia/qb/QuantXBridge.zip">Download Windows Installer (v1.2.14)</a> ·
  <a href="https://quantx.asia/products/quantx-bridge/">Official Website</a> ·
  <a href="https://quantx.asia/docs/qb/">Online Docs</a> ·
  <a href="docs/comparison.md">Comparison</a> ·
  <a href="docs/api-compatibility.md">API Matrix</a>
</p>

---

**QuantX Bridge (QB)** is a production-focused Windows desktop bridge for quantitative researchers and developers running China A-share strategies on standard QMT terminals. By prepending a single line — `import quantx_bigqmt.auto` — at the top of your script, your existing external Python code (`xtquant`, `xtdata`, `XtQuantTrader`, `StockAccount`) talks to your local QMT client transparently without rewriting imports or injecting into broker processes.

> **Repository Scope**: This repository provides official release notes, technical comparison guides, the complete v1.2.14 API compatibility matrix, troubleshooting FAQs, and runnable Python scripts (MIT licensed). The QuantX Bridge desktop client itself is closed-source commercial software with a **7-day free trial** (no auto-renewal, 7-day full refund).

## Comparison: QuantX Bridge vs. Other External QMT Approaches

| Dimension | **QuantX Bridge (QB v1.2.14)** | Import-Rewrite / Injection Bridges | QMT Built-in Editor |
| --- | --- | --- | --- |
| **Code Changes Needed** | **1 line (`import quantx_bigqmt.auto`)**; keep all `from xtquant import ...` untouched | Must rewrite package imports across files | Must rewrite into built-in `ContextInfo` callbacks |
| **Process Safety & Credentials** | **Zero process injection, no UI hooking, no trading password required**; local encrypted named-pipe IPC | Some tools rely on process injection (e.g., Frida) to auto-fill credentials | Native, but isolated from external tooling |
| **Reconnect Receipt Replay** | **Automatic replay on reconnect** (up to 2,000 events / 4 MB per channel) + explicit `SDK_RECEIPT_GAP` alert | Typically drops callbacks missed during disconnect | In-terminal callbacks only |
| **Latency & Queue Isolation** | **Order priority over heavy queries**; ~**5 ms** local timer-mode ping | Shared loops can stall orders under heavy market data pulls | Heavy pulls block built-in loop |
| **Verified 1-Minute Throughput** | **1.78 s** warm scan of CSI 300 (72,300 1m bars, 168.7 stocks/s); 10-round stress test **0 disconnects** | Varies; rarely publishes reproducible benchmarks | Single-threaded built-in engine |
| **Setup & Upgrade Experience** | **Native Windows GUI**, 1-click isolated Python env, itemized self-check, **no re-paste on routine upgrades** | Manual scripts, env management, port debugging | No bridge needed, poor IDE ergonomics |
| **IDE & AI Coding Support** | First-class support for **VS Code, PyCharm, Cursor, Claude Code, Codex** | Manual interpreter configuration | No external IDE / AI agent workflow |
| **Transparency & Support** | Explicit 92-function support matrix + unsupported list; 7-day free trial + 1-on-1 troubleshooting | Community self-support | Broker support for built-in scripts |

## Quick Start

1. Download the official Windows package: [QuantXBridge.zip (v1.2.14)](https://license.quantx.asia/qb/QuantXBridge.zip)
   - File size: `133,847,501` bytes (~127.6 MB)
   - SHA-256: `060dfd61df17fb639d590bf4d5c11c787c4553a5a0d4879dee25f145cb0caeb6`
2. Install as a standard user (do not run Setup as Administrator), activate a 7-day trial, copy the built-in bridge script into your logged-in QMT terminal, and click **Start** in QuantX Bridge.
3. Verify connectivity with a read-only query:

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

## Pricing & Trial

- **7-Day Free Trial**: Full feature evaluation before deciding.
- **QuantX Bridge Standalone**: ¥79/month · ¥219/quarter · ¥799/year
- **QuantX Pro Membership**: ¥99/month · ¥269/quarter · ¥999/year (includes full QuantX learning library)
- **Policy**: No auto-renewal; full refund within 7 days. See [quantx.asia/products/quantx-bridge/](https://quantx.asia/products/quantx-bridge/#pricing).

## Links & Support

- Website: [https://quantx.asia/products/quantx-bridge/](https://quantx.asia/products/quantx-bridge/)
- Documentation: [https://quantx.asia/docs/qb/](https://quantx.asia/docs/qb/)
- Machine-readable summary: [llms.txt](llms.txt)
- Issue Tracker: [GitHub Issues](https://github.com/QuantX-Asia/quantx-bridge/issues)
- Support WeChat (7-day trial code): `muber-` (note `GitHub`)

## Disclaimer

QuantX Bridge and all scripts/docs in this repository are strictly for quantitative technology research and engineering study. Nothing here constitutes investment advice or return guarantees. Always test thoroughly on a simulated account first.
