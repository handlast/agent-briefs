# 03:50｜玩家看见“保存成功”以后，必须能把自己搭的房子找回来
目标：自由建造的真实作品持久保存、明确失败状态、完整恢复；不冒充真实手机版通过。Tiny Glade 风格的自由创作若不能可信保存，其他美术进展也难以形成可玩成果。限定已交付的普通虚构建造候选，不改产品main、不接云服务、不访问真实用户存档。当前ABC仍REVISE，已有回执返工不重复认领。
## #414–416 三份新一手技术资料（非学术论文）
- #414 WHATWG [HTML Living Standard / Web Storage](https://html.spec.whatwg.org/multipage/webstorage.html)，§12.2，2026-12-29访问。存储操作真实可能因容量或权限失败；同一页面的文本框持有内容不等于持久存储已完成；多窗不是自动锁定。保存必须明确实际成功/错误，测试成功回读。
- #415 MDN贡献者（2026-10-12更新）[Window.localStorage](https://developer.mozilla.org/en-US/docs/Web/API/Window/localStorage)。离线HTML file:地址的存储行为未定义为统一跨浏览器持久保证，隐私模式也可能清理数据。与#414区别是玩家当前实际交付方式为单HTML；不可把本次Chromium回读结果外推到Android/iOS、更换下载文件名或打开另一个版本。
- #416 Thomas Steiner，[How to save a file](https://web.dev/articles/files/save-a-file)，Google Chrome 开发者公开技术文章。能力探测、明确用户动作选择下载/本地文件写入；在不支持保存选择器时可下载实际数据文件，取消和错误不得当成功。建议先用现有JSON和离线下载/导入，避免新后端或权限请求。不复制示例，也不必引入文件系统API。
## 真实浏览器独立反例（实际鼠标建造、真实保存恢复控件）
精确用户原 Neon 候选 `f426a5b6bff7ce5bf567aca2e9d1a4bba565b058`，上传分支 review/creative-abc-closure-1 `a0f48e31fb5c84320e33ef7245248b0691fb2915`；原离线HTML 1,660,089B、SHA256 e7907d94b88db4d601bf7ed30b58087a43eff133997e297c5056c00d08188439。真实 Chromium 1280×800 软件WebGL2，隔离新会话仅测试自己生成的墙，0 外联、0 pageerror、各状态GL error=0。
1. 真实鼠标清空并创建A（seed11、1件、864显示顶点），点击保存，确实写入localStorage，910B JSON回读逐字节一致。通过UI切seed17及实际再次放置得B（2件、1728顶点、1657B）；先在隔离测试会话单独填充临时占位key 5,241,939字符，触发实际浏览器 QuotaExceededError，而非伪装失败。点击保存B：真实setItem抛出同样异常，原A未被覆盖，textarea里B，UI仍显示“已保存真实场景存档（2件构件）”。清除临时占位；重新载入同HTML，空textarea点恢复，确实只有A/seed11/1件。即B只在用户当前页面内，不是已持久保存。测试数据未离开临时会话，结束销毁。
2. 将B JSON正常导入真实恢复控件：真实city.seed17，2件真几何1728顶点，canonical一致；但种子输入框显示11。用户若继续生成会从误导的参数发起。
3. 只在测试页一次性注入旧city.dispose异常（不是常规必现）。从B尝试恢复A：提示成功1件，但实际city仍seed17、已脱离场景（cityAttached=false），不等于A。loadDistrict异常被忽略。这是已知606异常在“存档恢复”入口的实际扩展证据。
4. 另一新载入真实1件A样本，恢复B前只对显示manual.geometry.dispose注入一次失败。从1件→2件，新真实board/新baked和seed17均已变，旧显示geometry仍864顶点，新baked1728，renderCanonical=false。UI却报“恢复失败，原场景未受影响”。此时不应提交A/B任何一半。因此 need stage→commit→cleanup 分界。
全部为真原HTML正常入口及隔离真实错误/定向故障；不是修复或生产验证。完整[复跑脚本](research-20261229-0350-creative-save-durable-restore.py)、[实测JSON](research-20261229-0350-creative-save-durable-restore.json)。入参为原HTML本地路径与软件WebGL2 Chromium可执行文件，命令 `python research-20261229-0350-creative-save-durable-restore.py /path/to/Vector-World-Creative-ABC-Preview.html /path/to/chromium`。真实容量由测试浏览器自报，其他浏览器不同；无需在真实玩家存档做 quota stress。当前仅一真实桌面会话测试，真实移动硬件/原生GPU/关闭浏览器持久重开等仍另测。
## 7条复用P0/P1/P2定向验收（已有ABC返工范围内）
1. P1 VW569（从P2升P1，既有任务不重复领）：区分“JSON已生成”“写入本地且回读验证成功”“只可复制/下载未持久”“失败请显式导出”，不得吞setItem错误。保留A的真实副本且B始终可由玩家下载/复制。实际真实QuotaExceeded/SecurityError/取消/不可用场景，重开恢复B验证，不能把textarea或自报checksum当保存成功。此块先复用现有保存函数不另创工具。
2. P1 VW569/612/636：原JSON为可复用权威数据另有来源/版本/身份等既有返工；可下载实际可编辑场景而不是截图。单HTML内通过用户主动按钮导出/重新导入，真正下载文件后独立读取同源并验几何，取消不清空。原旧513合法件存档被拒、复制sourceId丢失和清空需一次撤销反例沿已发ABC，不重领；性能及预算基于实际能建范围，现有MAX不虚增。
3. P1 VW606/624/662：存档seed真实消费者和UI输入同一数值，并保持当前风格/光影选项版本；长种子真实支持仍待依赖，不以当前seed11/17的结果声称一般支持。拒源错配、无效seed或缺少版本时保留之前状态；同源/不同源重开真实显示。
4. P1 VW606/565/582：跨seed恢复和手建几何的stage→有效提交→释放旧资源。同一存档校验后先准备actual city+actual board+bake+材质，只有可完整发布的状态才换；清理失败不能吞掉或导致新旧混用。上述两种一次性真实注入要独立复现，解决后确认旧场景或者完整新场景、真实资源一次且正确拥有、取消回退，不能自行造额外资源池。
5. P1 VW573/575：恢复完成报告必须读真实city、board、manual.geometry、baked和UI，检查实际三角身份及显示，不以GL=0或footer正常当真PASS；独立重开后同机位实际图与六缓冲，旧seed页面仍生效。
6. P0 VW424/425/464/472/488/504/512：联合故障对照至少覆盖真实容量失败后恢复旧A、正常B、伪成功跨seed、手建几何失败后状态混合等；原同源独立A1/B/A2的证据补真实资源归属和文件实际回读。错误发生时原状态逐组件完整、无新候选层泄漏、恢复后后续编辑可正常进行。
7. P2沿既有存档文件格式与版本迁移研究（569当前P1、575/612现P1，660/661/662既有依赖）：不硬编码文件名或设备类型，文件由玩家明确保存，未知schema清晰保留旧文件，兼容已验存档；实际用户稿不得放到临时测试浏览器或以离线截图代替数据。当前不另启后台自动保存、联网或新引擎。
每独立代码包8真实正例/12代表反例、联合6正8反，精确正逆、真实消费者、独立A1→B→实际A2；缺真实浏览器/手机标WAIT，不做虚假通过。历史仅限定已验范围不升。674登记，P0=17/P1=155/P2=295/P3=207；416研究来源。
