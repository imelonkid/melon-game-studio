# 独立游戏与香蕉厨房

独立版先运行，游戏逻辑不依赖宿主、上传凭据或站点接口。下面的产物布局参考 Foldfall。目录按需建立。

| 位置 | 责任 |
|---|---|
| docs/game.md | 玩法、设备、决策、资源授权、验收记录 |
| index.html、src/ | Web 独立入口与引擎、输入、舞台实现 |
| project.godot、scenes/、scripts/、assets/ | Godot 原生项目；Web 导出单独放在构建暂存区，禁止把项目根目录作为静态站发布 |
| public/<id>/ | 可分发的运行素材。厨房适配时含 manifest.json、cover.webp、thumb.webp 和按需 models/、audio/ 等 |
| exhibit.json | 适配时的卡片元数据。schemaVersion 为 1，mode 为 iframe，entry 为 ./embed.html，assetBaseUrl 为 ./<id>，cdnPrefix 为 works/<id>/<version> |
| embed.html、embed.mjs、bridge.mjs | 独立嵌入入口、作品接线、宿主通信。与独立入口共享同一舞台 |
| dist/ | 构建结果。含 index.html、embed.html、exhibit.json、assets/、<id>/manifest.json 及运行素材，依赖路径相对可用 |
| dist-vendor/ | 仅在厨房需要共享运行时时生成版本化依赖与 vendor-manifest.json |

## 从独立版到可预览

1. 生成器只给出适配草稿。补齐真实封面、缩略图、媒体和卡片，版本、id 与 manifest.json 保持一致。i18n.version 为 1，cn/en 各含 title、subtitle、summary、specs、creatorNotes，规格行对齐。卡片根层同步中文文案。仅声明实际支持的能力。
2. Web 抽出可挂载、可销毁的舞台。Godot 以 Web 导出壳接入同一接口，用实际引擎就绪事件完成 mount。保留独立的原生发布路径。资源路径优先使用受信任的注入值，缺省使用相对目录。不要依赖宿主一定传 assetBaseUrl。
3. Web 示例已在 embed.mjs 调用 connect(hostOrigin, stage)。hostOrigin 通过构建环境 VITE_HOST_ORIGIN 指定，来自允许列表，不能任取消息来源。stage 实现 mount(payload)、locale(value)、mute(value)、pause()、resume()、destroy()。INIT 的 payload 携带 locale（zh/en）、muted、placement、mode 等。只在可交互后回 READY，失败回 ERROR。当前宿主等待约 15 秒。示例只演示静音标记和页面语言，接入实际音频与文案时需同步状态。销毁时取消加载、释放 WebGL 和声音、移除监听。存档与扩展动作另做协商。
4. 用相对基路径构建双入口。Web 骨架用 Vite 打包，正式上架时按需改为共享 import map，禁止上传 node_modules。生产宿主使用独立 HTTPS 来源，通过 protocolVersion 1、instanceId、origin 和 source 校验消息。核验跨域、子路径、静音、暂停恢复、切换语言、销毁重建和独立打开。
5. 需要上架时再按当时厨房契约复验。可交给 exhibit-publish 做预检。未经明确要求不上传、不建草稿、不发布。正式发布保留人工确认。
