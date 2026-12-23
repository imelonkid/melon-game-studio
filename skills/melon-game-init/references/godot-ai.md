# 项目级 Godot AI

[插件文档](https://github.com/hi-godot/godot-ai) · [版本、下载与 SHA-256](../assets/catalog.json)

1. 检查 Godot 版本、uvx 可执行路径和已有插件。当前插件要求 4.7 及以上的 Godot 4.x。只在可信项目安装。已有插件走官方升级流程，不覆盖解压。
2. 下载清单中 godot-ai 的 ZIP，使用 shasum -a 256 或等效工具比对完整散列。匹配后解压到 project.godot 同级，确认 addons/godot_ai/plugin.cfg，在项目设置启用。脚本只生成配置，不会下载或启用插件。
3. 项目根目录保留 Codex 的 .codex/config.toml、Antigravity 的 .agents/mcp_config.json 和 Claude Code 的 .mcp.json。都通过 uvx 启动清单固定版本的 godot-ai attach --disable-telemetry。客户端找不到 uvx 时只在本机填绝对路径。此参数仅作用于桥接进程及它启动的服务。避免点击会改写全局配置的自动配置按钮。
4. 从工程根目录打开客户端，按需由用户确认项目可信和 MCP 授权。不要代替用户批准。先读 editor_state 与 scene_get_hierarchy，确认场景属于本工程。多个编辑器同时运行时显式选择 session_id。用 project_run 启动，通过 game_manage 发送按下与释放，读取状态并用 editor_screenshot 核对结果。连接失败就报告，不伪造交互验收。
5. 换到无关目录的新会话核对没有 godot-ai。关闭时仅移除本项目的对应条目，保留其他服务。导出包排除编辑器工具、配置与调试辅助代码，在干净环境实际运行导出包。
