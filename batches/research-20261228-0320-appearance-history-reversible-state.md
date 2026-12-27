# 03:20 三源｜解决外观事务历史与复用状态的实际缝隙
北京时间 2026-12-28。当前产品 main c24d267347167d932f0bc8b84139ff7ddfd53852、17套归档 eaf72cc0ed0c5b6e14d0d0d3633c861b86ee9652，等真实额度正常刷新。查 README/priority-index 与四个任务文档，保留现有优先级。本轮无新代码运行、无新邮件（原游标后21页），不假称以下候选测试已过。

## 新增三源（288–290）
- **#288** Myers, B.A., Lai, A., Le, T.M., Yoon, Y., Faulring, A., Brandt, J. (2015). *Selective Undo Support for Painting Applications*. CHI 2015, 4227–4236, DOI [10.1145/2702123.2702543](https://doi.org/10.1145/2702123.2702543)；[作者原文](https://www.cs.cmu.edu/~NatProg/papers/p4227-Myers-Aquamarine.pdf#page=1)。对比历史中跳过命令的重放模式与当前时刻应用逆操作的模式。原文对象是位图绘画，指出对象编辑有依赖歧义。映射到本项目：先确保普通顺序撤销，历史中间撤销若依赖或覆盖新状态则明确拒绝，不强行引入选择性撤销或照搬界面。
- **#289** Driscoll, J.R., Sarnak, N., Sleator, D.D., Tarjan, R.E. (1989). *Making Data Structures Persistent*. JCSS 38(1):86–124, DOI [10.1016/0022-0000(89)90034-2](https://doi.org/10.1016/0022-0000(89)90034-2)，[作者全文](https://www.cs.cmu.edu/~sleator/papers/making-data-structures-persistent.pdf#page=1)。保留多版本可读状态、区分仅最新版本更新和各版本更新。源论文分析链式结构，不外推其复杂度到 Three缓冲；当前先记录实际变化成员的旧显示值和有效版本，衡量复制字节/历史容量后才决定是否改容器。
- **#290** WHATWG HTML Living Standard，[§2.7 Safe passing of structured data](https://html.spec.whatwg.org/multipage/structured-data.html)，本日核阅 §2.7.2, 2.7.4, 2.7.11。区分数据复制、共享引用与转移后源失效；同一对象图内部可能保留共享关系。工程实践：只记录明确支持的普通数据和值/独立缓冲，不能复制Three对象后假装新资源所有权，不能把快照当可信当前生成记录。未要求迁移至Worker，未声称浏览器/GPU收益。

## 现有真实证据及共同工具
- VW561旧实际同成员顺次组A 0x112233、组B 0x445566，调用旧A.undo后回到13946823，覆盖B；原任务 REVISE。B组最新原测试8/8，但联合消费未验，[00:50 报告](research-20261228-0050-shared-module-contracts-and-appearance.md)。
- VW566既有五类角色方案有用，旧R2 poly/origin/z已隔离，但 paletteColors/spec/instances仍共享可变对象；有限PARTIAL，不可直接作为独立可编辑对象。562游标旧PARTIAL，待实际历史及颜色共同消费；577约束旧锁定撤销会改锁值，最新真实缺字段与cancel未恢复仍REVISE。
- [ENGINE-CONTRACT-1](https://github.com/handlast/vector-world/tree/archive/verified-tools/archives/verified-tools/ENGINE-CONTRACT-1) 已有活动LOD成员真实范围、写色独占/原色恢复、variant precedence；[PREVIEW-CONSUMER-SAVE-1](https://github.com/handlast/vector-world/tree/archive/verified-tools/archives/verified-tools/PREVIEW-CONSUMER-SAVE-1) 已有当前bridge key与原配方重新载入。故历史应消费这两个真实接口，不能新造第二套颜色写入器或重新解释范围。已存在FREE-BUILD-CLOSURE工具对几何尺寸实施独立事务，不能简单把材质历史与几何历史混在一起，除非实际Source合同共同支持。

## 建议下一组 B-HISTORY（仅静态可复用工具准备，不抢A1）
先用原B组三票的合法内核，在实际相同 seed11/17 两楼、至少三个不同成员直接消费当前 display 色会话。最小目标正确地保存一笔多件操作、按时间撤销/重做、重载时失效、建立合法方案目录；选择性跨历史撤销非本阶段目标。若外观层当前没有真正同一所有权来源，先给有限合同和清楚WAIT而不扩大范围。
|编号|建议正例|必须拒绝或保持不变的情形|
|---|---|---|
|561|合法同楼多件原子提交；A→B后先撤B再撤A真实aCol逐字节恢复；不同楼相继编辑保持独立|旧A直接undo不可覆盖B；组内一项失效版本或不支持色时所有目标不改变；跨楼假同名；重复ID、NaN/非整数、隐藏LOD；零变动不新增历史|
|562|提交三笔、撤两笔重做一笔、再提交新笔；旧redo尾分支不可用；重载新版本生成新历史或明确旧历史不可消费|空历史/连续点击/失败的撤销或重做不移游标；拒绝把旧对象键用于新加载；失败不能导致部分已改颜色与游标相互矛盾|
|566|两楼真实角色备选目录；合法方案与独立局部覆盖按当前会话可读，未改几何与原角色，随后恢复真实基色|没有适用角色时原样/明确不可用；未知方案、任意材质、伪角色、修改返回palette/spec/instances不得反写原楼；已有合法选择保持|
|568|延续02:50准备，全属性与源归属检查、实际两个实例颜色隔离及最后读者释放|不能将独占副本称共享或将正常颜色差异当底模损坏；篡改normal/其他几何属性、旧共享身份、重复释放均需实证|
|577|先提交有效布局，再作独立有锁会话，取消恢复上一合法proposal，锁明确独立状态|缺必要边距、无解、旧历史与新锁冲突，均保持当前合法状态；不把未知约束自动变成软偏好|

测试时记录前后实际成员范围、aCol及非编辑几何属性、实际历史长度/游标/版本以及源是否不变；比对 real bake/读回，不凭自报字段。三种不同真实合法源与历史失败优先，遵守8正12反、联合6正8反下限但不凑数。记录真实CPU复制字节与耗时（未测就不填），不预言持久数据结构内存优势。只有当前支持的静态显示入口可交付，其余实际UI/GPU/联机/生产WAIT。A1仍优先（457/458/459），本批补充既有B/约束候选准备。652登记不增加，研究290个来源；没有重复派发。
