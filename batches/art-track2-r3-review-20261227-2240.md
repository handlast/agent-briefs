# 22:40 影格 R3 独立复核

5真原件61264B，原文件hash逐一匹配；基线 ART-GRAMMAR-1 60b086bf24ee2de539083231789032951184d3bb/tree9c7ac29492ce8518ccd5242b0c2521561c07c578。四项实际顺序应用 d8b491fc92cc77e41fd4f6c91cdb64a3d24664c1→532effeb80a8f756902ca006048333c0046473ea→ab257b7c9edfdd6ebb4f6fd884d418f5c7b20cdc→30379aed89e993f9fb05d35fa477a4e8e02396b4；逆向实际恢复原树。Node24、repo Three r180，原始4测试文件全部通过。

- 645/648：三seed11/23/31真实办公/百货六楼，前一轮伪toneBase 6/6拒、旧错误尺寸mask 6/6 WAIT，有实质改善。但跨seed正常幂等+恢复各仅4/6；真实 generateBuilding 返回 id/block/archetype/spec/parts/instances/emitters/occluders/paletteColors，不返回 lot，spec不含 seed/version，R3 Map 以缺失字段拼 key；同楼ID不同seed会共用旧基线。真实同ID改变一合法目标构件颜色后 stock 6/6抹掉该色。648完整伪造2×2数组、任意source/camera/frame且没有buildingId仍6/6 PROVIDED（不是PASS，却不能视为实拍）。要求共享真实源身份和纯显示状态，不添第二套注册表，不自动改玩家原色；真截图不具备时 WAIT_INPUT。
- 646：90栋实际对齐后0压扁，1/10/30原测试过；独立真源6缓冲/静态几何仍有未联合字段：应随Y变换的真实instances 464/464不动、197 emitter、233 occluder 边界不动，stock显式条件下三seed共30/30几何变化。不是一个完整可调用真实显示楼：修复真正同源consumers（保留上部厚度、实际合法地面带），禁止stock变化或夸大真实结构/生产。缺可用生成端口时WAIT。
- 647：三seed预算1真实signBox/signFace同时保留（单独诊断关闭overlap检验，不能声称完整交互验收）；R3原测试组30无孤立。保留组逻辑，真实建筑返回 block 而非 lot.block，现跨块检查及角地源仍可缺失跳过；实际街段及世界局部面、开口复核缺口，不把名字当空间证据。

四项保留 P1 REVISE；645/648同源问题准备交Dot小型共同工具封装，勿再让Helium重领；646/647仅返工真实辅助构件同步/stock和真实街段身份/几何，保留已通过旧反例，不重写视觉；无实战/原生GPU/真实屏幕证据。产品main不变，652任务260来源。
