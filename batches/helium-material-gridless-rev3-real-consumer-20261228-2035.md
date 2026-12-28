# Helium 高优先增量返修｜20:35（A-E 独立复验后的真实失败）
19:58 收到5 patch和报告，原件均 SHA256 一致；基线 c560a1b99efd3212130c1c57ef1efb36ca8a0305，联合精确 tree 5fa38e6bc429306aa5d4eacd6826ed771dc1f2db。Sol Node24独立116/116、五份reverse check、软件WebGL2真实A/B/A、额外真消费者测试。报告 SHA256 7d9495a62158ee93dec3f79fb44a0842e62df7582f9db00c1fc787ec4eb7b65d。此次只返工明确失败的B/D/E，旧成功范围保留。无新编号、不重复重写现有app，产品main不动。

## B：UV 锚点单一事实事务（VW-187/393/430，REVISE）
- 原adapter另有锚点Map及历史，真实board.move后adapter.undo错误删除创建锚点。historyDepth仍1、锚点读取null；直接board bake 与adapter bake UV差3.74985；setUvAnchor没有真正更新board revision/version，旧preview仍能commit。合法bark copy写入后抛错、revision从1变2且孤留新件。显式wood/world move后undo变local、恢复UV差0.397312。
- 要求复用真正创作事务、同一明确权威字段、一个历史/版本链，预检后原子提交，错误不变更；旧preview token必须失效，do/undo/restore/copy/move/resize/材质换色后真实六缓冲与UV一致。恢复必须跨实际新消费者实例，不能只回Map。13个实际角色未有默认须按已有合同处理：未知/不支持显式状态，不能硬凑。参考实际编辑器最新候选已另一路在做，禁止重复其app，先证明真实端口；每次变化仅本地合法。
## D：尺寸和独立厚度合同（VW-659，REVISE）
- 9m旧失败已修复。目录不过界称1000m，实测真实port：499.99/500通过；500.01/1000拒 INVALID_SOURCE_SPAN。resize/move另有500m限制。
- 使用真实共享合同及可调用端口，不扩大产品有效范围、不新定8m类限制。边界值、非有限、精度边界、创建/调厚/移动/恢复/多材料跨角色要一致；目录输出真实能力而非承诺。用户显式尺寸厚度不随材料被覆盖。
## E：真实宿主与穿模防护（VW-633/636，REVISE）
- 极端±1e308距离溢出修复通过，旧有限修正保留。实际旋转45°真实4×2m板的AABB空角(2,2)，适配器返回hit:true，真实Three射线0 hit。伪造不存在hostId/version仍返回true。
- AABB只作粗判，最终从真实board检查当前宿主ID/版本/代际、实际边界/面及最近有效命中，而非外传常量。拒绝过期/不存在宿主、真实空角/孔洞、竖直无顶面、NaN/Inf、超预算；合法相接、搭放、真实旋转面、不同厚度可通过；玩家有意相交不等同非法。与现有开口、接头专题一致。只普通虚构几何创作，不声称生产碰撞/物理。
## A/C 保留有限可用
- A VW-431/434：本次GLSL tie反序修正软件WebGL2 A=B=A，18 draws，8 programs，37476 city triangles，GL 0，非画质收益。旧另一个反序 line149 作为小欠账，待真材质联合，不重复做本条。
- C VW-621/671：真实world/local×all/interior/exterior UV零差、3类road覆盖拒绝、旋转真实洞中心0hit/墙体2hit，离线显示PASS。可准备通用真实接口（并不证明实际UI/GPU/生产）。
## 执行与交付
先B/D/E三包，6个编号；每包8真实正例12代表反例、联合6正8反，以上历史失败逐条必须重现后真正消失。真实端口和原件、Node24/真实Three；不得把假对象、源级字串、单测成功替代实际消费。F/G/H仍依赖审核，无法真实合装就WAIT。只交独立相对精确基线的增量patch和测试报告，基线/候选tree/SHA256/字节/逆向，不推main，不外联。优先复用19:37已经验证的前置。