# VW-645｜影格 V2 街段调性键与真实材质选择端口

P1 / WAIT_INPUT（所有者须提供真实 ART-GRAMMAR-1 候选后才领取）

在 ART-GRAMMAR-1 实际 terraceSpec 之上，先从现有真实楼型 palette/role 与街段数据生成街段共享的调性选择，然后让现有 spec 的 wall/metal/spandrel 等真实消费；冷灰/暖砂/中性仅是可换默认建议、幕墙适度保留对位差异。现有 626/627/628 风格注册/消费者如有合格原件可复用，不另造 registry，不把 14 套旧色板硬套成统一颜色。以同一实际楼型跨街段不同调性、同街段不同楼型身份和材质层次均可区分为正例；未知调性、错 seed/版本、NaN 色域或规则覆盖未编辑楼等至少三个独立反例。用现有实际 bake 记录 aCol/role，颜色派生不得改权威几何。实际渲染有条件给相同机位，未有标 WAIT。

## 共同真实前置（领取前核实）
- 这是 Helium 前置工程小项，Opus 仅负责审美，不能把本文当工程已完成。等待所有者提供已交付的 `ART-GRAMMAR-1.patch` 原件（42471 B SHA256 4b502aecd3b30e678040c54cba66c1440d4a1b71e61780ab4a5d0e3a2f8d5912）；基线 main c24d267347167d932f0bc8b84139ff7ddfd53852/tree031f1e56c44b5c59385326641c1f3e8a7841e388，申请候选 tree 9c7ac29492ce8518ccd5242b0c2521561c07c578。没有原件时诚实 WAIT_INPUT；所有者确认可领取后独立工作。参见 [实际独验](../batches/art-grammar-1-review-20261227-1508.md)、[树位漂移复现](../batches/research-20261227-1520-street-placement-stability.md)、[Opus V2 原文](https://github.com/handlast/vector-world/blob/581bc731fc44c5f12827a35c4e26e2b4163894c0/docs/vw_art_grammar_v2.md)（DRAFT）。候选明确非实战，默认 stock 不变；所有者提供候选以前不要在 stock 上冒充已经有 terrace。641–643已有验收和已知树位漂移修复，不重复派。
- 交真实最小可调用实现或有界可行性材料，具体失败就指出现有缺口并标 WAIT_INPUT；明确独立增量 patch 相对确切候选 tree、测试/反例及回退，按 [自测门槛](../HELIUM-SELF-CHECK.md) 至少三类适用反例。不能靠新孤立验证器或对单栋硬编码美观来代替实际消费。只作虚构游戏非战斗建筑显示，不做武器/现实毁伤、真实承重或实际碰撞；不推产品 main。所有者确认邮件发送，不能自行外联。
