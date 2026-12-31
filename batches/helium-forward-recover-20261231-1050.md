# RECOVER｜本地自动恢复：保住玩家花半小时建的小屋

**执行入口：** [公开第14步重建](../REBUILD_PLAYER.md)；该历史固定基线不随产品 main 更新而改变。下列累积测试端观察是待复验线索，不代表第14步已具备后续能力；前置以真实源、原任务依赖和原已验收范围为准。
前瞻规划假设前几轮建造与美术完成；不是当前已交付。用户首次放置、拖墙、改色、撤销后自动保留最近两次完整有效作品，网页意外刷新后可选“继续上次作品”，不弹窗打断建造，不强制恢复、不把局部草稿保存为真件。仅同设备本地，手动 JSON 导出/导入始终保留；不要求登录或云同步，不承诺 file://、Android content:// 跨路径共享存储，也不声称永不会丢档。复用 VW-569/612/606/613、CREATIVE-SAVE-1、原研究414–416；不重做原存档协议或 GARDEN 新状态。
## 真源与反例
公开第14步 ee9bf7321eac1730f894f1dbf511ef675c70a6ff重建；已有创作累积测试端的真实 tools/creative_corner/scene_persistence_adapter.mjs、app.mjs 1087–1160（实际保存只下载、导入文件；没有常驻自动存储）。现有 schema v2，8MiB UTF-8 限制、真预算和 bakeCreativeParts 验证，载入确认清空撤销历史。实际独立 Node24 37/37 原 save_roundtrip；实际 board 创建木件 rev1 569B、同 rev1 改光照568B且 hash变、移动rev2 577B、撤销rev3回原569B/完全同JSON；损坏截断拒且rev/head不变；新board恢复完全相同/historyDepth0。说明单凭board.revision无法识别所有有意义修改，序列化hash可识别等价。此不是浏览器本地持久化验收。
## 一手参考（不照搬）
- W3C Indexed Database API 3.0 https://www.w3.org/TR/IndexedDB/ ：在单一 readwrite 事务提交有效检查点与指针；完成/中止分开，严格耐久仅提示。
- Chrome Page Lifecycle https://developer.chrome.com/docs/web-platform/page-lifecycle-api ：不可依赖 unload；已提交事务后节流记录，hidden 只是尽力而为。
- Google web.dev Storage for the web https://web.dev/articles/storage-for-the-web ：处理 quota/eviction，私密模式、来源权限差异；拒绝静默清空。
## 8 独立切片（2P0/5P1/1P2）
- RECOVER-01 P0 真实快照生成：直接调用 exportBoardState，稳定UTF-8 hash/大小、仅已提交权威board与街区光照，不含预览、皮肤缓存、撤销Symbol。12正20反，实际多材/空/Unicode/非法state/8MiB/光照同rev。
- RECOVER-02 P0 双槽原子写盘：IndexedDB 单事务把新快照及元数据与指针更新；保留上一完整有效槽，失败不移动指针。12正20反，实际浏览器 request.success 后 abort、QuotaExceeded、异步失败、陈旧写入、同时两标签，禁止清空换新分两事务；仅完成事件才能报已保存。
- RECOVER-03 P1 按编辑事件节流：真实提交/撤销/重做/改材/街区或光照改变后合并保存，连绘过程不写，hidden尽力提前刷新；旧任务完成不能盖新版本。10正14反，包括500次move、快速撤销、取消、失焦、页面冻结、序列反转；发起时捕获内容，不重算草稿。
- RECOVER-04 P1 启动扫描与内容验证：读取最近两槽，使用既有 validateScenePacket+真实预算，最新损坏回退前一可用；新项目空白合法、绝不强制覆盖当前作品。10正14反，哈希不符/截断/旧版/非法角色/超预算/其他世界/双槽均坏；返回回退原因。
- RECOVER-05 P1 统一恢复入口：复用 app.mjs 已有 importBoardState→prepareDistrict→attachSnapshot，不建第二账本；用户明确选择继续才恢复，取消原作品完全不变。10正14反，两个视角、预览进行中、旧异步导入、显示失败、恢复后编辑/撤销、同色不同光照；提示清撤销历史。
- RECOVER-06 P1 极简提示：仅状态短字与启动菜单可选继续/新建，未保存或存储失败有文案且手动导出始终可用；不加常驻大面板。8正12反，360/393/430触屏、桌面、键盘、隐私窗口、权限禁用、双槽为空、拒绝恢复；不以绿色图标独立表示成功。
- RECOVER-07 P1 多标签和隔离：唯一同世界稳定key/世代，写入检查记录版本，第二标签仅警告冲突并保住另一个完整候选（不互相覆盖、不隐式分支污染）；不同来源或用户切换无读取、无上传。10正14反；同一revision不同内容、同名seed、时间戳回拨、存储访问被拒、跨 tab 快速编辑。
- RECOVER-08 P2 联合真浏览器：模拟关闭/重启（不是实际断电）→恢复现有几何六缓冲、光照hash、真实玩家入口→继续建造→导出；损坏最新版回退上一版，测试不可用环境手动导出；测近10次高频提交的体感和内存，不阻塞渲染。10正14反，桌面+触屏+file/content路径分别验，原生真实Android及断电持久化未验就WAIT。
共同门禁：保留37/37 save tests 与当前适用全回归；真正 IndexedDB 行为必须浏览器实际测试，memory stub 不是持久化验证。真实入口联测≥10正14反，精确 BASE/TREE/SHA256、正逆再正、A/B/A、已有作品不丢。发布前按新规则仅全验通过的完整范围可接main，不能把独立前置PASS当作产品；不创建新远端分支。若依赖、真实载入或稳定存储环境缺失，WAIT_INPUT。
