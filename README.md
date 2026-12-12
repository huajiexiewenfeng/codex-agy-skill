# 在 Codex 里用 Gemini 4 Neon 写稿

在本机 Codex 对话里输入 `$agy`，让 Gemini 写第一稿，下一轮照常说“保留开头，缩短第二段”。Codex 负责组织素材和交付文件，Python 脚本通过 Google Antigravity CLI（`agy`）把文字交给 Gemini。Codex 的主模型保持原样。

## 开始前

- 需要能执行本机命令的 Codex、Python 3.9+ 和已登录的 Antigravity CLI。脚本只用 Python 标准库，依赖 Unix 的 `fcntl`。在 macOS 上验证，原生 Windows 暂不支持。
- 按 [Google 安装指南](https://antigravity.google/docs/getting-started/?tab=cli) 安装 **Antigravity CLI**。在终端依次运行以下命令，已有登录可跳过第二行。

```sh
agy --version
agy login
agy models
```

确认列表里有 `gemini-4-neon-high`。这是本技能的新稿默认值。可用模型由你的 Google 账号决定，详见 [Google 的模型说明](https://antigravity.google/docs/models/)。若没有它，可指定列表里已有的其他完整 ID。安装技能不会赋予模型权限。

## 安装

先查看 [技能说明](skills/agy/SKILL.md) 和 [脚本](skills/agy/scripts/agy.py)，然后把下面两行一起发给 Codex。

```text
$skill-installer 请安装这个 GitHub 目录里的 agy 技能
https://github.com/huajiexiewenfeng/codex-agy-skill/tree/main/skills/agy
```

也可下载本仓库，将 `skills/agy` 整个目录放到 `~/.agents/skills/agy`，确认里面直接有 `SKILL.md`。两种方式选一种，避免同名技能重复。新开 Codex 对话，未识别时重启 Codex。详见 [Codex 技能文档](https://learn.chatgpt.com/docs/build-skills)。

## 试一次

在同一条 Codex 对话里分两次发送。以下是给 Codex 的话，不要粘到终端。

```text
$agy 用 Gemini 4 Neon High 写一则 60 字以内的社区旧书交换通知。周日下午三点，桂花树下，每人带一本书。稿名叫“换书”。请附上模型 ID 和版本号。
```

```text
$agy 续改“换书”，把地点改到一楼大厅，保留原来的时间和带书要求。请附上版本号，核对是否沿用了原会话。
```

- **选模型**　例如“用 Neon XHigh 再润色这篇”。新稿默认 `gemini-4-neon-high`，续改沿用上次成功使用的模型。
- **切换稿件**　同一条 Codex 对话可以保存多篇稿。用稿名指定旧稿，忘了名字可以说“请用 agy 列出本对话的稿件”。换一条 Codex 对话会有独立的稿件记录。
- **核对结果**　成功时脚本返回 `model`、`resumed`、`version` 和本机文件路径等信息。新稿通常为 `false` 和 `1`。第一次续改应为 `true` 和 `2`，并且两次返回的 AGY 会话 ID 一致。模型字段记录的是脚本请求的 ID。
- **导出**　请 Codex 将确认版另存到项目目录。原始版本保存在 `~/.local/state/codex-agy/` 下，卸载技能不会自动删除这些文件。

## 命令行里用 codex exec 时

日常在 Codex 对话框发送 `$agy` 提示词就好。如果你用脚本执行 `codex exec`，留意它默认使用只读沙箱。写稿需要运行本机命令、联网，并写入 AGY 会话目录和本技能的稿件目录。

在 Mac 上试写同一条摘要时，默认的非交互调用能找到技能，但权限请求未通过。改用 `codex exec --approve-for-me` 后，命令交给自动审批，成功取得 `gemini-4-neon-high` 的第 1 版摘要。这是本机测试结果，权限仍由你的环境决定。先查看 [Codex 非交互模式说明](https://learn.chatgpt.com/docs/non-interactive-mode)，按任务需要选择权限。

## 常见问题

| 现象 | 检查办法 |
| --- | --- |
| 终端能用，Codex 找不到 agy | 请 Codex 执行 `agy --version`。检查启动环境中的 PATH 和 `~/.local/bin/agy`。 |
| 提示缺少 Codex 线程标识 | 在本地 Codex 对话里让它调用技能。普通终端可跑 `agy models`，稿件操作需要 Codex 提供线程标识。 |
| 超时或找不到稿件 | 先请 Codex 检查本对话的稿件列表和上次调用结果，确认原任务状态后再决定是否重试。 |

## 数据范围

发给 Gemini 的文字会经过 Google 服务并使用相应账号的额度。只提供允许外发的素材，不要包含密钥或客户隐私。脚本使用独立工作目录、标准输入和 AGY 的沙箱选项，并要求模型只返回文本。这些做法不能保证外部工具永远无法访问其他数据。分享调用截图前请遮去路径、账号和会话标识。

[了解 AGY 的非交互调用](https://antigravity.google/docs/cli/headless/) · [查看技能完整用法](skills/agy/SKILL.md)
