<img src="brand/zaine.svg" width="88" height="88" alt="在呢猫头鹰">

# 在呢 · Zaine

今天想和谁聊聊？从十二位人物中选一位请到桌面上，工作间隙聊几句，也可以就这么安静地待着。

**[下载在呢 2.7.24 · Mac](https://github.com/jakobzhao/zaine/releases/download/v2.7.24/Zaine-2.7.24-Mac.pkg)**　·　**[Windows x64 2.7.1](https://github.com/jakobzhao/zaine/releases/download/v2.7.1/Zaine-2.7.1-Windows-x64.exe)**　·　[发布说明和校验值](https://github.com/jakobzhao/zaine/releases/tag/v2.7.24)

> **Mac 首次打开时看到「Apple 无法验证『在呢』是否含有恶意软件」？**
>
> Mac 2.7.24 使用本地签名，未经 Apple 公证。请先点 **完成（Done）**。仅在确认下载自[本项目发布页](https://github.com/jakobzhao/zaine/releases/tag/v2.7.24)、下载文件的 SHA-256 与发布页一致且信任此应用时，才继续操作。
>
> 打开 **系统设置 → 隐私与安全性（System Settings → Privacy & Security）**，向下找到「在呢」，点击 **仍要打开（Open Anyway）**，再按提示确认。此操作只对「在呢」生效。
>
> 如果提示「将损坏你的电脑」「已损坏」或检测到恶意软件，请停止安装。[查看 Apple 安全说明](https://support.apple.com/zh-cn/102445)

**Mac 2.7.24** 支持在人物上方直接提问，也可选用 Claude API。Windows 保持 2.7.1。

## Mac 主动陪伴与 AI 回应

右键人物 → **设置 → 手动提问**。在头像上方输入问题，回车发送，Esc 取消。手动提问不需要辅助功能权限。

![在头像上方提问](docs/question.png)

点击书名可以查看引文资料。点击「演绎」可以了解这一句是预设对白还是 AI 回应。演绎内容并非人物原话。

![引文署名](docs/quote.png)　![演绎署名](docs/reply.png)

### 选择 AI

右键人物 → **设置 → AI 回应**。关闭「优选 AI 生成」后，只在找到相关原文时回应。

- **Apple 本地 AI** 默认开启，无需密钥。需 macOS 26 或更高版本、支持 Apple 智能的 Mac 和可用的中文模型。模型不可用时可使用本地引文。
- **OpenAI 或 Claude** 可以直接粘贴对应平台的 API Key，也能导入密钥文本或含 `OPENAI_API_KEY`、`ANTHROPIC_API_KEY` 的 .env 文件。密钥按接口分别保存在 Mac 钥匙串。API 单独计费，聊天订阅不含 API 额度。
- 其他兼容 Chat Completions 的 HTTPS 服务仅用于手动提问。手动发送会附带人物提示和最近两轮手动对话。

<details>
<summary>查看 AI 设置</summary>

![OpenAI 设置](docs/ai-reply.png)

</details>

### 让桌面人物在你打字时回应

1. 右键人物开启主动陪伴。在「系统设置 → 隐私与安全性 → 辅助功能」（System Settings → Privacy & Security → Accessibility）允许「在呢」。在已允许的应用中输入完整句子，停顿片刻。
2. 如需云端自动回应，在「AI 回应」中选择 OpenAI 或 Claude，开启「优选 AI 生成」，核对应用列表，勾选允许自动回应并点击「保存并授权」。从空白输入框开始编辑，**完整输入内容（包括尚未发送的草稿）、人物提示和最多两条近期人物回应会自动提交给所选服务，不再逐条确认，可能产生费用**。浏览器授权覆盖所有网页。取消勾选并保存即可撤销。
3. 输入时头像下方显示三个点，生成时显示黄色星星。右键人物可暂停主动陪伴，重启后保留暂停状态。

主动陪伴通过 macOS 辅助功能读取获准前台应用中当前聚焦的短文本框。超过约 600 个字的内容会跳过。浏览器授权涉及各标签页。应用会跳过能识别的密码框、网址和敏感内容，过滤无法覆盖所有情况。编辑隐私信息前请暂停，屏幕上的回应可能被旁人看到。微信等应用的部分输入框不会向系统提供文字，立即发送也可能来不及识别。此时可使用「手动提问」。

## Windows 2.7.1

Windows 保留「一键连接 AI」和原有功能。[查看 Claude Desktop 和 ChatGPT 的连接步骤及移除方法](MCP.md)。Mac 2.7.24 使用上面的「AI 回应」设置。

## 人物馆

赵教授常驻。右键打开「人物馆」，选择「请到桌面」，下载后点「换你陪我」。已请来的伙伴可以离线使用。「刷新目录」查看新朋友和更新，点「更新内容」只补齐需要的素材。

## 第一次见面

Mac 版适用于 macOS 13 及以上，支持 Apple 芯片和 Intel。退出旧版，双击 PKG 安装到「应用程序」。也可下载 [Mac ZIP](https://github.com/jakobzhao/zaine/releases/download/v2.7.24/Zaine-2.7.24-Mac.zip)，解压后将「在呢.app」拖进「应用程序」。从「赵教授」或「在呢」本机预览版首次迁移需要手动安装。

通过人物馆可以导入本地人物包或公开 HTTPS 链接。导入前请核对来源。

**Windows x64**　需 .NET Framework 4.8。退出旧版，下载并双击 EXE。程序需手动更新，未做 Authenticode 签名。

## 十二位桌面伙伴

- **叔本华**　聊独处、幸福、读书和写作。引文据 T. Bailey Saunders 英译本转译。
- **罗素**　聊怀疑、工作、自由和爱。引文选自《哲学问题》《政治理想》等著作。

两位新朋友各有 9 张插画、16 条附出处的译文。右键打开「人物馆」→「刷新目录」→「请到桌面」。已有人物馆的用户无需重新安装。

- **赵教授**　日常、工作、旅行、学术、人生和情感。Mac 版可在漫画与真人形象间切换，查看论文摘要和原文链接。[华盛顿大学 Humanistic GIS Lab 论文集](https://hgis.csde.washington.edu/publications/)
- **段义孚**　20 句原文中译和生活提醒。点击书名查看英文、书目和来源，间接引文注明转引。人物插画为 AI 辅助创作。

- **福柯**　从日常生活聊到权力、自我和友谊。
- **波伏娃、苏东坡、尼采、鲁迅、庄子、马克思、大卫·哈维**　七位人物共 63 张插画。导读和例子供阅读参考。

Mac 版右键菜单保留「鼓励我一下」「你怎么看？」和「我的收藏」。

轻点发顶或眼镜、悬停、拖动都能互动。右键可以选择话题和查找对白。「设置」里可以关闭悬停或暂停提醒。用机时长在本机按空闲时间估算。

## 更新与旧版

Mac 2.7.24 暂未通过自动更新推送，[2.6.0 及其签名清单](https://github.com/jakobzhao/zaine/releases/tag/v2.6.0)仍可用。

在呢 Mac 版默认每天检查[签名更新清单](https://github.com/jakobzhao/zaine/releases/latest/download/zaine-mac.json)，可在「设置 → 软件更新」里更改更新源或开启自动安装。安装前核验 Ed25519 清单签名、应用标识、版本、安装包大小、SHA-256 与本地代码签名。

赵教授的[文字库](data/README.md)可独立同步。Mac 与 Windows 版均支持按需下载及更新人物包。

[赵教授 1.4.1 历史版本](https://github.com/jakobzhao/zaine/releases/tag/v1.4.1)保留独立下载和原有更新清单。

本仓库用于分发安装包、文字库和更新清单。签名私钥、完整旅行讲稿和论文 PDF 不随仓库发布。
