# 在呢 · MCP 桌面陪伴试用版

需要带「AI 思想陪伴」菜单的在呢客户端。旧版本无法接收发言。一次只运行一个在呢客户端。先把连接包解压到固定目录，安装 Python 3.12，在含有 server.py 和 voices.json 的文件夹打开终端。

## 安装本机连接程序

macOS 终端

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python server.py --config
```

Windows PowerShell

```powershell
py -3.12 -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe server.py --config
```

最后一条命令打印本机的启动命令和参数，不会改动已有客户端配置。安装依赖需要网络。移动文件夹后请重新配置。

## 连接 AI

- **Claude Desktop 或支持本地 stdio 的客户端**　在开发者设置中编辑 MCP 配置。空配置可粘贴整份输出，已有配置仅将 zaine 条目合并到 mcpServers 下。完全退出并重开客户端，确认可用工具包括 zaine_reflect、zaine_speak。
- **ChatGPT**　先确认工作区支持[自定义 MCP 应用](https://developers.openai.com/apps-sdk/deploy/connect-chatgpt/)和 [Secure MCP Tunnel](https://developers.openai.com/api/docs/guides/secure-mcp-tunnels/)。仅在个人专用、受限的隧道上使用。按照官方说明在同一桌面用户下配置 tunnel-client 的本机 stdio 配置，将上述 command 和 args 用作 MCP 启动命令和参数。运行 doctor 并启动隧道。在 ChatGPT 创建应用时选择 Tunnel 和对应的 tunnel_id，启用两个工具。请勿把个人桌面开放给整个团队。部分工作区只支持读取工具，此时无法回传。普通订阅本身不能保证这些权限。
- **其他 AI**　需支持本地 stdio MCP 和有副作用的工具调用。服务本身不要求模型 API 密钥。AI 和隧道账号各自的权限、确认要求、计费和用量限制仍适用。

## 试聊

1. 在人物馆选择福柯。右键人物，打开「设置 → AI 思想陪伴 → 允许当前人物接收 MCP 发言」。默认关闭，记住开关。
2. 选「复制陪伴指令」，粘贴到已连接的对话或项目指令。等当前气泡消失。
3. 输入「我每天都在看绩效排名，连休息都像在偷懒。请在呢回应。」按客户端要求批准工具调用。AI 创作短句，当前桌面人物显示带 AI 标注的气泡。是否自动调用由 AI 客户端决定。
4. 想只在点名时发言，可改用「只有我明确说请在呢回应时，才用 zaine_reflect 查询当前人物，再把你创作的一句不含隐私的短评用 zaine_speak 送到桌面。」
5. 用「陪我安静一会儿」暂停，或关闭接收。若未显示，请确认人物为内置角色、没有其他气泡、没有开启安静模式，且两个工具均可用。短句仅支持单行，不含竖线或控制符，最多 120 个 UTF-16 单位。两次显示至少间隔 15 秒。

## 数据范围

连接程序不读取输入框、聊天记录、剪贴板或屏幕，不调用另一个模型。仅工具参数会传给连接程序。主题用于查询随包提供的阅读材料。桌面与连接程序通过当前用户主目录下的 .zaine-mcp 交换短时文件，包括人物标识、待显示文字与回执。正常处理后删除，崩溃时可能残留。此机制信任同一系统用户运行的程序。请勿共享系统账号或将目录同步到云端。自选收藏保存在本机。AI 客户端可能保留调用历史，旁人也可能看到桌面气泡。
