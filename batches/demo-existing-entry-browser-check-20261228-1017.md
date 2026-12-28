# 10:17 双Demo已有入口的独立浏览器取证
用户催进度，Helium最新两封为返工，尚未返回完整Demo。根以实际归档候选独立实跑，交两张真实截图。仅软件WebGL2，非原生GPU；没有新实现、生产接入或声称完整玩法。
## A 已证实编辑入口
合装包 candidate 926cd4e7fc78a058d4e16bbdd77a4cca14620be9，Node24、Three r180。根运行既有 `python -B tools/editor_gesture/browser_check.py`（CHROME 为工作环境可用Chromium，EVIDENCE_DIR独立输出目录），Headless Chromium158.0.8127.0 + ANGLE SwiftShader。脚本全过，errors=[]，pixelABA=true，真实程序化鼠标由2.30m拖宽到3.007011510449195m，revision2→3，undo回2.30m revision4；A/A2 canvas png SHA256 5f34a38bfed400759021dabcd1a570c567546c30573616c097c38fe73e86f3f9，B 6fb6746bc414f8f2e1f1953b66f415d2c399baf350b334c8ba22267ca69d0b93。真实高度、厚度、平移、逃逸取消、相机/视口、外部旧状态及相机操作复跑。尚只是两个矩形构件的原入口，不是完整房屋自由搭建界面；A新增放置/换材/门窗应复用现有真实事务和宿主，不重新造数据。
## B 已证实现有都市预览
原ART-GRAMMAR-1 base 60b086bf24ee2de539083231789032951184d3bb。四艺术增量FACADE/STYLE/DATUM/STREET合接排除重复索引，代码共同树2808a2f4fc203e9849ba085be985478cff1a2118。当前真实浏览器入口仍是已有 /tw-buildings/city/?art=terrace&seed=11&count=1&preset=day，使用 planDistrict → generateBuilding → bakeSector；不能因四包共树就宣称四新增消费者均进入页面。Python静态服务器根目录web；Chromium同环境。调用页面已有 `__city.set({seed,count,preset:'day',cam:'aerial',animate:false,frozenT:0})` 和 `__city.pixelHash()`：
- 11/1栋：e5faa1a9a86eebc3e255ebec1d4be57827837d5eb797e1bfee922ffcfd8054a5
- 11/30栋：办公8/幕墙5/住宅8/商铺5/商业4，1e6fb6b31262c04e4c1d6626dd97f93f624e8ae2b07786d592ca41333918900d
- 23/30栋：办公9/幕墙5/住宅7/商铺6/商业3，890d27bec0ed1ef6fa8364a21590e84fac143b4355eecc31b17fad98dbfc7ec1
- 47/30栋：办公9/幕墙4/住宅6/商铺9/商业2，666b485976dcce8f146730ddd1342485d83e27e9a40f0415fc0f5e59b0d4e72f
- 回11/30：pixelHash精确等首个11/30，errors=[]。开关真实数量和种子，非静态假效果图。截图含UI性能文字可能不同，故A/B/A以实际canvas pixelHash为准。用户收到两个实测截图，完整A/B尚缺Helium实际交付。这个轮次不启动高模：10:16实际5h36%周90%，主线未动。
