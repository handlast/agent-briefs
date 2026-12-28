# 2026-12-29 07:50｜已放置构件的真实移动入口（研究#438–440）
目标：移动已经搭好的构件，而非只能移动新虚影或改变尺寸。保留原观察/旋转模式，通过明确移动模式，在既有真实几何和事务端口中完成。仅普通虚构自由建造；不动生产、其他玩法。
- #438 Trimble SketchUp 官方 [Moving Entities Around](https://help.sketchup.com/en/sketchup/moving-entities-around)（2026-09-29更新）：先明确选择和移动工具，再选空间参考点；可用轴限制和数值距离。不是 Tiny Glade 内部代码。
- #439 Trimble SketchUp for iPad 官方 [Move Tool](https://help.sketchup.com/en/sketchup-ipad/move-tool)（2026-12-08更新）：触摸与鼠标输入可分别定义先选对象后拖动和确认式操作，复制为显式不同模式。
- #440 Unity 6.0 官方 [Position GameObjects](https://docs.unity.com/en-us/engine/6000.0/manual/working-with-scenes/scenes-manage-gameobjects/positioning-game-objects)：移动、旋转、缩放的明确分工，平面移动与对象局部/世界轴、可选吸附及数值配置。借鉴控制契约，不迁移Unity或强制网格。三份一手实际技术源，非论文；区别旧#432–434相机导航及#186–188射线/TransformControls。
## 真实当前入口
R2 d33cdacae8309b52054dc778c1ea2c7d741a9c29，HTML1500463B SHA256 d4efe0f8acb9010cab7601bdc980fc8c62fdb4be514621c63b0a6ded1c98a7db。实际Chromium158软件WebGL2，4独立真实页面，真实菜单选择、真实Raycaster投影到实际柜台/背板三角、真实鼠标或CDP触摸选中后从真实表面拖55×−25px。桌面1280×800柜台/背板各一、430×900手机柜台、360×740手机背板，各源选中保持，revision/历史7/7未变、全六缓冲哈希及源完全一致，镜头位置分别移动4.0237/4.0237/4.0418/4.9142m。非相机功能故障：当前选择模式拖动正确观察，但真实创作消费者没有单件移动控制入口；不能把旋转/缩放手柄叫作移动。源 tools/creative_corner/app.mjs 实际canvas pointermove取消click，仅观察，当前未导入/调用previewMove。
独立正控在同一实际页面创建真正独立ManualPartTransactionPort，逐件复制7个当前真实源记录，源字段精确一致，使用当前已验Helium存量636 core previewMove及真实bakeCreativeParts：每组 dx+.375, dy+.125, dz−.25m，预览无写入/无历史，真实36顶点位移样本最大误差1.12e−8m，其他实体顶点不变，预览与实际提交六缓冲精确，撤销源引用/几何精确还原，revision7→8→9；原UI记录/相机未改。4/4，0GL/页面异常/外联。这个正控是端口数学/事务和真实烘焙验证，不是已有用户移动功能，不证明现实碰撞/生产。
旧已验EDITOR-GESTURE-1归档82cda4cc7d603dd0bc8e25e71f0b60e91a9327c9，原forward 431762B SHA f0da04bd2f15acde9d95ba84659b63bfad0c02323cea1ba15d97b414a3c2b09c；当前596 plane_drag_metric.mjs git blob e1b0b29f490b8d740012e41c98d6f02f2f41c4b9 与原patch精确匹配，636 manualPartMove.mjs blob45a271eef78b8616dd4b3505aeb7795e4da46706同样；3个596原测与636独立脚本4/4运行通过（636带18反例），原工具支持单独demo move但未接真实街角编辑器、触屏仍WAIT。
复跑同名.py传R2 HTML及Chromium路径，输出同名.json。真实独立浏览器无用户文件。
## 既有P0/P1/P2六条精准验收增补
1. P1 613/596/636：已选单件明确“移动”模式和实际拖拽预览/合法提交/取消；优先水平平面真实grab offset、保高度/倾斜/尺寸/材料/构法/ID。先复用旧636与596，不为移动另建账本；现有demo不算真实消费。
2. P1 597/598/599：实际桌面+模拟触摸；按住时仅预览无revision，手柄退出/失焦/多指/跨源/过期camera viewport拒绝，不误提交；观察模式原拖动保持，拖动不能抢相机或下一个合法独立输入。
3. P1 633/635/659：真实同源任意合法材料、矩形和倾斜件；子件真实烘焙移动且尺寸及parent identity保持；重放A1→B→A2，正常旋转/倾斜/材质/厚度不退化，实际UV漂移另按既有D处理。
4. P1 637/638/656：可选建议只读真实几何；先只移动单件、明确区分普通编辑和已锁定关系；跨源/隐藏不冒充真实接触。仍WAIT的连接和屋顶、墙洞拓扑不要假接入。允许有意重叠原语义。
5. P2 634/639/640：后续组移动/复制与阵列另按实际授权依赖；单件已合法不代表多件原子提交，稳定身份及真实相对变换。原P2人工择优、已领不重复。
6. P0 424/425/464/472/488/504/512：源、视口、真实命中、米制候选、实际位置/其他构件/撤销、音效不重复（移动不是新增建造声），被拒无需写历史；独立真A/B/A和异常/回退。
共同至少8有效正/12代表反，联合6/8，真实历史案例、软件/硬件及生产边界分列。已有认领跳过，状态不擅升、不新建VW号。单件移动是真实高价值接入候选，有实际旧核心和证据；是否启动按正常额度、具体认领和无重复限定。产品main不动。
