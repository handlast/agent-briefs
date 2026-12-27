# 2026-12-27 北京11:47–11:54｜14补丁独立复验
16附件字节数、14补丁SHA256/独立tree、14逆向tree全部吻合。原始单测28/28（各独立Node24/Three r180，仓内loader）；14份+原590 clean git am --3way联合tree be251505310ed8d8a033b92c3304c2ecc66ae2c2，29/29测试。588/590同一实际generateBuilding调用 specOverride={floors,floorH,groundH,totalH} + onPartTag，seed11 nw01 387件/387 tags/groundH8。未改产品main或实际游戏；原生UI/GPU/实战WAIT。
旧反例460/462/569/588/594/597/599/604均被提交的独立测试复跑消除，狭义PREP_REVIEWED；不宣称全部交互可用。588/590代码冲突解除，但605需真实合同联合后才算完成。
新6项REVISE：
615 collinear [(0,0),(2,0),(4,0),(4,2),(0,2)] DIRECT_BAKE, 首扇形会产生零面积三角；holes:'fake' 也直传，须明确拒绝非法holes、清除共线或拒绝。
616 有效U形但origin=[NaN,0] 调bakeConcaveParts得到非有限position；校验完整棱柱及分片元数据而非只poly。
617 合法4x3x0.4墙但origin=[NaN,0] 得非有限position；校验变换、范围、材质。不得改变原几何。
619 传lot nw_01、hostId nw_01、building ne_01, memberId ne_01/gf/front/doorTransom，返回hostId nw_01且接受；必须验证实际building和member归属及版本，不可重签异楼。
620 接受588真实groundH8的building，但重新derive基础spec groundH5.045067926，输出floor0顶5.205067926而非8.16，联合使用失真。必须用已验证的真实建筑spec/几何，或拒绝不匹配版本；空壳仍仅显示。
621 origin=[NaN,0]仍产生非有限部件，且封闭棱柱分层共享内部面不可称零重合面；添加真实缓冲与共同边界审查。保留既有颜色规则。


## 逐项分类
- VW-460 PREP_REVIEWED：旧NaN后遗留可提交preview已修；非法输入清空事务、旧反例复跑通过。仅宽度候选。
- VW-462 PREP_REVIEWED：同冲突候选重放被终态拒绝，旧反例过；只有限冲突选择接口。
- VW-569 PREP_REVIEWED：超安全整数rev序列化/加载均拒，旧反例过；保留有限variant会话工具。
- VW-588 PREP_REVIEWED：raw spec非法调用被拒；真实高度重生成和590同调用387件/387tags/groundH8通过。605尚需联合合同，不宣称已完成。
- VW-594 PREP_REVIEWED：错BoxGeometry/当前baked引用校验反例通过；只真实bake绑定的pick，不代表原生屏幕UI。
- VW-597 PREP_REVIEWED：onRelease重入pointerUp旧例仅一次提交；真实浏览器顺序仍WAIT。
- VW-599 PREP_REVIEWED：onPreview重入start/cancel旧例仅一次提交；仅事件事务模型。
- VW-604 PREP_REVIEWED：越视口框误选旧例被拒；仅屏幕投影候选，遮挡/真实UI WAIT。
- VW-615 REVISE：五点CCW含连续共线[(0,0),(2,0),(4,0),(4,2),(0,2)]仍DIRECT_BAKE，首扇会出退化三角；holes:'fake'也直传。仅补当前门禁：非法holes/容差及退化扇形拒绝或安全规范化。
- VW-616 REVISE：有效U形但origin=[NaN,0]真实bakeConcaveParts产生NaN position。补完整棱柱变换/属性/分片身份前置，保留凹分成功路线。
- VW-617 REVISE：4×3×0.4墙origin=[NaN,0]实际bake输出非有限position；补origin/role及完整真实bake入参门禁，保留矩形开口分区。
- VW-619 REVISE：lot/host nw_01传ne_01实际building及ne_01/gf/front/doorTransom，竟返回host nw_01。严格绑定真实building/member owner、版本，同一事实源，拒跨楼及伪造。
- VW-620 REVISE：真实588改groundH=8的building传入620，重新derive旧spec5.045067926，floor0顶5.205067926非8.16；联合结果失真。必须读取经验证当前真实spec/geometry，或拒不匹配，不改权威。
- VW-621 REVISE：origin=[NaN,0]仍生成非有限层；各闭合棱柱内部共享面不可宣称零重合面，补共享边界和实际缓冲反例，保留颜色规则。

已实际收到14份，原件私存。不重复派发已合格8项；六项仅修反例。产品main未改。
