# Vector World｜分支选择与退役登记（2026-12-29 北京时间17:44）
本文件是后续开发模型**先读的仓库入口导航**，不是新引擎或生产变更。快照 [branch-inventory-20261229.tsv](branch-inventory-20261229.tsv) 记录28个产品仓分支和精确commit，另任务仓单一main。独立比较基准为产品main c24d267347167d932f0bc8b84139ff7ddfd53852，tree 031f1e56c44b5c59385326641c1f3e8a7841e388；任务仓在本次记录之前是 d07eb7cf9f570f6abe0cc21d5a406eca783c7f29。每次开工必须实查最新头、准确写branch/commit/tree；已有任务明示精确候选基线就按任务重建，绝不凭分支名称或更新时间猜最新版本。
 
## 单一入口
| 用途 | 正确入口 | 必须避免 |
| --- | --- | --- |
| 生产游戏或原引擎基线 | handlast/vector-world main；固定实际HEAD SHA | main2.0/任意exp、pilot、test-combined |
| 任务、研究、当前待办 | handlast/agent-briefs main：README、TODO、priority-index | 把任务仓当游戏源码 |
| 工具/补丁档案 | vector-world archive/verified-tools，目录 archives/verified-tools / reviewed-receipts；明确证据状态 | 从整条归档分支开生产开发；把只收件归档当已通过 |
| 当前自由创作/材质真实累计候选 | exact tree 5dd4c1943d799a302a314c49ae98295d1d745831，按[完整累计精确重建包](https://github.com/handlast/vector-world/blob/2da84a6cb545f2123d1ea282c641bb3c88cb582e/source-baselines/creative-material-realism-1-exact/README.md)从产品main固定commit重建真实源码，并核 tree；审查入口 review/creative-material-realism-1 b1b59d037dcdc64c9d44bc849a350d6d7c1b5f13 | 从review取证目录直接开工（其包含patch/HTML/报告，不等于已经应用实际代码）。不能复建则WAIT，不私自换main |
| 三渲二与连续拖绘当前返修 | [最新任务](batches/helium-cel-gesture-real-consumer-rework-20261229-1720.md) | 起同义研究架构；未验Helium消融/未Sol独验不交Astra |
| 旧ABC、美术规则及视觉证据 | 对应review/art与art分支，仅按任务明确依赖或查证使用 | 将历史候选当默认或混合任意多个branch |
| 开发输出 | 独立工作区和任务专用可逆增量；临时分支需要明确用途/实际基线，提交接受后转入授权归档 | 未批准更新产品main、跨分支盲合并、任意覆盖原提交 |
 
## 清理第一阶段（17:35批准，17:40全部完成）
对全部28分支实际比较：9个严格祖先（ahead=0），其中main2.0是历史版本基线，第一阶段建议保留；其余8个均经所有者授权、实际SHA与PR复核及GitHub删除状态确认，仅删除branch ref，未删源码/提交。已比较主仓仅开放PR#3，head patches/revise-44-offline-rework 不可删。已删除的精确8条：
- `exp/material-face-profiles` @ `5a6b030e3736590e9a4c9ec3b6941ab859b7510a`（main已包含，落后50提交）
- `exp/playtest-freeze-diagnostics` @ `ac312dfe96498be14b5773cd53c2680eafba0214`（main已包含，落后51提交）
- `exp/procedural-city-facades` @ `49ba65c60e84857253547ec80109ef21b927a5b9`（main已包含，落后49提交）
- `exp/shibuya-deathmatch` @ `793f345b00a9231ac54006bae36ed1b2adeb9aef`（main已包含，落后48提交）
- `integration/shibuya-main-20261219` @ `8afa200d7bd6523f5232a09d3ebb8f1900a3c8b9`（main已包含，落后47提交）
- `pilot/character-rigs-and-7km-stress` @ `9c199fb4759446d9fba8a600fa88af2ba6c20f84`（main已包含，落后58提交）
- `pilot/shibuya-chase-and-skill-aftermath` @ `7bb109ba4a9808049295b623e9937c01af5faae1`（main已包含，落后68提交）
- `refactor/domain-presentation-authority-v1` @ `b2c8b45b28280b5f968369921a10d626018d4553`（main已包含，落后45提交）
 
不清理未合并的唯一成果：艺术规则、城市材质原件、真实试玩/报告，历史眼睛/引擎试验和WIP，PR#3，以及两个归档分支。即使文件看似重复，也必须先逐一核完整树/依赖/证据并有持久可恢复引用，然后单独审批；不能以ahead>0的分支直接删除。不要创建第二个archive来替代清理；后续可考虑用明确的历史标签保持唯一提交，先取证和验恢复。
 
## 操作与恢复
删除前重新读取远端 main 与所有候选SHA、保护、开放PR、在途任务；若名称/SHA/状态变化立即跳过；只精确允许名单，不通配符。当前所有远端列表标protected=false并非允许删除，一律按上述规则。历史分支恢复：在任务仓查TSV完整SHA，与main重新确认祖先，从授权接口创建同名分支指向该SHA；不需要重写main。历史12月19日恢复记录仍在archive/branch-cleanup-20261219 eeb94df69c45c26d78574c4b6e491d95cde08b91。删除后必须重新枚举远端并核 main、archive、review、PR 未变化，记录实际删除数量和保留数量。
 
## 为模型的简短强约束
“先读此表和当轮任务，明确实际源码基线（分支/commit/tree），再改代码。归档分支与证据分支不是默认工作分支。新建分支要写用途；完成且已归档后退役，不保留重名入口。未经所有者确认不更新产品main。”


17:40 独立API回读：28→20；所保留20个分支的SHA全部与删前一致，main c24d267、开放PR#3保持。17:44归档分支新增真实源码重建包及17:37独验，archive合法前进至 2da84a6cb545f2123d1ea282c641bb3c88cb582e，产品main与其余分支不动。此后新任务必须先从精确源码入口重建，不能重复旧main research-only返修。
23:13 CRAFT-2 有限实际累计候选已独验及留档：[实证](https://github.com/handlast/vector-world/blob/fa015dba370f01df9bb2a0bd6a6e7b91e14319b0/reviewed-receipts/CREATIVE-MATERIAL-CRAFT-2-20261229-2305/INDEPENDENT.md)。从精确 R2 79bb1d5dfa0ee27a29c9c4fd9815f972a6f23017→当前 754fd43538a82a850921c900cc053cf67258cbfd，正逆再正精确，根515/515、23/23软件WebGL2原始帧SHA精确一致、真实三木饰面与最终拖移误差0m、W+连续绘制，回退六缓冲；玻璃三时段真实贡献和2×2 A/B/A归零。木纹仍规律、砖水泥近似、无新的真实倒角/接触影/几何扰动，美术未通过，真实用户硬件WAIT。原包60/60、28归档文件核回读；[真实增量和原交付](https://github.com/handlast/vector-world/tree/fa015dba370f01df9bb2a0bd6a6e7b91e14319b0/reviewed-receipts/CREATIVE-MATERIAL-CRAFT-2-20261229-2305)。已发实际HTML，产品main不动。**今后玩家候选前置从最新精确754fd树开始**：沿此前R2重建链再用此归档forward.patch（76894B SHA c3cb32af79b5dbadbb06b1e26c3fa35a22196e38bb1727af2bc31864ec91b5fa），核真实tree。不得拿档案分支整条当代码。已领取的前置先在原精确基线完成并注明，再按新TREE兼容/联合，不重复领取。H1–H15仍未完成，CREATIVE-MATERIAL-CRAFT-2合装已结束，不启重复Astra，等待Helium新回件。
