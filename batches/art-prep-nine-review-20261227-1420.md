# 北京14:20｜美术前置四项与自由建造/风格五项返修根独验
产品main c24d267347167d932f0bc8b84139ff7ddfd53852/tree031f1e56c44b5c59385326641c1f3e8a7841e388。10附件65691B；9/9 SHA256、独立树前缀及反向应用精确，联合tree 7eff459a97dad283e1cf42a4480b333823cd194f，Node24.24.0/真实Three r180九原脚本9/9。以下区分材料可使用与工具权威验收，产品main不改。

## 美术前置（四项PARTIAL，保留已证材料给Astra）
- VW-641 PARTIAL：来件明确外部候选未取得，真正重放的是stock；validatePreflightRequest在候选='deadbeef'、claimedGeometrySignature='forged_other'情况下仍返回true，所谓第七缓冲是palette而不是真实triangle_member，不作证明门禁。**根实际补齐其关键前置**：从公开仓取到 d55e2bbcd92f75ee9b01c2f457c76e53d32a94cb 视觉候选四个原件，检查基线10a9fb36与当前c24d267四路径blob全部逐字节一致（city/shaders b683177、tw_live_material_bridge 1b01fab、tw-city.test d8fb267、tw_live_material_bridge.test 34ccd8c）。原样四文件置入独立当前基线，git tree 902af7277228ce2d3511cb8807793b8959a8bfe3，Node24/Three真测试17/17、逆应用检查通过；未合入main，真实屏幕/GPU实战WAIT。逐字节候选patch 44946B，SHA256 88a299d3c19ed299785a9c4be3cab9962870c2dfcf6de94381adf430619b972f，根已保存。该候选只改善材料/光照，不改建筑语法。另Opus原文已核 [docs/vw_tokyo_art_direction.md](https://github.com/handlast/vector-world/blob/art/vw-tokyo-art-direction/docs/vw_tokyo_art_direction.md)，原blob de4bdf8a4d6ce61ffce4bf481ffd79ab3ce54389。
- VW-642 PARTIAL：实际3种seed×5种真实原型代表共15楼的参数、真实bake与5类型已证，可直接用数据；首层/开间/退入参数有值，窗墙比诚实WAIT，勿当视觉偏好。另根实读实际90楼各类范围见下列研究补充。validateSampleInput接受lot={id:'fake',archetype:'office'},parts=[]，不能当真实源门禁；保留真实消费者数据，不要求再写一套验证平台。
- VW-643 PARTIAL：实际街道布局、固定道路宽及树数等提取有用；根实际三seed和两count树坐标/街道几何不变。validateLandscapeProbe({seed:11,count:30,propPosition:[1,100,1]})仍true，无真实实例绑定。只采真实读取的资料，不能自报fakeProp=false当来源；森林/水岸/曲道路仅提案，当前范围诚实。
- VW-644 PARTIAL：八案例出处逐一核。城市的[作者原文(300 Ivy)](https://www.archdaily.com/990889/activating-the-edges-how-to-create-lively-active-streets)、[东京书评](https://www.ark.fi/en/2025/02/a-human-sized-metropolis/)、[巴西首层案例选编](https://www.archdaily.com/1124101/between-public-and-private-the-ground-floors-of-10-contemporary-brazilian-buildings)可作限定概念资料；Miyashita用tag页并非该项目证据，替换成[竹中项目页](https://www.takenaka.co.jp/design/works/miyashita-park/)或[设计方Jackson Teece](https://jacksonteece.com/project/shibuya-miyashita-park/)；Trakt官方[设计/材料](https://traktforesthotel.com/design-and-materials/)确认真实项目、灰木板与森林视线；Looking Glass Lodge [建筑师官网](https://michaelkendrick.co.uk/ux-portfolio/looking-glass-lodge/)确认真实斜坡、树木与大窗；Timber Nest [项目专页/建筑师文字](https://www.archdaily.com/1026559/timber-nest-cabin-quentin-desfarges)确认林间路径、实体木材和景观窗；[Tiny Glade开发者访谈](https://80.lv/articles/exclusive-tiny-glade-developers-discuss-bevy-proceduralism-publishers-cozy-games)验证程序化交互迭代不是建筑实体参考。Dezeen原两URL本工具不可访问，换上述真实明确项目来源；仅概念观察，无从图片推工程数据、不复制作品/资产。validateReferenceCase只检https及两个标志，不能当真实性门禁。实际可用的八案例备课材料由根补齐，保留。不是新风格生成器。

## 五项已有返修（5项REVISE）
- VW-633：过去height1e100拒、局部baseY精度检查有用，新增正常范围约束。但宽0.0002m、origin=[10000,0]真实烘焙后的全部x只有10000，世界平移后Float32宽度消失；必须用真实世界转换/烘焙后的非退化与有限域，不只局部Math.fround。
- VW-634：深冻结及scope前缀有改进，但同prototype ID再注册不同origin=[99,0]可直接覆盖，copy旧对象仍使用新原型；copy.id==prototype.id(canvas_a/a)仍接受，undoLast和deleteInstance接口从旧版删除。恢复已通过的原接口和既有语义，禁止同一已有版本覆盖及原型/实例身份冲突，勿从头写。
- VW-635：重复角/NaN pose拒有改进，但旧seedVal=NaN检查被删，真实烘焙aSem非有限。统一源和编辑合法范围，保证旧反例仍拒，不能靠重写丢回归。
- VW-626：getChain修改父字段实际拒、整数楼层修；R3缩减R2的11支持字段为5且删除materialRoles/hardDomains/PROPOSAL_ONLY/default passthrough。实际resolve(null)抛错，neutral_compact userOverrides floorRange=[30,40]通过越过原父/子限制2..8；保留R2功能只修根因，真实未消费字段忠实标提案。
- VW-632：R3另复制了整份StylePackRegistry到vw632StyleRef，实际传626的registry被拒；七项第七仍paletteColors不是triangle_member，仍仅读CITY_PRESETS并非实际city.setPreset；共同数据源不允许复制同类注册器，复用真实626 + 实际createCity readback，天气继续诚实WAIT。

正常有界633→634→635联合依然存在：2×3×0.3m、复制两件、真实24 tris，两唯一实例ID，y拉高3→5m，A/B/A position hash前缀 c7d445a1f065→5f94f9a59731→c7d445a1f065。保留。不以UI/GPU通过自称、未合入main。

## 给下一合格Astra的决定
四项前置的资料已有足够真实来源供设计ART-GRAMMAR-1最小阶段，特别是根重放旧材质候选和真实建筑/街区参数；四项工具仍PARTIAL，不能无条件把它们封装成生产门禁。现有艺术候选只改shader，不等同新建筑生成规则；先让Astra独立构思，后对照参考和真参数边界，选少量通用设计规则并实际多seed生成。真实非都市/文化语法与可自由编辑继续分开。637登记(P0=17/P1=108/P2=291/P3=221)不变；新入池四PARTIAL，400未封装候选=72有限/243部分/85返工；212研究来源（同批研究补充）。
