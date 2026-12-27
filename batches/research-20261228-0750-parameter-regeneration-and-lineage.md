# 07:50 三源：规划提交如何才成为真实生成参数
#309 Robert Aish (2011), DesignScript: Origins, Explanation, Illustration, pp.1–8, Computational Design Modelling. DOI 10.1007/978-3-642-23435-4_1, https://link.springer.com/chapter/10.1007/978-3-642-23435-4_1 ; 作者机构全文 https://damassets.autodesk.net/content/dam/autodesk/research/publications-assets/pdf/designscript-origins-explanation-illustration.pdf#page=2 。将依赖建模与脚本协调，参数变更沿变量/几何依赖传播。这里借鉴现有生成函数参数与消费端依赖协议，不引入新语言，也不宣称其工业软件机制直接适用游戏。

#310 Onshape FeatureScript - Defining feature types，官方开发文档 https://cad.onshape.com/FsDoc/feature-types.html 。参数及上游特征变更会重新执行当前特征，查询在重新运行时求值。它说明表达式和选择意图可以作为输入，而非以旧输出几何作输入。这里只采用在当前代真实源上重新计算的原则；不把宽度/开间规划会话的提交等同于生成器执行。

#311 Jiri Kripac (1995), A mechanism for persistently naming topological entities in history-based parametric solid models, ACM Symposium on Solid Modeling and Applications, pp.21–30, DOI 10.1145/218013.218024；https://doi.org/10.1145/218013.218024 ；作者稿原文镜像 https://quaoar.su/files/papers/misc/Kripac%20-%201997%20-%20A%20mechanism%20for%20persistently%20naming%20topological%20entities%20in%20history-based%20parametric%20solid%20models.pdf#page=1 （文件名为1997，实际PDF版权/会议稿为1995；1997期刊扩展 DOI10.1016/S0010-4485(96)00040-1 不重复计）。通过历史建模实体对应关系区别保留、变化、拆分与删除；不是靠显示面序号永远不变。结合此前Bidarra等#39，来源链与玩家明确语义复选分别验证。

## 实际仓与已验边界（本轮静态复核而非新实测）
- 产品main c24d267347167d932f0bc8b84139ff7ddfd53852，grammar.mjs blob a8f231227b1c4b67efc72ab22436382ed85f3807，实际65–70 frontageW/lotDepth，180 totalH派生，225–226 generateBuilding重新deriveBuildingSpec，633/651 buildFacade实际生成。旧官方文档/计划不能增加新参数。第24套LAYOUT-EDIT-1为PLAN_ONLY，实际七缓冲不动，证明预览/撤销的数据语义而非已改窗；需真实参数支持和实际候选生成、重新校验当前源再考虑写回。旧460/462 460/462此前实测宽变更窗中心歧义已登记，最新PREP_REVIEWED有限，不宣称旧缺陷未修。485 PARTIAL需真实谱系。
- [VW-460](../tasks/VW-460-paper-interactive-grammar-anchored-repeat-resizing.md)：已有11:54 PREP_REVIEWED，暂不重领。后续实际规划写回前从真实生成器的参数输入开始：主线grammar.mjs实际 frontageW/lotDepth输入，楼高派生，generateBuilding重新deriveBuildingSpec；当前LAYOUT-EDIT-1规划不能写回。用原460宽度+0/+1/+2/+6可辨反例及现有603/605真实当前源（按实际有权前置选择），若要支持计划开间数必须显式可用生成器参数并由调用者验证写回；禁止反向改显示数组，禁止替换seed/覆盖旧几何冒充参数变化。保留无效预览清除，重生前后真实间距/窗中心、LOD与身份差异、回退。若参数不支持直接标WAIT。
- [VW-462](../tasks/VW-462-paper-interactive-grammar-local-override-reconciliation.md)：已有11:54 PREP_REVIEWED，暂不重复领。下一联合规划写回把精确对象命令、已授权的语义选择和新一代明确重绑定分开；旧+2m两个对称窗不应因排序选任一个，+6m的唯一中心只在授权语义后迁移。借鉴历史拓扑对应与真实当前查询，不把ID字符串或祖先关系本身当授权；同值再次生成也须新版本，已确认选择不能复用。与当前A1/A2/B的真实身份、只读当前源和历史拒绝直接组合，保留真实未选对象。
- [VW-485](../tasks/VW-485-paper-feature-naming-feature-lineage.md)：已有PARTIAL，仍需实际参数边界谱系而非为美术另造id。当真实平面分割/合并，记录生成操作及旧新真实边界对应一对多、多对一/删除/新增，身份/来源和投影覆盖分别验证；同key或相同字节不代表可跨代编辑。按当前A1实际活动源、R3固定源边界分开，若固定源与生成器更改冲突继续WAIT，不修改旧哈希。以真实可重复前置、未修改楼、真实边界几何/面积及明确旧引用失效为门禁，不承诺完整B-rep引擎。

3个旧号备料，未增加编号、不重发；652唯一任务、311来源，24套归档，21页邮件无新增，cursor不变。夜间5h余8%、周30%，等待约10:49正常刷新后按白天保留30%，无高模在途。不改产品main。本次仅虚构游戏静态建造/编辑，不做实物、物理或攻击。
