# CREATIVE-BROWSER-1 街角工坊：实际可试玩初版（18:39 北京）

Astra 6.3 High Standard 完成独立候选。产品 main c24d267347167d932f0bc8b84139ff7ddfd53852 / tree 031f1e56c44b5c59385326641c1f3e8a7841e388，先合装 926cd4e7fc78a058d4e16bbdd77a4cca14620be9，增量候选 ae5528119e288117b0ba4f15cf2ad48741d2ab6d。根独立确认全部交付 SHA256、正反树、原样离线HTML真实 Chromium打开，零页面异常且无网络请求。产品 main 未变。[源归档](https://github.com/handlast/vector-world/tree/128a70be1a648e8b04cf9da94b31bb915204f708/archives/verified-tools/CREATIVE-BROWSER-1)，8/8原样读回。HTML 1,326,355 B SHA256 6c675b4b09276b0a4f8fe61457e9715dd0a3fb3f407116a7fe19c111a8f82b39，已送用户实际试玩。
- 真链：planDistrict→generateBuilding→bakeSector→原 createCity；手建单一 ManualPartTransactionPort、真实拾取、636/633/635/659，aCol映射为Three标准color，材质尺寸独立、撤销。第一人称不是这次完成的功能。
- 提交方 HTTP/file 各50项（13正17反、联合10正10反），原65/65、61/61、33/33和45旧脚本。真实画面换材42964像素变化、撤销零差。
- 原生 Sol 6.2 High 独立实际 Chromium：7初始可编辑构件和6栋，点击屋顶 concrete→metal→撤销、尺寸不变，点击放墙 rev10，厚0.18→0.72m，z[-.36,.36]，tile不变；seed11/17/4294967307/9007199254740991 真不同4批position/aCol哈希且手建revision不变；街面相机y1.68，零页面异常。根、Sol未独立复跑全部100项，限定实际试玩PASS。
- 仅支持拖动/滚轮观察、种子生成、构件真实选中、放置、宽高厚、换四材质、撤销；第一人称、鼠、存档、重做、开洞、坡地、其他风格、联机、原生GPU仍WAIT。Helium首轮7件REVISE独立，不能直接叠。
 
## 18:40 用户真实体验反馈
所有者不接受当前大右侧表单/工程调参界面，明确要求按 Tiny Glade 建造界面及操作习惯重做。查 Pounce Light 官方 [Steam游戏页](https://store.steampowered.com/app/2198150/Tiny_Glade/) 及[官方更新记录](https://steamcommunity.com/app/2198150/announcements/?l=english)。借鉴全场景建造、紧凑工具栏、上下文提示、直接选择和拖动以及材质选择；使用原创UI/icon，不移植其美术资源或源码。
原接口和真向量数据不变：下一版隐藏工程表单默认状态，底部紧凑工具条，选中件场景内宽高厚手柄、真实拖动预览与释放单次事务/取消，局部材质选择，撤销、种子与视角藏入精简菜单。数字界面仅高级可选。不以单纯CSS美化代替真实直接拖拽。原生Sol已接独立增量实施，原试玩版保持可回退，不改main。
