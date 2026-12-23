# Melon Game Studio

用一个可独立运行的工程开始游戏开发。先确定目标设备和一局怎么玩，再决定引擎、编辑器工具和分发渠道。

| 场景 | 初始化选择 |
|---|---|
| 手机浏览器里的翻牌游戏 | Canvas |
| 可嵌入网页的立体拼图 | Three.js + 可选厨房适配 |
| 需要场景编辑与碰撞调试的平台游戏 | Godot + 可选项目级 Godot AI |

## 开始

需要 Python 3.11+。Web 示例使用 Node.js 20+ 和 npm，Godot 示例使用 Godot 4.8。每个游戏独立建目录，默认不安装插件、不启用 MCP、不上传作品。

```sh
git clone https://github.com/imelonkid/melon-game-studio.git
cd melon-game-studio
./install.sh
```

安装脚本将技能链接到本机 Codex、Claude Code 和 Antigravity。保留克隆目录。也可以仅复制 [melon-game-init](skills/melon-game-init) 文件夹到目标客户端的技能目录。

> 用 melon-game-init 创建一个手机浏览器上的 3D 拼图，独立运行，预留香蕉厨房入口。先说明选型，并验证第一次旋转和重置。

无需 AI 也能直接运行生成器。在仓库根目录执行以下示例，在相邻目录中生成工程。

```sh
init="$PWD/skills/melon-game-init/scripts/init.py"
cd ..
python3 "$init" tiny-grid --engine canvas
python3 "$init" sky-lab --engine three --kitchen
python3 "$init" cave-run --engine godot --godot-ai
```

Web 进入项目运行 `npm install`、`npm run dev`，用 `npm run build` 构建。厨房模式在开发或构建时设置 `VITE_HOST_ORIGIN` 为可信宿主的精确 origin。独立入口不依赖此变量。Godot 打开 project.godot，按 [接入指南](skills/melon-game-init/references/godot-ai.md) 安装可选插件。

## 开发顺序

1. **选型**　[初始化技能](skills/melon-game-init/SKILL.md) 记录目标平台、玩法、交付路径与约束。
2. **原型**　替换示例渲染器，先打通输入、反馈、结算和重开。脚本只建立骨架。
3. **资源**　[资源目录](resources/README.md) 维护共享版本、许可、模板与来源。作品自己的素材留在作品工程。
4. **验收**　在目标设备实际操作，留下操作序列、截图和未验证项。仅编译成功不能作为玩法验收。
5. **可选分发**　[香蕉厨房协议](skills/melon-game-init/references/kitchen.md) 约定独立双入口和资源布局。Web 示例包含通信适配，Godot Web 需要接入实际导出壳。封面和双语文案需由作品补齐。初始化不会上架。

## 测试

```sh
python3 -m unittest discover -s tests
node --test tests/*.test.mjs
```

MIT 许可。外部引擎、插件与素材保留各自许可。
