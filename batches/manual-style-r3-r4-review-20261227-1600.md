# 北京16:00｜自由部件及风格五项 R3/R4 真返修独验

基线 main c24d267347167d932f0bc8b84139ff7ddfd53852/tree031f1e56c44b5c59385326641c1f3e8a7841e388。6附件 50398 B，五补丁45882B；原件全部字节/SHA匹配，独立树均精确、每个反向精确，联合tree d8b71406daeca2782e579a31c007573a00661406，联合反退一致。Node24 真实 Three r180 自测5/5，但实际深度反例仍存在。

- VW-626 REVISE（16:00）：已恢复11字段、null默认、旧用户override[30,40]拒越[2,8]，但父fields.floorRange=[4,10]、子仅hardDomains.floorRange=[2,3]无覆盖仍返回field[4,10]/domain[2,3]。处理子域收紧后对最终有效字段做验证；拒或明确有规则的覆盖，不静默重签。
- VW-632 REVISE（16:00）：复用真626、实际 city.setPreset 成功，uExposure day1.02/dusk1.04/night1.08，preset真实；但实际createCity没有消费resolvedStyle，base vs compact 两风格首block七buffer完全相同；allStyleIdentical只比较回填的ref，且现在只验证第一个block的17652三角。真昼夜 readback可保，不能宣称真实风格独立切换/整城七缓冲或天气已实现。
- VW-633 PREP_REVIEWED（受限真实矩形棱柱放置，16:00）：历史巨大高度、baseY、世界坐标10000+宽0.0002实际折叠、未知LOD均拒；合法矩形棱柱实际bake有限、12三角、世界AABB有界，限定内可用。非通用自由编辑/生产实例。
- VW-634 REVISE（16:00）：历史原型同名覆盖、实例等于原型的直接路径已拒并恢复删除/撤销；但 delete实例→register同ID原型→undoLast实际产生同名原型与实例；非法 widthM=-2,height=1e100仍返回sourceBound:true。复用633真实域验证；墓碑/历史命令防身份冲突，原件深冻结核心保留。
- VW-635 REVISE（16:00）：旧NaN seed已拒、正常3→5→3恢复；将实际 origin=[10000,0]、宽2的成员按中心缩成0.0002，返回后真实bake全部x=10000，仍接受；lod=bogus也通过。复用633真实世界非退化校验与有限域，不能仅检查有限，保持原构件不变。

实际联合正例：633→634→635 同源两个不同ID棱柱真实24三角，3→5→3m，位置 hash 7a728ffe4171→dc733314a3ed→7a728ffe4171；两面段分别同各自实例，A/B/A复原。没有新样板、生产/GPU/玩家编辑入口均WAIT。

结果：1有限 PREP，4精准 REVISE，原五编号不重复领。不丢正常核心，先修上述共同域/identity/真实消费者，不重写。散装候选398=71 PREP/243 PARTIAL/84 REVISE；641登记17/112/291/221，221研究来源。主线main未改。