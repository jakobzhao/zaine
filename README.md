# 赵教授 · Professor Zhao

一位愿意聊地理、情感和 AI 的桌面伙伴。“今天辛苦了。这句话要是没人跟你说，我来说。”

**[下载 Mac 版](https://github.com/jakobzhao/professor-zhao/releases/download/v1.4.1/Professor-Zhao-1.4.1-Mac.zip)**　·　**[下载 Windows x64 体验版](https://github.com/jakobzhao/professor-zhao/releases/download/v1.4.1/Professor-Zhao-1.4.1-Windows-x64.exe)**　·　[最新发布和校验值](https://github.com/jakobzhao/professor-zhao/releases/latest)

## 安装 1.4.1

- **macOS 13 及以上**　支持 Apple 芯片和 Intel。解压 ZIP，把「赵教授.app」移到「应用程序」后打开。手动替换前请先退出旧版。应用采用本地签名，未经 Apple 公证，系统可能提示无法验证开发者。
- **Windows x64**　下载 EXE，双击运行，无需安装。此体验版已通过交叉编译、文件结构检查与对白和提醒逻辑测试，尚未在 Windows 真机上验证。程序未做 Authenticode 签名，系统可能提示未知发布者。通过「设置 → 下载最新版本」手动更新。

## 互动

- 点击衣领、发顶或眼镜，按住拖动换位置。悬停片刻，偶尔会听到一句调侃。右键可暂停主动提醒、切换神态或退出。用机时间在本机按空闲时长估算。
- 右键直接选日常、工作、旅行、学术、人生或情感。「查找对白」可以搜索新旧内容。AI 创作的对白在气泡下方注明。引用讲稿、笔记或论文时，请核对原文。
- 遇到相关话题可选「接着说说」。Mac 版可从出处查看精选论文的中文概述，查新使用 Crossref 的 ORCID 记录。Windows 版可打开对应文章。部分全文可能需要机构权限。

[华盛顿大学 Humanistic GIS Lab 论文集](https://hgis.csde.washington.edu/publications/)

## 文字独立更新

从 1.4.0 起，Mac 和 Windows 会在启动时和每隔 24 小时检查[文字库](data/README.md)，仅下载有变化的文件。右键打开「设置 → 同步内容」也可以立即检查。新文字自动生效，网络中断或文件校验失败时沿用本地内容。第 2 版文字库有 54 条分类对白、18 条分类悬停短句、22 条基础提醒和 6 篇论文资料。

升级到 1.4.1 可使用新版的 20 条互动回应和分时段轮换问候。试试轻点发顶，再在 8 秒内点一次。想歇会儿时，右键选择「陪我歇一会儿」。这些互动和原话署名随安装包发布。

## Mac 软件更新

默认每天检查一次最新稳定版。发现更新时先提示，可自选自动安装并重启。软件更新不以普通代码提交为准。

默认读取 [GitHub Releases 的签名清单](https://github.com/jakobzhao/professor-zhao/releases/latest/download/zhao-mac.json)。右键选择“设置 → 软件更新 → 更新源”，可填写公开仓库名、仓库网址或静态 HTTPS 清单地址。静态服务器应把相同的签名清单和带版本号的 ZIP 放在同一目录。新来源仍使用内置公钥验签。

自动更新先验证 Ed25519 清单签名、产品标识、版本、大小与 SHA-256，再核对应用签名和公钥。正常替换后，上一版可在软件更新菜单中找到。更新检查只读取发布文件，不上传对话或活动记录。

本仓库用于分发安装包、文字库与更新清单。签名私钥、完整旅行讲稿和论文 PDF 不随仓库发布。
