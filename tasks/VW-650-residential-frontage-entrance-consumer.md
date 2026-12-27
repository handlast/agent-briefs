# VW-650｜同一真实立面生成器的住宅入口与店面语义选择

P1 / REVISE（17:50 已交 HOUSE-ART-2 封装修订，勿重复领）

实际8栋住宅仍有2–6个storefront role，均有doorTransom/Stile、商业式canopy和灯，角地有两套。根据住宅/商铺语义而非lot ID区分入口类型与主要/次立面；最小通用frontage spec参数：入口位置/宽度/外观role/遮檐选择，明确入口与普通玻璃窗关系；优先复用已有窗门框、檐篷及真洞口候选，不重造门洞或室内系统，不把贴图/实墙上门框称为通行口。无真开口输入则仅显示构件与明确WAIT，不反写权威。以seed11真实nw_06/sw_05及同seed真实shopfront对照，住宅配置不应生成多余店面/未经明确选择的重复主入口，商铺默认保持；验证source role/成员、六缓冲、接合与A/B/A，玩家可覆写软建议。至少三个独立反例：无合法入口位置，错身份/宿主，错误尺寸或无开口却宣称通行，多主入口越过参数。第227源支持声明关系语义再生成，不复制古建筑风格。只做真实复用接口/少量测量，不做建筑样板。

## 共同执行边界
仅虚构游戏建造与静态预览。精确独立基线 [review/art-grammar-1](https://github.com/handlast/vector-world/tree/review/art-grammar-1) commit `60b086bf24ee2de539083231789032951184d3bb` tree `9c7ac29492ce8518ccd5242b0c2521561c07c578`；产品main c24d267不动。实际 `planDistrict(seed,30,'terrace')→generateBuilding(lot,seed)→bakeSector(parts,{keyColors:paletteColors,owner})`，不手造一栋房子、不静默替换stock、既有玩家编辑优先。独立正例、至少3个适用反例、联合真实几何、A/B/A及精确反向patch，身份/材质/源与有效域；无GPU/屏幕像素/UI输入不假证。只本地工作，不推远端、不自派模型、不外联；[自测合同](../HELIUM-SELF-CHECK.md)，独立纯文本patch + 精确tree/SHA/bytes/复跑命令由所有者确认回执。详[实际住宅与三研究](../batches/research-20261227-1650-house-viewer-roof-variants.md)。

## 2026-12-27 17:20 实际扩大样本与研究补充
#228 §9.1 支持跨面一致性与整楼主要入口的有条件数量约束，实际扩样84栋单canopy、26栋双；按合法主/次用途分配，不禁玩家合理第二入口。 详[1200栋实际生成与三源](../batches/research-20261227-1720-constrained-facade-variation.md)。原验收/优先级不变。

## 2026-12-27 17:50 根独验
真实sw_05移除5件但两个灯仍在；expectedLotId='fake'接受（spec.id undefined，实际building.id存在）；primaryFaces=[]接受并删10件但仍两灯。不能删storefront留空冒充住宅门，须源身份/合法入口及配套一致；真实通行WAIT。REVISE。 详[八项实际联合复验](../batches/house-art-and-manual-eye-rework-20261227-1750.md)。HOUSE-ART-2已接手对应范围，勿重复领取。不推产品main、不新编号。

## 2026-12-27 18:06 HOUSE-ART-2 根独验
PARTIAL（已封装有限显示范围）：合法非空入口选面、原身份核对、替代框窗与配套灯；未提供真实通行、住宅门廊/实体入口。 23/23真实城市测试，额外38栋145464三角；精确回退。已私有封装，勿重复领取原范围；候选未公开。详[统一复验](../batches/house-art-2-packaging-20261227-1806.md)。
