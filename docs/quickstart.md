# 快速开始与配置指南

本文说明如何从零安装 QuantX Bridge（v1.2.15），完成大 QMT 桥接配置，并在 VS Code / PyCharm / Cursor 等外部 Python 环境中跑通第一个只读查询。

## 环境要求

- **操作系统**：Windows 10 / 11（64 位）
- **交易终端**：已安装并登录的券商标准版大 QMT（支持模拟盘或实盘账户）
- **Python 版本**：外部策略环境推荐使用 Python **3.8 – 3.12**（也可使用 QB 内置的「自动创建」独立环境）

## 第一步：下载并安装 QuantX Bridge

1. 从官方固定链接下载压缩包：
   - 下载地址：[https://license.quantx.asia/qb/QuantXBridge.zip](https://license.quantx.asia/qb/QuantXBridge.zip)
   - 当前版本：`v1.2.15`（内置 QMT Runtime `1.2.18`）
   - SHA-256：`4bf9ca8bcbea9ee28ecf08eec1550e4748ff52afb76c7a95c3c06a7e1f0e0a3c`
2. 解压压缩包，双击运行其中的安装程序完成安装。
   - **注意**：安装和启动 QB 时请使用**普通用户权限直接双击运行**，不要右键“以管理员身份运行”，否则可能导致运行目录权限异常。
   - 安装目录建议保持默认或放在非系统盘的固定目录，避免含特殊字符或网盘同步目录。
3. 前往 [quantx.asia](https://quantx.asia/products/quantx-bridge/) **注册网站账号即可自助领取 7 天免费测试授权码**，在软件内输入授权码完成激活；安装或连接遇到问题可提 [GitHub Issue](https://github.com/QuantX-Asia/quantx-bridge/issues) 或联系客服微信 `muber-`。

## 第二步：在 QB 客户端完成三项配置

打开 QuantX Bridge，进入左侧 **「配置」** 页面：

1. **选择账号与交易模式**
   - 添加并选择已授权的资金账号（模拟或实盘）。
   - 首次联调建议先选「信号模式」或使用模拟账户验证。
2. **复制并运行 QMT 内置桥接策略**
   - 点击 **「复制策略」**，打开已登录的大 QMT 客户端，新建/打开内置 Python 策略并粘贴保存，点击运行。
   - 看到 QB 配置页显示 QMT 策略已识别且版本一致即可。
   - 升级说明：从 `v1.2.14` 在线升级到 `v1.2.15` 后，QMT 内置桥接核心（1.2.18）未改动，桥接策略无需重新粘贴或重跑。
3. **配置外部 Python 环境**
   - 点击 **「自动创建」** 让 QB 一键准备好独立的 Python 策略环境，或点击 **「选择」** 指向你本机已有的虚拟环境。
   - 点击底部 **「保存全部设置并检查」**。

## 第三步：启动通道并在外部 Python 测试

1. 回到 QB **「首页」**，确认 QMT 已连接，点击 **「启动」** 按钮。
2. 切到 **「本地与 AI」** 页面，可以直接：
   - 点击 **「复制解释器路径」**，在 VS Code / PyCharm / Cursor 中选中该 Python 解释器；
   - 或点击 **「用 VS Code 打开」** / **「打开 QB Python 终端」** 快速进入对应环境。
3. 在你的策略脚本**最顶部**（必须位于任何 `xtquant` 导入之前）加入一行：

```python
import quantx_bigqmt.auto
```

4. 运行仓库内置的一键只读自检脚本验证通路（不发单，完全安全）：

```powershell
python examples/01_quick_check.py --account YOUR_ACCOUNT_ID
```

如果终端正常打印了 `000001.SZ` 的最新 Tick、最近 5 根日线、账户资金与持仓统计，说明你的外部 Python 已经成功连上本机大 QMT。

## 配合 AI 编程助手（Cursor / Claude Code / Codex）

直接将 [官方 AI 助手接入提示词](ai-agent-prompt.md) 复制给你的 AI 助手，即可自动定位 QB 独立 Python 环境、配置 VS Code 并遵守交易安全规则。

## 运行环境注意事项

- **代理模式**：如本机使用代理软件，请开启 **TUN 模式**，关闭「系统代理」，否则大 QMT 会停止全部 Python 策略。
- **权限说明**：日常运行请使用普通用户权限；仅在「设置」页主动开启 QMT 自动登录（默认关闭）时才需要管理员权限。

## 下一步

- 查阅全部支持/暂不支持的函数：[接口适配清单](api-compatibility.md)
- 批量采集 1 分钟 K 线并存入 SQLite：运行 [`examples/02_fetch_1m_sqlite.py`](../examples/02_fetch_1m_sqlite.py)
- 遇到连接或报错问题：查看 [常见问题 FAQ](faq.md) 或提 [GitHub Issue](https://github.com/QuantX-Asia/quantx-bridge/issues)
