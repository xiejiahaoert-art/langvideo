# 第一部示例 · 零基础用 AI 做游戏

这个任务从一条抖音视频开始，经过原片分析、同类案例检索、口播结构调整，最后形成约 4500 汉字的录制稿。例子和篇幅属于这次任务，可以随新项目调整。

## 材料在本案中的用法

- **开场素材**。《憨豆公寓大逃脱》先放客厅菜单的暖灯、泰迪熊和界面，再切约 1:19 的第三人称实机。《群侠传：幸存者》接一段有角色、场景和技能特效的战斗画面。两段画面让观众理解今天用 AI 做的独立游戏能达到怎样的呈现，再进入“打开 AI 后第一条指令怎么发”。[憨豆原帖](https://www.douyin.com/video/7713752234185691023) · [群侠传 Steam 页面](https://store.steampowered.com/app/4957110/?l=schinese)
- **原片的证据边界**。憨豆视频开头的十五天是作者自述，成片展示本地单人训练、人机和一张公寓地图。约 1:05 到 1:19 是加载画面，作者说工程还没做性能优化。约 3:46 的任务视图里，游戏窗口带 Unreal 图标，可据此提示引擎。画面够用时，上述信息择取一句，避免开头变成项目背景介绍。[憨豆原帖](https://www.douyin.com/video/7713752234185691023)
- **主要方法参考**。Nenly 在 4 月中下旬动手，月底已有第一版 Demo，8 月 11 日上 Steam 抢先体验。几个月包含美术、玩法填充、优化和发布准备。可借鉴让 AI 反问需求、尽早玩原型、把风格固定到样张、收反馈再更新这些做法。两位作者的时间对应不同里程碑，无法据此测量模型提速。[开发者复盘](https://icefocus.cn/tool/dev-notes/ai-game-postmortem/) · [Steam 发行记录](https://store.steampowered.com/app/4957110/?l=schinese)
- **正文的辅助案例**。《CUT! AGAIN!》作者做出了一个约 47 分钟搭建的旧原型，试玩后搁置，可用于讲“能跑”和设计验证之间还有什么工作。Sudeepto Bose 的跑酷游戏接入记录可用于讲 Tripo、Mixamo 和 Blender 的交接。Reddit 的《Before Sight》和 X 的《After the Wind》适合补“资产导入后在实际玩法里看效果”。根据篇章需要选用。[Unreal 开发复盘](https://medium.com/@ohadi.anoush/i-had-two-days-to-build-an-unreal-engine-game-with-claude-939d9e835727) · [跑酷角色接入](https://sudeeptobose.medium.com/how-i-built-the-perfect-custom-avatar-pipeline-using-tripo-3d-mixamo-blender-and-three-js-8cdbcd6e8937) · [Before Sight](https://www.reddit.com/r/Tripo_ai/comments/1xr26da/how_i_used_tripo_to_bring_a_ghost_to_life_in_my/) · [After the Wind 原帖](https://x.com/afterthewinddev/status/2117672425152524525) · [可读镜像](https://www.nitter.cf/afterthewinddev/status/2117672425152524525)

## 如何从大纲推进到口播

本案主线从“用 AI 直接做第一局”开始，接着玩法验证、操作手感、美术接入、存档与联机、测试、发包和运营。例子随问题出现。第一条指令可以借一个早餐店说明“点什么、出现什么、一局怎么结束”。后面的跳跃手感、共享状态、试玩数据各用眼前最清楚的例子。

- **术语和数据**。《蔚蓝》的公开角色代码里跳跃宽限为 0.1 秒。讲完真实数据，可以给读者一个自测，把离地后的按键时间记录下来，再试开启和关闭宽限。60 FPS 对应约 16.7 毫秒的单帧预算是计算值。“某一帧耗时 80 毫秒”和“12 人进入、9 人首次操作、4 人完成”属于演示数字，用来解释帧时间尖峰和试玩漏斗。[蔚蓝开发者说明](https://maddymakesgames.com/articles/celeste_and_forgiveness/index.html) · [公开角色代码](https://github.com/NoelFB/Celeste/blob/master/Source/Player/Player.cs) · [Godot Profiler](https://docs.godotengine.org/en/stable/tutorials/scripting/debug/the_profiler.html)
- **对应反馈的修稿**。用户说“例子生硬”时，把案例移回它要解释的段落，开场先让实机说话。用户说“总是同一个游戏”时，删除贯穿设定，保留可以套进观众自己点子的指令。用户说“专业知识太宽”时，补一个能实际测试的边界，如两个人同时拾取一件物品、重连后状态一致，或者重新导入导出的字幕后时间码仍然正确。
- **完稿的终点**。讲清第一次开工，接着告诉观众怎么根据真实问题补课。穿墙对应碰撞，旧档读不出对应兼容，联机结果分叉对应状态同步，玩家在同一处退出对应关卡、提示或测试数据。把画面点位和引用留给录制时取用。
