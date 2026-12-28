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

## 语言归属

首页首推与详情页跟随主站，后台预览跟随编辑器。嵌入版不显示游戏自己的语言按钮或设置项，独立版保留。按入口区分，详情页和全屏预览仍属于嵌入场景。

通过 `INIT.payload.locale` 初始选取语言，收到 `SET_LOCALE.payload.locale` 时由 `stage.locale(value)` 原位更新菜单、操作提示和引擎内文字。运行时 `zh` / `en` 对应清单 `i18n.cn` / `i18n.en`。不可用本地偏好覆盖宿主语言。验收时在回合中切换中英文再切回，确认无重复入口，关卡、分数和音频状态保持不变。

## 可选保存能力

多槽游戏存档走 `features.save`。收藏、设置、单份进度可在 exhibit.json 的 features 下声明 `"userData":{"protocolVersion":1,"schemaVersion":1}`。两者独立。账号、作品 ID 和 schemaVersion 决定一份私有文档，兼容更新保留版本号，变更版本需自行规划迁移。桥接示例不自动开通。

1. 校验来源、窗口和实例。公开首推与详情通过 INIT.payload.userData 告知可用能力。先回 READY，再接收 USER_DATA_STATE 的 session、mode、data 和可选 guest。loading、退出或换号清掉旧私有状态，无授权时仅在内存试用。不要向作品传递 Cookie 或用户凭据。
2. 所有命令回传当前 session。guest 只在当前页面暂存，刷新清空。USER_DATA_LOGIN 打开登录。account 收到 guest 后征得同意再合并，USER_DATA_WRITE 携带 consumeGuest 为 true，成功后才清理旧副本。用户放弃时发送 USER_DATA_DISCARD_GUEST。
3. USER_DATA_WRITE 的 data 是完整非空 JSON 对象，最多 64 KiB、深度 32。用稳定 ID，在有意义的进度节点保存。处理 USER_DATA_STATUS 的 saving、saved、error、invalid、conflict。失败可 USER_DATA_RETRY，冲突须先确认丢弃未同步修改再重读。测试跨入口恢复、切换账号、刷新、断网与并发覆盖保护。

## 从独立版到可预览

1. 生成器只给出适配草稿。补齐真实封面、缩略图、媒体和卡片，版本、id 与 manifest.json 保持一致。i18n.version 为 1，cn/en 各含 title、subtitle、summary、specs、creatorNotes，规格行对齐。卡片根层同步中文文案。仅声明实际支持的能力。
2. Web 抽出可挂载、可销毁的舞台。Godot 以 Web 导出壳接入同一接口，用实际引擎就绪事件完成 mount。保留独立的原生发布路径。资源路径优先使用受信任的注入值，缺省使用相对目录。不要依赖宿主一定传 assetBaseUrl。
3. Web 示例已在 embed.mjs 调用 connect(hostOrigin, stage)。hostOrigin 通过构建环境 VITE_HOST_ORIGIN 指定，来自允许列表，不能任取消息来源。stage 实现 mount(payload)、locale(value)、mute(value)、pause()、resume()、destroy()。INIT 的 payload 携带 locale（zh/en）、muted、placement、mode 等。只在可交互后回 READY，失败回 ERROR。当前宿主等待约 15 秒。示例只演示静音标记和页面语言，接入实际音频与文案时需同步状态。销毁时取消加载、释放 WebGL 和声音、移除监听。存档与扩展动作另做协商。
4. 用相对基路径构建双入口。Web 骨架用 Vite 打包，正式上架时按需改为共享 import map，禁止上传 node_modules。生产宿主使用独立 HTTPS 来源，通过 protocolVersion 1、instanceId、origin 和 source 校验消息。核验跨域、子路径、静音、暂停恢复、切换语言、销毁重建和独立打开。
5. 需要上架时再按当时厨房契约复验。可交给 exhibit-publish 做预检。未经明确要求不上传、不建草稿、不发布。正式发布保留人工确认。
