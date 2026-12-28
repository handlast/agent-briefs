# 11:25 两批 terrain / seed R2 独立复核（12份patch）
实际14附件共113620字节，12份patch SHA与报告声明、原字节数匹配，原件留私有邮件；仓库只存审核及任务合同。基线 c24d267347167d932f0bc8b84139ff7ddfd53852/tree031f1e56c44b5c59385326641c1f3e8a7841e388，Node24.24，原12份逐个精确git apply --check/--index/write-tree、原单测、逆回真基线。8+4两组可形式共树但不代表语义一致。原测106+80=186/186（实际逐文件JSON）。A8共tree2fc957d19c8409770a9731455286eb34b5a83352；B4共tree4fd699a04de0996ace32edc3e4160f056dae0027；12共treebfcd826a163d4f0b9c7e185112b455152d8f8e8a，完整逆向恢复031f1e56c44b5c59385326641c1f3e8a7841e388。以下独立实际反例均由根执行，不是推测。产品main未改，双Demo未回。

|任务|精确候选tree|原测试|
|---|---|---|
|223|0d8965733c8ca6befc8146d3488bcc59ecaa062b|13|
|224|ce7ba7129cb385a0026b3cd1c5c78d6e3def1009|13|
|225|ce93de9fbe14f219c401f1af43b8792a03801076|13|
|226|2ad7c23e7d4550705e827e58ec053a9bebcbea54|13|
|227|614d0b94084520dd70d9e3cc22e048389a6ab130|13|
|465|3fb846e41153d07fe6093916415865c78b1f3d89|14|
|469|bbc146f459aa40f42ade1d8b6f77db6dc4308d9e|13|
|673-A|daea6fa5a4d377520ac76c6e79f26b33603aef6c|14|
|660-R2|69d358870752cb3805d197862ff51ef98bd36fa7|20|
|663-R2|d4ebe8ab73caa56f9fee3e16a002bae47bcf0903|20|
|664-R2|97d7b569323e89d360c69a4fd85f88efa5a78dd3|20|
|673-B|946987bcf708df2d9b98f42ab90840b246d53de1|20|

## 实际反例及有限可保留部分
- VW-223 REVISE：原13/13。传入heightSource:()=>NaN仍ATTACHED（未调用/核真实source）；有限坐标[-1e308,0]→[1e308,0]得Infinity长度仍ok。保留类别和有限常规折线度量，只对真实有版本高程消费者取样；无依赖WAIT，有限结果/重复ID/方向测试修实。
- VW-224 REVISE：原13/13。有交点(a0→b10高度渐变)在x=1真实高度1，与另一边高度1，应同层却用两整边中点5/1判错层放行；T点未分段和两不同ID同坐标零长边均ok。保留结构化边key，必须按实际交点插值与明确拓扑关系，T/Y/端点/共线和零长反例修复；不伪造桥层。
- VW-225 REVISE：原13/13。包含非邻接重复点ring [[0,0],[4,0],[4,4],[0,4],[0,0],[1,1],[2,1]]仍ok闭合面积15.5；null下一顶点直接抛而未拒。保留普通凹面/凸面面积工具，检查重复/重叠边和实际分割后的道路图/临街边；不重造街坊验收器。
- VW-226 PARTIAL：原13/13；真实seed23、30地块、buildStreetscape 137 parts、asphalt top0、sidewalk top0.16、20路灯y0.16均重现。可作为旧平地来源审计保留，不是地形生成/非平铺面/真实调用入口成功，连接建议仍WAIT，暂不独立封装。
- VW-227 REVISE：原13/13。仅2个端节点加双向重复同一边被计为2条，使平均度2、断头比例0（实际独立无向一边平均度1、断头比例1）；保留非重复边的方位熵及高差诊断，重复边和源拓扑验证复用224，不能以合成有机小样当真实地图指标。
- VW-465 REVISE：原14/14，实际30地块审计可保；ghost、非法block、NaN seed/cornerYaw、frontageW=-1全通过validateLotRecord。要真实ID/位置/朝向/尺度/来源派生合同；保留19字段检查和边界校正，旧历史错源反例不通过不得声称真源绑定。
- VW-469 REVISE：原13/13；真实frontYaw+π被当合法前向，纯伪造{baseY:.16,frontYaw:1,frontageW:2,lotDepth:2,id:'fake'}也ok。正确sin/cos方向向量可保，需真实路边/入口锚点和实际高程source+revision，不能只验单位向量/常高。
- VW-631 WAIT_INPUT：两组候选虽可共存于tree，均无实际非平地几何/街道与建筑入口共同高度消费；不能把两个673同时装入，不解锁联合；先选一套公共高度语义并验证真实采样后再消费。
- VW-660 REVISE：R2原20/20；旧null/constructor/options NaN/冻结问题确修；但0011自动变文本，未明确文本模式；篡改seed.mode/version/hash被重新规范化不报，imaginary单栋建筑类型可接受，城中村实际styleId urban_village_pingshan却在种子注册表不被支持，额外数组属性静默丢弃。保留int64规范化核心；解析方式、配方字段/校验、共享唯一风格与类型注册表，再真实消费；不重启另一套解析器。
- VW-663 REVISE：R2原20/20，修正确真实lot字段，30/30有限、count60拒；但都市和城中村同seed所有lots完全相同、首栋真实generateBuilding.parts字节相同；新增两条streetSegments y=0、z=0/15均横线，仅kind写organic/branch，不是真实路网。不要再反复修标签，等673+223/224实际源，接同一真实地块生成及道路显示；旧格网兼容。
- VW-664 REVISE：R2原20/20，旧假roof/constructor/office限制确修；但伪造shopfront三件{role:frame/sign/concrete,id:'fake/gf/front/...'}仍获matchedGroundHostCount3；旧请求snack_breakfast_stall类型消失（非声明的变更）。保留5类数据候选，不能把伪字串/role当真实门窗宿主，复用现有共享目录/角色源和665的房间真实依赖。
- VW-673 REVISE：两份候选原14+20/20，真实不同seed丘陵有变化；B独立相邻chunk边界同seed同坐标精确一致可保。A提供Gaussian特征，B提供flat/hills/valley周期函数；同seed11同(0,0) A=0.7924749124、B=-2.114，接口units/schema/profile冲突，不能并存为事实。A flat伪source baseY NaN直接返回NaN，seam对同一函数两次调用是自比；B seed11与4294967307样本逐项相同（|0 32位截断），与长seed目标不一致。先复用一套版本化源接口，独立两侧分区样本、完整seed保留、不冒充非平地显示；在真实消费者前只可用受限采样内核/研究备选。

## 后续排序：不把工具数量当成绩
先统一673两个候选的公开数据合同，并通过660共享seed/风格/类型注册、665等待真实房间，解决真实地形采样→街道图→地块→显示源。465/469按实际共同源精修；223–227仅必要时局部修既有算法/验收，勿量产重复工具。663等真正路网/地块公共源而非反复补标签。226仅可作为固定旧平地只读审计。两个实际Demo优先，需等真实回执；此批全部不是完整城区或可玩场景，631仍WAIT。仅虚构游戏显示与建造编辑，不涉及现实项目、实战或真实通行保证。原号跟踪、不新编号、不自动启动高模型。
