# LANTERN-01–08｜前瞻：小鼠在窗台点亮一盏小灯，屋内和门廊真的被照亮

**执行入口：** [公开第14步重建](../REBUILD_PLAYER.md)；该历史固定基线不随产品 main 更新而改变。下列累积测试端观察是待复验线索，不代表第14步已具备后续能力；前置以真实源、原任务依赖和原已验收范围为准。
规划假设建造/材质/光影、室内和天气都已完善；实际仍未完成。小屋夜晚暖色小灯、手提灯或壁灯作为普通原创建造道具，真实照亮附近不同表面，不是只有灯本身变亮或整屏染色。先固定可放置的非移动灯具；不做全局光追、复杂灯具家族或真实电气模拟，不要求改现有光影合装任务。复用 VW204–211（既有夜景局部光源）、299/306、609、660–679、569、SIGN/WALK；不是重复写一个灯光引擎。
## 真源与实证
公开Step14 ee9bf7321eac1730f894f1dbf511ef675c70a6ff；创作累积测试端的真实city/render.mjs汇总street/building emitters、bakeUrbanLightField与固定top16 uLP/uLC；实际 shader localLights()读取相同 uniforms，默认 city ShaderMaterial.lights=false。现有平台 MeshStandardMaterial、玩家构件 customShader，共享光照入口不同；发光s.emis≠新增实际局部灯。勿把现有urban灯说成完全无局部光。实际软件WebGL2 独立实验使用真实现有7件board烘焙网格的clone和真实平台clone、相同camera/night、同帧交换光源：Three PointLight 对手建 shader 0px，给现有局部 uniform 真消费者1灯（[0,1.4,2],intensity6,色1,.55,.28）89488/480000像素改变/max194；同一 Three PointLight 对真实平台202316/max167；清零返回0像素，0GL/page/external。仅独立渲染诊断非完整玩家灯具、并非真实硬件或引擎接入，禁声称灯具已成。
## 参考（仅通用技术，不照抄）
- Three.js PointLight https://threejs.org/docs/pages/PointLight.html ：距离衰减与有限范围。
- Three.js ShaderMaterial https://threejs.org/docs/pages/ShaderMaterial.html ：lights=true只传uniform，实际shader必须消费；本项目已有custom局部灯入口。
- Unity URP additional lights https://docs.unity3d.com/cn/6000.0/Manual/urp/use-built-in-shader-methods-additional-lights-fplus.html ：附加灯循环与有界候选，借鉴预算和实际shader消费者，不照搬引擎。
## 独立切片（2P0/5P1/1P2）
- LANTERN-01 P0 VW204/207/569：基于实际灯具源ID/几何宿主/世界变换/开关分离派生emitters，灯具实体和光源一对一；改位置/旋转/删/撤销即时更新，关闭光仍实体存在。12正20反：重复ID、伪宿主、跨层、被删、非有限强度、透明/反射不误当光源。使用实际源与持久合约；未有灯具真实构造就WAIT。
- LANTERN-02 P0 VW204/206/210：只走既有uLP/uLC局部灯表的实际手建Shader，平台用同一光源记录映射Three实际局部灯；不把MeshStandard灯直接加场景冒充手建后端，不重复计现有城市field。12正20反：光源开关、不同距离、角度、0值、budget、同源ID重复、五材质及真实平台真实像素。复现0px反例，新增真正受光；实际光源数限制按已有16。
- LANTERN-03 P1 VW209/211：按灯的有效距离、稳定ID和相机/建造区选高贡献有界候选；16槽包含城市与玩家灯，优先近处可见贡献、同一照明场不重计；远处平滑退到既有field（不能当作真投影）。10正14反：17/20灯、候选顺序、快速走动/切视角、灯位远近、无闪烁。
- LANTERN-04 P1 VW299/306：真实几何障碍不漏光；复用现有投影/遮挡源验证门窗、墙角、上下层、玻璃和灯罩。先一个主灯有限遮挡及明确其它未做，非仅发光贴图；无真实动态遮挡接口时WAIT。12正20反，正控无遮挡/开门，背面被墙遮挡，连续移除恢复、相交边界和任意角度。
- LANTERN-05 P1 VW431/434/609：手绘暖灯/冷夜环境的独立亮色响应保留材质差异，白天不发大块光斑；高光柔和、避免局部亮度过曝，色温和范围有限，真实同色5材与2种灯光强度A/B/A。10正14反，高反金属/玻璃、粗糙木砖、阴影区域，禁全屏overlay和全局色温冒充局部受光。
- LANTERN-06 P1 VW613/680/600：真实第一人称/俯视选择已放灯具，一键开关，虚影只预览不写；极简选中提示非新增常驻菜单。10正14反：取消、失焦、误触/选择非灯、左右键同时操作、走动/鼠标拖拽、撤销一致。
- LANTERN-07 P1 VW569/612：灯具源ID/开关/宿主随现有作品保存，恢复时由源重派生本地灯，不存渲染缓存；如现有schema缺支持须明确版本迁移及旧存档读取，和RECOVER不重复。8正12反：旧v2、删除后恢复、恶意字段、过量、跨场景、未知材料、重复导入。
- LANTERN-08 P2 VW211/609：真实浏览器小屋夜景联测，放灯→开→照到桌面/墙/地→移灯→撤销→保存恢复；真实帧成本与同机位对照，禁以单测替换。10正14反；桌面/移动软件模拟明确标记，真机/WebGL2缺失WAIT；错误/帧预算/资源释放、白天降级。
共同：原本默认手绘保持，现有独立光影和材质任务不被抢占。连续真实入口、原适用回归、精确BASE/TREE/正逆再正、独立复拍、原始SHA256。没有用户手动封装授权不得启动封装；不新远端分支。
