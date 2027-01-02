<img src="brand/zaine.svg" width="88" height="88" alt="在呢猫头鹰">

# 在呢 · Zaine

今天想和谁聊聊？从十二位人物中选一位请到桌面上，工作间隙聊几句，也可以就这么安静地待着。

**[下载在呢 2.7.2 · Mac](https://github.com/jakobzhao/zaine/releases/download/v2.7.2/Zaine-2.7.2-Mac.zip)**　·　**[Windows x64 2.7.1](https://github.com/jakobzhao/zaine/releases/download/v2.7.1/Zaine-2.7.1-Windows-x64.exe)**　·　[发布说明和校验值](https://github.com/jakobzhao/zaine/releases/tag/v2.7.2)

> **Mac 首次打开时看到「Apple 无法验证『在呢』是否含有恶意软件」？**
>
> Mac 2.7.2 使用本地签名，未经 Apple 公证。请先点 **完成（Done）**。仅在确认下载自[本项目发布页](https://github.com/jakobzhao/zaine/releases/tag/v2.7.2)、ZIP 的 SHA-256 与发布页一致且信任此应用时，才继续操作。
>
> 打开 **系统设置 → 隐私与安全性**，向下找到「在呢」，点击 **仍要打开（Open Anyway）**，再按提示确认。此操作只对「在呢」生效。
>
> 如果提示「将损坏你的电脑」「已损坏」或检测到恶意软件，请停止安装。[查看 Apple 安全说明](https://support.apple.com/zh-cn/102445)

**Mac 2.7.2 修复小尺寸图标显示，Windows 保持 2.7.1。请手动安装。** 请先退出旧版。下载对应系统的程序即可，无需另外安装 Python 或 MCP 连接包。

## 一键连接 AI

右键点桌面人物，选择「一键连接 AI」。

- **Claude Desktop**　先安装并登录 Claude Desktop。点选后，在呢会写入本机配置并开启接收。完全退出并重开 Claude Desktop 即可试聊。已有手动配置的同名工具会保留。
- **ChatGPT**　选择「打开对话」，在 ChatGPT 中粘贴并发送人物提示词。普通对话可复制一句回应，再选「设置 → AI 思想陪伴 → 显示复制的短句」。自动回传需要工作区支持 Secure MCP Tunnel 和发言工具。

[查看连接步骤、权限与移除方法](MCP.md) · [上一个版本 2.7.0](https://github.com/jakobzhao/zaine/releases/tag/v2.7.0)

在呢不会监听键盘或读取输入框。AI 发言标注为演绎，屏幕旁的人也能看到。选择「陪我安静一会儿」可暂停。不使用 AI 的朋友只需下载对应系统的程序。

## 人物馆

赵教授常驻。右键打开「人物馆」，选择「请到桌面」，下载后点「换你陪我」。已请来的伙伴可以离线使用。「刷新目录」查看新朋友和更新，点「更新内容」只补齐需要的素材。新写的陪伴语单独标注 AI 嘴替。

## 第一次见面

Mac 版适用于 macOS 13 及以上，支持 Apple 芯片和 Intel。退出旧版，解压 ZIP，将「在呢.app」拖进「应用程序」后打开。从「赵教授」或「在呢」本机预览版首次迁移需要手动安装。

通过人物馆可以导入本地人物包或公开 HTTPS 链接。导入前请核对来源。

**Windows x64**　需 .NET Framework 4.8。退出旧版，下载并双击 EXE。程序需手动更新，未做 Authenticode 签名。

## 十二位桌面伙伴

- **叔本华**　聊独处、幸福、读书和写作。引文据 T. Bailey Saunders 英译本转译。
- **罗素**　聊怀疑、工作、自由和爱。引文选自《哲学问题》《政治理想》等著作。

两位新朋友各有 9 张插画、16 条附出处的译文。右键打开「人物馆」→「刷新目录」→「请到桌面」。已有人物馆的用户无需重新安装。

- **赵教授**　日常、工作、旅行、学术、人生和情感。Mac 版可在漫画与真人形象间切换，查看论文摘要和原文链接。[华盛顿大学 Humanistic GIS Lab 论文集](https://hgis.csde.washington.edu/publications/)
- **段义孚**　20 句原文中译和生活提醒。点击「出处」查看英文、书目和来源，间接引文注明转引。提醒注明「AI 嘴替 · 非段义孚原话」。人物插画为 AI 辅助创作。

- **福柯**　从日常生活聊到权力、自我和友谊。
- **波伏娃、苏东坡、尼采、鲁迅、庄子、马克思、大卫·哈维**　七位人物共 63 张插画。鼓励、玩笑与提醒单独标注 AI 嘴替。导读和例子供阅读参考。

右键选择「陪我聊聊」「鼓励我一下」「你怎么看？」「逗我开心」或「陪我安静一会儿」。「换个神态」也在右键主菜单里。

轻点发顶或眼镜、悬停、拖动都能互动。右键可以选择话题和查找对白。「设置」里可以关闭悬停或暂停提醒。用机时长在本机按空闲时间估算。

## 更新与旧版

Mac 2.7.2 暂未通过自动更新推送，[2.6.0 及其签名清单](https://github.com/jakobzhao/zaine/releases/tag/v2.6.0)仍可用。

在呢 Mac 版默认每天检查[签名更新清单](https://github.com/jakobzhao/zaine/releases/latest/download/zaine-mac.json)，可在「设置 → 软件更新」里更改更新源或开启自动安装。安装前核验 Ed25519 清单签名、应用标识、版本、安装包大小、SHA-256 与本地代码签名。

赵教授的[文字库](data/README.md)可独立同步。Mac 与 Windows 版均支持按需下载及更新人物包。

[赵教授 1.4.1 历史版本](https://github.com/jakobzhao/zaine/releases/tag/v1.4.1)保留独立下载和原有更新清单。

本仓库用于分发安装包、文字库和更新清单。签名私钥、完整旅行讲稿和论文 PDF 不随仓库发布。
