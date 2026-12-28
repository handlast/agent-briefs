# 五份比例/墙漆/开窗/阴影准备补丁根独验（17:16）
限定普通虚构建筑显示，ART基线 60b086bf24ee2de539083231789032951184d3bb / tree 9c7ac29492ce8518ccd5242b0c2521561c07c578。五件合计41866B，逐件原SHA256、字节数、tree 5/5精确，单件正逆各5/5。联合应用 tree f16b4d93225cb6f088583a5d683d034e8c57ecf0，联合逆向回到基线。Node24实际运行五个独立脚本，内部 47/47 PASS（Node runner显示5/5文件）。只新增 tests 与 tools 10 文件，零生产显示/生成路径改动，不能称已经有画面提升。

|原号|结果|独立证据|
|--|--|--|
|643|PARTIAL 只读|旧FIXED_CAMERAS.pedestrian.pos[1]=100现在抛TypeError，旧18/12复原；明确65m仅lot_distance_65m_heuristic，非真实block LOD。|
|642|PARTIAL 只读|真实 stock/terrace 90+90栋，上层玻璃6431/5294，与15:20一致。实际 nw_01 worldW=16.202597/worldD=14.743406、局部spec.w/d恰好相反14.743406/16.202597，尺寸参照须标世界轴/本地沿街面，不能混用。室内净尺寸仍UNKNOWN。|
|671/621|REVISE 新饰面|实际真实 nw_01/core/main 门外墙赋 satin_exterior #c8d0cc 仅返回描述记录；将该记录绑定至原件后实际 bakeSector 的 position/normal/aCol/aUv/aSem 五缓冲逐字节一致（未消费）。并且描述返回的 poly/z/origin 与原件是同一引用；Object.freeze(new Set) 仍可 add('glass')，实际玻璃就能被错误当墙面。需要真实面域消费与不可变/受控角色，不另起工具。|
|651/654|REVISE 新窗口|测得真实同型比例1506/1991=75.64%、1245/1639=75.96%，可保留作证据。实际 seed11 terrace nw_01/main/f3/front/win0 宽3.6→3.4m，两端各缩0.1m但窗台、上框、竖梃均原对象不变。真实 Three r180 bakeSector 射线在原窗边内5cm，A第一交点玻璃0.2999995m，B改为 core/main 0.4399999m，证明没有按完整宿主面更新边界，原窗洞语义及立面闭合不能由这个单片算法保证。应共用门窗宿主/窗布局求解，整体改变对应面域，不单独平移玻璃；原 HOUSE-ART-2 通过范围保留。|
|299 独立只读审计件|REVISE/不另封装|classifyShadowCasterRole('not_a_material') 被当 opaque_caster；worldTexelScaleM 固定0.134，并非实际光向/盒/尺寸派生。与已真正接入的另一路299候选不混，使用真实渲染源的既有修复路线。|

## 两项挂起依赖明确
- 439 对端缺少 tree 80d98df95c331ea6ad7919a30607e0873fb71fdc；该精确树已经可以从公开归档重建，非另起任务：以 ART 60b086bf24ee2de539083231789032951184d3bb 的临时干净工作树为起点，依次应用 [LOOKDEV-1/forward.patch](https://github.com/handlast/vector-world/blob/archive/verified-tools/archives/verified-tools/LOOKDEV-1/forward.patch)（SHA256 6b54b78e1823af2103e9e879e56102744e761a3759ca9325c2729a2d8daea773，tree7d4d30569a7fb7013b6dd93dbc3868e212107feb）、[MIRROR-1/forward.patch](https://github.com/handlast/vector-world/blob/archive/verified-tools/archives/verified-tools/MIRROR-1/forward.patch)（SHA256 9b7ba09a39a7d6b2b3d6e04b5c94c582f701f9d412f51642d429238c56028f22），使用 git apply --index 并核验最终 git write-tree 正是 80d98df95c331ea6ad7919a30607e0873fb71fdc。此为原合法的只读显示基线准备，无推送/重命名/新增分支要求。新遮挡修订仍待原件。
- 677 rev3 尚未随件交付，应在另批 main c24d267 基线中验收，不混ART。
- 306 软件WebGL已由Dot独验三组，真实原生GPU待；另一路299精确实证 REVISE，见[17:06审核](vw299-shadow-real-consumer-independent-review-20261228-1706.md)。

## 优先方向
所有者明确“材质衍生出构建，构建可以随意组合，材质决定光影”。按单一材料/表面源、独立厚度/几何/身份、真实材质消费者的路线，自动生成约束与玩家自主选择分开。将墙面拟议变体转成实际可见、可复用的统一表面响应，非贴图特例或生成单栋；修后再验同一几何用不同材质、同一材质在多种构件和尺度上的可读性，实际光照昼暮和恢复。现在不把纯报告当通用工具，不变优先级、不推产品main。
