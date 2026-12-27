# 00:20 三源＋真实来源取证与7项增量独验（北京时间）

## 新三份一手资料（#270–272）
- #270 [SLSA v1.2 Build Provenance](https://slsa.dev/spec/v1.2/build-provenance)：来源证明区别实际执行平台、输入与解析后依赖。对本项目只借用明确可信边界、解析后的真实源和实际调用记录，不引入SLSA/in-toto、签名服务器或新框架，不宣称达到供应链安全等级。哈希由调用者自行产生不代表可信。
- #271 [Git hash-object 官方文档](https://git-scm.com/docs/git-hash-object)：对象哈希由对象类型和实际内容确定；应区别 Git blob id、SHA256 原始文件、tree及引用，路径/过滤器也可能改变入库结果。复用已有真实git对象/patch校验，不混同实际消费者通过。
- #272 [Node v24.24 Assert](https://r2.nodejs.org/dist/latest-v24.x/docs/api/assert.html)：严格比较区分类型、检查真实深层属性，拒绝操作要真正触发异常或结构化失败。深比较本身允许两边NaN相等，所以仍需独立数值有限性/合法域及真实字节验证，不能相信对象深比较等于有效几何。只复用现有测试入口。

## 605三真实seed独立取证
当前588+590真实联合树00e0eb03已通过原单测，但还不是共同真源。真实seed11/17/23的nw_01为387/578/795件；每个真实lot cx+5后position、aUv七缓冲中的两项确实变化，旧tags与新生成tags逐项仍完全相同，旧tags验证3/3 true。合法groundH改8米亦真实position/aUv变化，但将实际编辑楼作为validateTagsAgainstBuilding的对象输入，仍接受旧默认tags 3/3 true；伪tagStatus=FAKE/geomRev=-1又3/3 true。独立恢复原楼，六烘焙属性/index全部相同（本次probe实际哈希为五attributes+index，未检查第七个triangle_member，不把六缓冲冒充七）。此说明不能仅重算标签数组判断来源，应绑定真实生成器调用、seed/lot、spec/实际几何版本及当前合法输入，保留合法非默认高度；同源验证须区别合法编辑和自报edited。605仍Dot首选，619/620/538下一联合包沿同一实际来源；不另造编号/验收器。

## 七份新回件验收（不是生产合入）
真实7patch+1报告109532B，7patch和报告实际字节齐，七SHA与来信清单匹配。固定 c24d267/tree031f1e56c44b5c59385326641c1f3e8a7841e388，独立七树及实际逆向逐一回到原树；实际共同树8fa187388fafc3e07ee5978489e021d5a91e13d5，联合反向check通过。真实Node24/Three r180同时在共同树执行七原测，7/7测试文件，140/140内部声明用例（56正84反真实跑过）。这只是原测试共同树复跑，不是七模块真实跨调用联合验收。以下为根新增的实证失败（虚拟游戏展示/编辑范围）：
| 编号 | 原已改进／可保留 | 独立新增缺口 |
|---|---|---|
|572| 三个真实仓内室内JSON可解析；NaN、缺/反向门洞拒 | 将实际MAGNET未测绘记录改survey=true、提供格式合法的全a伪hash仍通过且显示“已测绘”。须绑定真实原件或明示未核验，不能拿格式自证。|
|573| 真实seed隔离基础、局部颜色及回退 | 真实11/17/23 macro/detail均列相同387/578/795成员，LOD字符串不改变真实几何范围；getBuildingProvenance泄露可变真源记录，改hash后伪key查询3/3通过。须实际tier及不可变版本，真实消费者不重新造楼。|
|612| 真repo源码hash、宽深域和7项hash含triangle_member范围 | 同3seed实际paletteOverride glass=0/ffffff均保存+materialize成功，七buffer完全相同3/3；实际材料参数被静默忽略。暂只可信宽深有限域；未支持应拒或WAIT，绑定共同605真源。|
|575| 原缺PNG、文本fake renderer拒；读取官方实际机位 | 3个25–27B仅PNG签名/宽高、无有效图像内容的反例，B seed改17、A2机位改，仍READY_FOR_VISUAL_REVIEW。拒假证；真A2可独立渲染且像素完全相同，不能简单用哈希相同判复制。真实像素必须实际采集过程；保留可运行采集清单。|
|582| 同registry的别名引用/最后一次释放有效 | 两个真实registry登记同一真实Three对象，A release后B仍持有1但disposed=true，material/texture/geometry三组全复现。采用明确的唯一管理器或共享所有权边界，不能为每个模块单独计引用。|
|606| 实际createCity默认旗标补齐、回调隔离等原反例通过 | 同seed/count/preset从shadowSize128到256返回deduplicated=true，合法配置变化被静默忽略。所有真实影响场景的配置必须参与归一与去重，非支持字段明确拒；保留已验flag部分。|
|585| 非有限/负数计数拒，基本跨上下文差分 | 伪getContext返回对象且isContextLost()=true，generation=NaN/-1/'fake'仍3/3 CAPTURED。必须用真实已注册上下文及实际context loss/restore代际，离线夹具只能标OFFLINE/WAIT，非原生GPU证据。|

结论：七项均存在实测剩余问题；612保留原PARTIAL，其他维持REVISE。不要再逐个让用户半夜发回重复修订，先做605、619/620/538，然后第三批572/573/612/575可用内核与真实预览源联合；第四批582/606/585资源组需与现有614真实浏览器前置或合法独立scope结合。614本次没有patch，按WAIT_INPUT等待实际双WebGL2而不是凭状态声明补齐。各组满足真实单一消费、优先已有工具；没有真实屏幕/硬件/生产一律未验。34项和14项冷启动暂无实收，不重派。原任务门槛强化5正8反/高风险8正12反/联合6正8反仍有效，各测试有实际意义，不靠数字判通过。652登记，272来源，产品main未动。
