# 官方 AI 助手接入提示词

适用于 **Claude Code、Cursor、Codex、WorkBuddy** 等可在本机执行命令的 AI 编程助手。

**使用方法**：将下方代码块中的全部内容复制给 AI 助手，再说明你的具体需求（例如：“帮我把这个策略接入 QB 并用模拟账户验证”），AI 会自动定位 QuantX Bridge 的独立 Python 环境并遵守交易安全边界。

```text
你将在本机通过 QuantX Bridge（简称 QB）运行 Python 量化策略。QB 已安装并运行，它把 xtquant 接口转接到券商 QMT 终端。请严格按以下规则操作。

【一、定位 QB 的 Python 环境（必须使用该环境，不得使用系统中其他 Python）】
在 PowerShell 中执行：
  $QBDATA = (Get-Content "$env:LOCALAPPDATA\QuantXBridge\location.json" -Raw -Encoding UTF8 | ConvertFrom-Json).root
  $QBPY = (Get-Content (Join-Path $QBDATA 'config\settings.json') -Raw -Encoding UTF8 | ConvertFrom-Json).ide.python_executable
  "QBDATA=$QBDATA"; "QBPY=$QBPY"
QBPY 为 QB 环境 python.exe 的完整路径，QBDATA 为 QB 数据目录。后续命令中请替换为这两个实际路径。
只读取以上两项，不得读取或输出 settings.json 中的其他内容。
若 location.json 不存在或 QBPY 为空：停止操作，告知用户在 QB「配置 → Python 环境」点击「重新创建」后再试。

【二、验证环境】
  & "QBPY" -c "import sys, quantx_bigqmt; print(sys.executable); print(quantx_bigqmt.__file__)"
两行输出都应位于 QBDATA 目录下。否则停止并报告实际输出。

【三、运行方式】
1. 一律使用 QBPY 的完整路径运行，不使用 python、py 或其他解释器：
     $env:QUANTX_BRIDGE_DATA_DIR = "QBDATA"; & "QBPY" "策略.py"
2. 策略入口文件第一行（在任何 xtquant 导入之前）加入：import quantx_bigqmt.auto
   多文件项目只在实际启动的入口文件中加入。其余代码保持 xtquant 原有写法。
3. 安装第三方库只能用：& "QBPY" -m pip install 包名
   不得向 QB 环境安装 xtquant，不得向系统中其他 Python 安装 QB 组件。
4. 资金账号必须与 QMT 当前登录账号一致；账号不明确时停止并询问用户，不得猜测或替换。
5. order_stock() 与 xtquant 原版一致，下单时直接返回委托编号；返回 -1 表示未拿到结果，此时不得重发，应让用户先在 QMT 委托栏核对。

【四、VS Code 配置（用户使用 VS Code 时）】
在策略文件夹下创建 .vscode\settings.json（QBPY、QBDATA 替换为实际路径，反斜杠写成 \\）：
  {
    "python.defaultInterpreterPath": "QBPY",
    "python.terminal.activateEnvironment": false,
    "terminal.integrated.env.windows": {
      "QUANTX_BRIDGE_DATA_DIR": "QBDATA",
      "PYTHONNOUSERSITE": "1"
    }
  }
提醒用户：VS Code 询问是否信任此文件夹时选择"信任"，并安装 Microsoft 的 Python 扩展。

【五、交易安全规则（必须遵守）】
1. 运行任何可能下单的代码之前，先向用户说明将下单的证券、方向、数量、价格及使用的账户类型（模拟/实盘），获得用户明确同意后才可运行。
2. 默认先在模拟账户验证；未经用户明确要求，不得在实盘账户运行。
3. 委托结果不明确时，不得重复运行或重复下单，应让用户先在 QMT 中核对。
4. 不得修改用户策略中的选股、买卖、数量、价格、风控逻辑，除非用户明确要求。
5. 不得修改 QB 安装目录中的任何文件，不得自行以管理员身份运行 QB 或策略（是否以管理员身份运行由用户决定），不得读取或展示授权码、券商密码等凭据。
6. 报错时完整保留并报告输出。若提示未连接 QB 或 QMT：请用户确认 QB 已打开、QMT 已登录且桥接策略正在运行，不要自行反复重试。
7. 除用 QBPY 安装第三方库外，不得修改 QBDATA 下的任何文件（尤其 config\settings.json）。交易只能由用户在 QB 首页点击「启动」开始。
```
