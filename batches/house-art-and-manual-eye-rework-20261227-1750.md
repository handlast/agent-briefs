# 17:50｜住宅美术四增量及手动/眼睛四返修实际审查

两个基线严格分离：美术候选60b086bf24ee2de539083231789032951184d3bb/tree9c7ac29492ce8518ccd5242b0c2521561c07c578，产品main c24d267347167d932f0bc8b84139ff7ddfd53852/tree031f1e56c44b5c59385326641c1f3e8a7841e388。十件原附件79174B、8补丁74608B；8/8 SHA256精确、独立tree与逆向一致；美术联合9b3ff2a6675b65b7766230c0442d545a63f61059，main返工联合6f7332b2b68fbbd678cae3eab21ab6e49a9a7c68，分别逆向精确回各自基线，产品仓未推。实际Node24/Three r180 JS 6/6、Python unittest 9/9。原生GPU/屏幕/通行或运行主线未验。

- VW-350：REVISE：registry读取world/lot/revision/source_bundle及buffer.file；真实R3 record.json为world_id/building_id/scene_revision/source_bundle_sha256及buffer.path，两真实nw_01/ne_01均EMPTY_SOURCE_FIELD:world。另以自签7文件内容'not real geometry'及形式合法hash，伪record仍注册。复用可信R3/EYE-STATIC-1采集与源校验，不能只读自报manifest。
- VW-351：REVISE：旧bool/NaN/bary拒，数学内核保留；共享350 registry拒实际R3 schema且接受伪记录，非可信绑定。按真实公共数据合同修，不重造测试夹具。
- VW-634：PREP_REVIEWED（有限离线）；delete→copy同ID真实拒RETIRED_INSTANCE_ID_REUSE，合法undo恢复generation1和原位置；两个棱柱实际24三角联合3→5→3m哈希7a728ffe4171→dc733314a3ed→7a728ffe4171。限单ledger内存语义，不等于跨会话持久/生产。
- VW-635：REVISE：旧梯形、LOD/Float32反例拒，轴对齐实际联合正例可用；30°旋转矩形x拉伸.5，输出相邻边归一化点积=-.1240347而非0，反向拉伸被 NON_RECTANGULAR_POLY拒。用自身轴或限定接受轴，保持输出域和可逆。
- VW-649：真实屋顶改position；nw_06连续x=.6重复yaw 0→π/2→π，回z/1:3仍π/2，原503ec3aff2cb与2816980e67ea→dae6e6ac92c9→1554bf9415b3不等；spec.gableRise 1.511875与实际3.260651脱节，occluders仍旧。相对原真实source spec派生、配套一致、重复与撤销回真。REVISE。
- VW-650：真实sw_05移除5件但两个灯仍在；expectedLotId='fake'接受（spec.id undefined，实际building.id存在）；primaryFaces=[]接受并删10件但仍两灯。不能删storefront留空冒充住宅门，须源身份/合法入口及配套一致；真实通行WAIT。REVISE。
- VW-651：真实nw_06两合法非均宽[2.8,4.4]/[4.2,3] touched=0、position均503ec3aff2cb；正测仅验布局合计不执行实际变体。ID实际win0/sill0/head0/vmul0_1/screen0等不是/b数字/；NaN锁值仍接受。原规划有限核心保留，但实际生成器变体未消费。REVISE。
- VW-652：实际count3 spacing .6合法；count9 spacing .12接受8处相邻重叠（实际hash8d15bc711fd6）。源槽、合法密度/间距、拒重叠、重复/恢复稳定。保留可编辑正例。REVISE。

所有者17:46确定像眼睛模块一样持续用真实有效增量封装住宅工具，而不是生成单栋样板。649–652已由单个标准速度高级任务 HOUSE-ART-2 接手复用及修正，不重复安排重叠返工。647–648等其它范围不在此轮；缺依赖只保存有限成果。公开候选及产品main不动。新增4已回候选，634有限晋级，402散装候选=74PREP/243PARTIAL/85REVISE；645登记17/116/291/221、230来源。
