# 在 Codex 里调用 Gemini 4 Neon

我平时最常用 `$agy` 写稿。你也可以把一段代码、一份方案或一小段脱敏数据交给 Gemini，让它找反例、提修改建议，或者指出还缺哪些证据。Codex 继续使用原来的主模型。

## 谁负责哪一步

在本地 Codex 对话里说清任务和允许外发的材料。Codex 选取相关文字，技能通过本机登录的 Google Antigravity CLI（`agy`）向 Gemini 发起请求，保存回复并记住会话，方便下一轮追问。

- **Gemini 负责分析和生成内容。** 当前技能明确要求它只处理收到的文字，不调用工具、不上网查资料、不读写项目文件、不执行命令。
- **Codex 负责实际操作。** 需要查文档、读取项目、修改文件或运行测试时，由 Codex 在已有授权范围内完成。请把 Gemini 的建议和实际验证结果分开看。

本机运行的是命令行工具，发给 Gemini 的材料会经过 Google 服务，使用相应账号的额度。只传允许外发的内容，先去掉密钥、客户信息和无关上下文。

## 开始前

- 需要能运行本机命令、联网和保存文件的 Codex、Python 3.9+ 和已登录的 Antigravity CLI。脚本只用 Python 标准库。原生 Windows 使用 `msvcrt` 锁定稿件，macOS 和 Linux 使用 `fcntl`。
- 按 [Google 安装指南](https://antigravity.google/docs/getting-started/?tab=cli) 安装 **Antigravity CLI**。在终端依次运行以下命令，已有登录可跳过第二行。

```sh
agy --version
agy login
agy models
```

确认列表里有 `gemini-4-neon-high`。这是本技能新任务的默认模型。可用模型由你的 Google 账号决定，详见 [Google 的模型说明](https://antigravity.google/docs/models/)。若没有它，可指定列表里已有的其他完整 ID。安装技能不会赋予模型权限。

## 安装

先查看 [技能说明](skills/agy/SKILL.md) 和 [脚本](skills/agy/scripts/agy.py)，然后把下面两行一起发给 Codex。

```text
$skill-installer 请安装这个 GitHub 目录里的 agy 技能
https://github.com/huajiexiewenfeng/codex-agy-skill/tree/main/skills/agy
```

也可下载本仓库，将 `skills/agy` 整个目录放到 `~/.agents/skills/agy`，确认里面直接有 `SKILL.md`。两种方式选一种，避免同名技能重复。新开 Codex 对话，未识别时重启 Codex。详见 [Codex 技能文档](https://learn.chatgpt.com/docs/build-skills)。

## 可以直接复制的例子

### 让 Gemini 挑出代码里的错，让 Codex 验证

把下面整段发给 Codex。这个例子只需要一条规则和一个小函数。

```text
$agy 请让 Gemini 4 Neon High 审查下面的 Python 函数。
规则是每页 10 条记录，记录数 n 为非负整数，没有记录时返回 0 页。
def pages(n):
    return n // 10 + 1

请 Gemini 给出一个非零反例和只用整数运算的修复建议。
再由 Codex 在本机验证建议，逐个检查 n 从 0 到 10000 的结果，
与 len(range(0, n, 10)) 对照，分开报告模型建议和实际测试结果。
```

这次实测，Neon 指出了 `n = 10` 的情况。10 条记录刚好一页，原公式却算出两页。它建议改成 `return (n + 9) // 10`。Codex 在本机核对了 10,001 个输入，修正后的结果全部符合这条规则。

[验证脚本](examples/check_pages.py) 只依赖 Python 3。想单独检查这两个公式，可以下载仓库，在仓库根目录执行下面的命令。这一步只测试公式，不调用模型。

```sh
python3 examples/check_pages.py
```

### 评审方案和分析数据

下面两条是其他用法示例。实际使用时，附上允许分享的资料。

```text
$agy 请评审下面这份数据库迁移方案。假设切换到一半必须回滚，
指出哪些步骤可能丢数据，给出三条上线前应验证的假设。
```

```text
$agy 只看我贴出的脱敏汇总表。把能直接从数字得出的结论和需要补证据的猜测分开，
再告诉我，判断转化率下降的原因还缺哪两列数据。
```

### 写稿和续改

在同一条 Codex 对话里分两次发送。以下是给 Codex 的话，不要粘到终端。

```text
$agy 用 Gemini 4 Neon High 写一则 60 字以内的社区旧书交换通知。周日下午三点，桂花树下，每人带一本书。稿名叫“换书”。请附上模型 ID 和版本号。
```

```text
$agy 续改“换书”，把地点改到一楼大厅，保留原来的时间和带书要求。请附上版本号，核对是否沿用了原会话。
```

## 在不同任务之间切换

脚本沿用了写作时的“稿名”字段。做代码审查时，也可以给这次分析起个名字，例如“分页检查”。在同一条 Codex 对话里说“用 `$agy` 接着问‘分页检查’，如果每页条数也可变，还要检查哪些情况？”即可追问。

- **选模型**　例如“用 Neon XHigh 再润色这篇”。新任务默认 `gemini-4-neon-high`，追问沿用上次成功使用的模型。
- **切换稿件**　同一条 Codex 对话可以保存多篇稿。用稿名指定旧稿，忘了名字可以说“请用 agy 列出本对话的稿件”。换一条 Codex 对话会有独立的稿件记录。
- **核对结果**　成功时脚本返回 `model`、`resumed`、`version` 和本机文件路径等信息。新任务通常为 `false` 和 `1`。第一次续改应为 `true` 和 `2`，并且两次返回的 AGY 会话 ID 一致。模型字段记录的是脚本请求的 ID。
- **导出**　请 Codex 将确认版另存到项目目录。原始版本保存在 `~/.local/state/codex-agy/` 下，卸载技能不会自动删除这些文件。

## 命令行里用 codex exec 时

日常在 Codex 对话框发送 `$agy` 提示词就好。如果你用脚本执行 `codex exec`，留意它默认使用只读沙箱。调用模型和保存回复需要运行本机命令、联网，并写入 AGY 会话目录和本技能的本地存储目录。

在 Mac 上试写同一条摘要时，默认的非交互调用能找到技能，但权限请求未通过。改用 `codex exec --approve-for-me` 后，命令交给自动审批，成功取得 `gemini-4-neon-high` 的第 1 版摘要。这是本机测试结果，权限仍由你的环境决定。先查看 [Codex 非交互模式说明](https://learn.chatgpt.com/docs/non-interactive-mode)，按任务需要选择权限。

## 常见问题

| 现象 | 检查办法 |
| --- | --- |
| 终端能用，Codex 找不到 agy | 请 Codex 执行 `agy --version`。检查启动环境中的 PATH 和 `~/.local/bin/agy`。 |
| 提示缺少 Codex 线程标识 | 在本地 Codex 对话里让它调用技能。普通终端可跑 `agy models`，稿件操作需要 Codex 提供线程标识。 |
| 超时或找不到稿件 | 先请 Codex 检查本对话的稿件列表和上次调用结果，确认原任务状态后再决定是否重试。 |

## 数据范围

脚本使用独立工作目录、标准输入和 AGY 的沙箱选项，并要求模型只返回文本。这些做法不能保证外部工具永远无法访问其他数据。分享调用截图前请遮去路径、账号和会话标识。

[了解 AGY 的非交互调用](https://antigravity.google/docs/cli/headless/) · [查看技能完整用法](skills/agy/SKILL.md)
