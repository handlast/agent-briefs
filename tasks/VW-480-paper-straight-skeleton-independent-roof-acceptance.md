# VW-480｜直骨架自动屋顶：自动屋顶独立几何验收与现有建筑兼容

状态：REVISE（北京13:40最新根独验；仅离线工具）
固定产品main：`9b03fe4767bcee809bf2a7d79878bca23d84a215`（handlast/vector-world），tree `0738805e6b949020a3b9575502c6ccff714609ed`。

## 来源与范围
Aichholzer、Aurenhammer、Alberts、Gärtner（1995），*A Novel Type of Skeleton for Polygons*，Journal of Universal Computer Science 1(12):752–761，[DOI 10.3217/jucs-001-12-0752](https://doi.org/10.3217/jucs-001-12-0752)，[期刊全文](https://www.jucs.org/jucs_1_12/a_novel_type_of/Aichholzer_O.html)，[TU Graz 机构页](https://publications.ist.tugraz.at/abstracts/aaag-ntsp-95/index.html)。借鉴多边形边界内移生成屋脊、边塌缩和凹角分裂事件、坡面对应边界。原创实施、不复制论文原图及代码；只研究游戏几何生成，不作现实建筑工程保证。区别VW176墙屋顶收口约束、457–464建筑语义编辑、465–472街区布局。本批支持自由轮廓自动生成屋顶，将来乡村与城市共用形状规则，合法平顶保持现行方案，不改生产。

## 独立工作
使用真实主线捕获一个城市楼顶及可合法获得的乡间样本，适用范围内再加自建矩形/斜凸/L形有解析真值的候选；设计独立验证器核对骨架树在一般位置的拓扑、事件时间、边-面关联、投影覆盖、坡度、共享脊、三角及完整真实属性。独立运行三次A/B/A，不依赖前七项回执。

## 验收与反例
真实源+独立算法/解析真值，明确不支持孔洞/退化的情况；伪造拓扑正确但交叉/错面、漏面、改时刻、错误坡度、回退未真正执行等必须拒绝。记录CPU、输入输出hash及独立完整覆盖；实际玩家编辑、碰撞与硬件GPU均未测则 WAIT。

## 交付
- 仅新增 `tools/vw_straight_skeleton_480/`、`tests/test_vw_straight_skeleton_480.*`、`docs/research/VW-480-STRAIGHT-SKELETON.md` 独立必要文件；不改生产、原工具、不推、不自行派代理，不依赖其他新候选。
- 固定真实基线/源文件hash及调用链、实际原始输入/输出字节和SHA、独立正反例、复跑命令与CPU实测。不能把论文复杂度或合成数据冒充真实引擎性能；未来玩家编辑、WebGL、原生GPU、生产碰撞、联机未实测明确WAIT_INPUT。
- 每项独立纯文本patch、报告、SHA与字节，4–10项合并一次由所有者人工确认发送；不打ZIP、不含私人文件。


## 2026-12-25 独立复验：REVISE
A/B/A只抓源元数据，几何验收固定合成10×6矩形；全体三角平移100m、倒绕、空/负时间、断开骨架、假footprint仍PASS。用独立实际生成屋顶三个版本、完整顶面与原材料来源，逐项拒绝反例。
保留原有限内核；本次仅离线，禁止直接合入生产，提供原编号独立文本补丁及真实证据。


## 2026-12-27 13:40 根独验
VW-480 REVISE：原平移、反向、空事件旧反例拒；将第6三角替换为等面积第5三角并复制源ID，漏/重面仍valid=true且两面积60。独立检查覆盖的并集、交叠、真实源标签和闭合，不能凭总面积/自报拓扑；保留已证检查。。详[20项独验](../batches/helium-20-rework-g3-20261227-1340.md)；保持真实GPU/UI/生产WAIT，不推产品main，不重复派现有号。


## 2026-12-27 13:50 三份来源与真实反例补充
按[屋顶覆盖与参数特征身份合同](../batches/research-20261227-1350-roof-coverage-feature-identity.md)中本编号的条目，保留已证功能，真实核当前生成或编辑版本和局部面属性；未满足依赖标WAIT。不重复编号，状态维持REVISE。
