> **00:39 最新真实源码入口**：[一键重建第14步](REBUILD_PLAYER.md)，从公开 main + 固定 archive 增量自动重放14步；根两次14/14精确验证。对端不得因直接查不到候选tree便报“私有源码”，先执行脚本。真机/真人另验。

# Vector World｜分支选择与退役登记（2026-12-31 北京时间00:02）
**00:02最新真实玩家候选第14步 ee9bf7321eac1730f894f1dbf511ef675c70a6ff（手机/桌面线条控件，已有直接建造保留；真实用户反馈WAIT）。第13步b80d57a7为精确对照。当前在途Helium按原任务基线，不动产品main、不新建分支。**
**23:27历史第13步真实玩家候选 b80d57a7c1c5455fb2b68a9362f6bf1199918f97（选墙或地板材质即桌面鼠标拖绘；实际体验待用户确认）；dbf3d352第12步是对照。已有在途Helium保原领取和树。无新分支，产品main不动。**
**22:45历史第12步有限实验候选 `dbf3d3521d802af47274b6c674efe3551aa4482f`（原连绘A默认，控制点B可选；用户已收到、真人反馈WAIT）；前11步27e92仍用于精确对照。已有在途Helium保持原领取与基线。不动产品main，严禁新建分支。**
**18:52历史第11步第一人称试玩候选 27e92b3a65f5cc31b84a2fb2b2bb34dd2f8935aa，用户实玩待反馈；原 b80bae644 为十步基线，已领Helium前置保持原精确基线。第11步见末尾CREATIVE-FPS归档，产品main保持。**

本文件是后续开发模型**先读的仓库入口导航**，不是新引擎或生产变更。快照 [branch-inventory-20261229.tsv](branch-inventory-20261229.tsv) 记录28个产品仓分支和精确commit，另任务仓单一main。独立比较基准为产品main c24d267347167d932f0bc8b84139ff7ddfd53852，tree 031f1e56c44b5c59385326641c1f3e8a7841e388；任务仓在本次记录之前是 d07eb7cf9f570f6abe0cc21d5a406eca783c7f29。每次开工必须实查最新头、准确写branch/commit/tree；已有任务明示精确候选基线就按任务重建，绝不凭分支名称或更新时间猜最新版本。
 
> **12月30日13:20 用户实玩纠偏：UI 和画风未达到目标，禁止再开新分支。** 当前唯一累积试玩基线 `b80bae64408c29c8adb8d39c101fb9f82d9940c1`（CREATIVE-UI-01–04，狭义操作通过，64199076为第九步）；H13/H14 UI 与 H7/H8 画风提升为当前 P0 验收闸门（原正式VW号/领取不变），暂缓低收益新增工具/其它扩展。所有新增交付在此基线隔离工作区做可逆增量，沿现有 `archive/verified-tools` 保存证据，所有任务沿 `agent-briefs/main` 更新；不新建远端或本地命名分支、不动产品main、不删除旧分支。先 Helium 真实入口与消融（单一 app/index/shader 共同所有者有序变更），Sol 复验，再在实际额度允许时 Astra 小范围整合。只将同一最新版真实HTML交用户验证；未实玩或视觉不合格保留未勾。

## 单一入口
| 用途 | 正确入口 | 必须避免 |
| --- | --- | --- |
| 生产游戏或原引擎基线 | handlast/vector-world main；固定实际HEAD SHA | main2.0/任意exp、pilot、test-combined |
| 任务、研究、当前待办 | handlast/agent-briefs main：README、TODO、priority-index | 把任务仓当游戏源码 |
| 工具/补丁档案 | vector-world archive/verified-tools，目录 archives/verified-tools / reviewed-receipts；明确证据状态 | 从整条归档分支开生产开发；把只收件归档当已通过 |
| 当前自由创作/材质真实累计候选（仅试玩） | **exact tree ee9bf7321eac1730f894f1dbf511ef675c70a6ff**（第14步CREATIVE-LINE-UI，b80d57a7第13步对照，dbf3d352第12步），详见本表下方逐段重建顺序与[当前验收](batches/helium-tinyglade-playable-demo-15-20261229-2308.md)。5dd4c1943...是历史中间树，不再作默认最新候选。 | 从review取证目录或整个archive分支直接开发；误把只含前置的df191e2e等树当作实际玩家版。不能精确复建则WAIT，不私自换main。 |
| 三渲二、体积感及自由建造当前前置 | [H1–H15 总验收](batches/helium-tinyglade-playable-demo-15-20261229-2308.md)、[B25P-01–30](batches/helium-b25-prerequisite-parallel-30-20261230-0016.md)、[UI-01–09](batches/helium-ui-contextual-controls-20261230-0048.md) | 不重复领取旧任务；未做Helium真实消融、独立验收，不盲交Astra。 |
| 旧ABC、美术规则及视觉证据 | 对应review/art与art分支，仅按任务明确依赖或查证使用 | 将历史候选当默认或混合任意多个branch |
| 开发输出 | 独立工作区和任务专用可逆增量；不再新建分支；隔离工作区/可逆增量，验收后转入现有授权归档 | 未批准更新产品main、跨分支盲合并、任意覆盖原提交 |
 
### 当前玩家候选精确重建顺序（逐段已验的历史链，非新测试）
以产品 `main c24d267347167d932f0bc8b84139ff7ddfd53852` / tree `031f1e56c44b5c59385326641c1f3e8a7841e388` 的隔离索引起步；按序取每个固定commit目录内原件，不按archive当前HEAD或文件日期猜。每步前校验原件SHA与BASE，应用后 `git write-tree` 核实际TREE；任一不一致停止，不能跳段、用旧review替代或单独覆盖共享入口。
1. [9片完整主线→Realism精确补丁](https://github.com/handlast/vector-world/blob/2da84a6cb545f2123d1ea282c641bb3c88cb582e/source-baselines/creative-material-realism-1-exact/README.md) → `5dd4c1943d799a302a314c49ae98295d1d745831`。
2. [REAL-CONSUMER-2 forward.patch](https://github.com/handlast/vector-world/blob/c09545042fc7516a098283929a9fcf65e2a01304/reviewed-receipts/CREATIVE-REAL-CONSUMER-2-20261229-1824-astra/forward.patch) → `be877b9b22679d4e270b4ed8cc42518af0345d64`。
3. [1836回件原件目录7个0001–0007按序](https://github.com/handlast/vector-world/tree/4a4539bc80fbcc84c548f0f455465535a72e9204/reviewed-receipts/helium-20261229-2002-default-material-edit/original) → `da34bdeb4d674ec84f37944408cbb4d72bb2c499`。
4. [WASD-1 forward.patch](https://github.com/handlast/vector-world/blob/028e60d9968f8aba8793e9da044fa66e6b607db9/reviewed-receipts/CREATIVE-WASD-1-20261229-2036/forward.patch) → `dd5cc6f670139723b8c4f3823b859bb753e94c07`。
5. [WASD-LIVE-1 forward.patch](https://github.com/handlast/vector-world/blob/84513a3b96fa7718503cb4e9b84ae19a2373bb4d/reviewed-receipts/CREATIVE-WASD-LIVE-1-20261229-2116/forward.patch) → `75db890fb3a8557430a8454ddfdf7c083a34d8a7`。
6. [WASD-LIVE-R2 forward.patch](https://github.com/handlast/vector-world/blob/ede73d688a61aa724f50526784997adcbc3b1dc8/reviewed-receipts/CREATIVE-WASD-LIVE-R2-20261229-2122/forward.patch) → `79bb1d5dfa0ee27a29c9c4fd9815f972a6f23017`。
7. [CRAFT-2 forward.patch](https://github.com/handlast/vector-world/blob/fa015dba370f01df9bb2a0bd6a6e7b91e14319b0/reviewed-receipts/CREATIVE-MATERIAL-CRAFT-2-20261229-2305/forward.patch) → **`754fd43538a82a850921c900cc053cf67258cbfd`**。该增量76894B SHA256 c3cb32af79b5dbadbb06b1e26c3fa35a22196e38bb1727af2bc31864ec91b5fa，旧完整HTML 1671426B SHA8ed1aef426a366210faf0e441e5484d9dedd76115d6d5f07ec937c62c3787ddd。
8. [LIGHT-PORTABILITY-1 forward.patch](https://github.com/handlast/vector-world/blob/93fbf77fdf00685879a32f427afe5283b74cc74d/reviewed-receipts/CREATIVE-LIGHT-PORTABILITY-1-20261230-1028/forward.patch) → **`6362b1f97723a99bd49b27b1a6cd4b782876c7af`**。2629B SHA e822dc2b64f2b9b7ec51c8a970ada3a783f93e619ec1760cac8c9b2243129533，HTML1671478B SHA7a57b70bcb9c4758a32448d81f8c3fd794d9343c8b687e1f72b405363e732fd7，根实际正逆再正与重建字节精确。前七段历史已经核对；本轮仅对第8段从已重建754fd实际应用。B23–29的真实联合前置树 df191e2ec28d751843dba444d5e42445eab990ad **只能用于复验候选前置**，仍有实际缺陷，禁止替换正式试玩或作为无条件生产起点。原main不变，晚到补丁按回件自报精确基线独立核、重基线兼容后再消费。

9. [CREATIVE-SAVE-1 原forward.patch](https://github.com/handlast/vector-world/blob/8707746306ec5c0b3183701f96d2df2f6ba74e7e/reviewed-receipts/CREATIVE-SAVE-1-20261230-1310/original/forward.patch) → **`6419907613e2f81000c983add5cc6e52c00d6728`**。SHA256 587ed79ba3bfc49d4dcff45ef0e04ae695e01f7b11a250bac8689344b5baf9dd；根从精确6362b1f实际正逆再正与HTML字节完全一致，HTML1701587B SHA c679ee649ed400b34468ef0f505ecc5b41c18c411510c57f202e83219128815a。真实存档用户入口已过软件浏览器与独立558/558。保产品main和历史前置链，不混入未验倒角/H10–H12。
10. [CREATIVE-UI-01–04 forward.patch](https://github.com/handlast/vector-world/blob/130cdad7f5570e485eac10a43cf3dfc3c19977f2/reviewed-receipts/CREATIVE-UI-01-04-20261230-1514/worker/forward.patch) → **`b80bae64408c29c8adb8d39c101fb9f82d9940c1`**。正逆各20244B，正SHA a470ae4420516ad249b5ac4941792dd8d298b07d881a2cd4839e4dc23725418f，逆SHA23fb2ec69bb3f13e3b28073885560c77d5b45d4af2007462893f152d5c017922。实际最终558/558、三视口104/104及WASD完整；HTML1708509B SHA7d005ba51432b57f8cfe00e176fb2bdf890ad38a6c7b83284e68a6a9d932aa9d。只接app/index，不含H7/H8或倒角；当前唯一玩家候选。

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
“先读此表和当轮任务，明确实际源码基线（分支/commit/tree），再改代码。归档分支与证据分支不是默认工作分支。不再新建分支；在唯一精确试玩源的隔离工作区做增量，既有归档分支保存可逆证据。未经所有者确认不更新产品main。”


17:40 独立API回读：28→20；所保留20个分支的SHA全部与删前一致，main c24d267、开放PR#3保持。17:44归档分支新增真实源码重建包及17:37独验，archive合法前进至 2da84a6cb545f2123d1ea282c641bb3c88cb582e，产品main与其余分支不动。此后新任务必须先从精确源码入口重建，不能重复旧main research-only返修。
23:13 CRAFT-2 有限实际累计候选已独验及留档：[实证](https://github.com/handlast/vector-world/blob/fa015dba370f01df9bb2a0bd6a6e7b91e14319b0/reviewed-receipts/CREATIVE-MATERIAL-CRAFT-2-20261229-2305/INDEPENDENT.md)。从精确 R2 79bb1d5dfa0ee27a29c9c4fd9815f972a6f23017→当前 754fd43538a82a850921c900cc053cf67258cbfd，正逆再正精确，根515/515、23/23软件WebGL2原始帧SHA精确一致、真实三木饰面与最终拖移误差0m、W+连续绘制，回退六缓冲；玻璃三时段真实贡献和2×2 A/B/A归零。木纹仍规律、砖水泥近似、无新的真实倒角/接触影/几何扰动，美术未通过，真实用户硬件WAIT。原包60/60、28归档文件核回读；[真实增量和原交付](https://github.com/handlast/vector-world/tree/fa015dba370f01df9bb2a0bd6a6e7b91e14319b0/reviewed-receipts/CREATIVE-MATERIAL-CRAFT-2-20261229-2305)。已发实际HTML，产品main不动。**该次历史候选前置从精确754fd树开始；10:31历史更新见第8段，13:13最新见第9段**：沿此前R2重建链再用此归档forward.patch（76894B SHA c3cb32af79b5dbadbb06b1e26c3fa35a22196e38bb1727af2bc31864ec91b5fa），核真实tree。不得拿档案分支整条当代码。已领取的前置先在原精确基线完成并注明，再按新TREE兼容/联合，不重复领取。H1–H15仍未完成，CREATIVE-MATERIAL-CRAFT-2合装已结束，不启重复Astra，等待Helium新回件。


## 12月30日10:31｜H7 窄封装独验完成（仅已知五处兼容，非新增美术）
[独验](https://github.com/handlast/vector-world/blob/93fbf77fdf00685879a32f427afe5283b74cc74d/reviewed-receipts/CREATIVE-LIGHT-PORTABILITY-1-20261230-1028/INDEPENDENT.md)，Astra 6.3 High Standard 10:23–10:28实际完成。原件93/93核验。真实玩家候选754fd43538a82a850921c900cc053cf67258cbfd→6362b1f97723a99bd49b27b1a6cd4b782876c7af逆再正精确；根独立501+20=521/521。实际根三轮软件WebGL2共24帧正/背同相机日暮夜和真实5材，GL编译链接实际过，0GL/page/net错，A1=A2 8/8，B七组完全相同，晴日街景单像素蓝色差一级。限定5处反序smoothstep改合法下降，默认风格/交互保持。新的可玩审查源码基线6362b1f97723a99bd49b27b1a6cd4b782876c7af，旧754fd为明确前置；未改变产品main。完整离线HTML可重建1671478B SHA7a57b70bcb9c4758a32448d81f8c3fd794d9343c8b687e1f72b405363e732fd7；硬件GPU/真人/完整光照美术/体积均WAIT，H7最终未勾。保H4/H8等原在途与精确返修，不重复派。

## 12月30日13:13｜CREATIVE-SAVE-1 真实存档玩家候选独验（不勾整个H14）
[独验](https://github.com/handlast/vector-world/blob/8707746306ec5c0b3183701f96d2df2f6ba74e7e/reviewed-receipts/CREATIVE-SAVE-1-20261230-1310/INDEPENDENT.md)。Astra 6.3 High Standard 12:58–13:09实际结束682571ms，本轮仅实际文件保存/导入，不合倒角/门洞/屋顶/组合，产品main c24d267不动。原 manifest 37/37，根独立真实6362b1f→**6419907613e2f81000c983add5cc6e52c00d6728**正逆再正，重打包HTML 1701587B SHA c679ee649ed400b34468ef0f505ecc5b41c18c411510c57f202e83219128815a，与原逐字节相同；根558/558（521+37）。实际软件Chromium用鼠标移/画新增作品8件、seed23/dusk，实际下载JSON、关闭/重启回默认7件/seed11/day，打开时取消/坏构法保持B源/历史/六缓冲/画面不动，真实确认恢复8件/seed23/dusk/选中源记录/六属性与A1画布PNG完全相同。再画一笔至9、普通Ctrl+Z回8，六属性/原源与A1相同。根六状态source/6SHA/png与worker各状态逐项完全一致、下载JSON字节一致；0 GL、page、external，真实shader链接全过。另独立注入读取错误保持原源/几何引用/版本不动、旧空记录v2实际打开成功。HTML已交用户。H14手动存档子切片LIMITED_PLAYABLE_PASS：打开显式确认替换、清空旧撤销历史，后续新操作可撤销；非自动存档/线上备份，临时预览/相机不存，当前支持真实tokyo-city/同宿主格式。真实用户/原生GPU、独立全场景WASD、其他H14及整个H15仍WAIT，15核心不勾。后续玩家消费者最新**精确64199076**，不要使用旧6362或仅前置9aa8527做默认；沿[BRANCH_POLICY九步重建](BRANCH_POLICY.md)；保H10–12、H1/H3返修和H8/H13原任务。实际完成后5h45%/周91%，低于白天50%目标，本窗口不再启新高模；14:53:30真实刷新前核查保持。

## 12月30日15:18｜CREATIVE-UI-01–04 窄玩家合装，最终树真实独验
[独验及准确十步增量档案](https://github.com/handlast/vector-world/blob/130cdad7f5570e485eac10a43cf3dfc3c19977f2/reviewed-receipts/CREATIVE-UI-01-04-20261230-1514/INDEPENDENT.md)。Astra High Standard 同一个thread 6b3381d8-c294-83e9-99af-f440816470c3 turn01a2c5bd-4125-74eb-8719-5eb659f3276c实际完成996791ms，只接P0-WIRE 0001/0002并修实际鼠标按钮跳位、真实触屏精调面板兼容click。只修改app/index，未混画风、倒角、开洞、屋顶。Worker 52/52原件sha；根从64199076精确正逆再正至 **b80bae64408c29c8adb8d39c101fb9f82d9940c1**；HTML 1708509B，SHA7d005ba51432b57f8cfe00e176fb2bdf890ad38a6c7b83284e68a6a9d932aa9d，根重包字节完全相同。根旧回归558/558且0跳过，最终非中间树独立真实桌面夜景1280×800 40/40，430×900与360×740模拟触屏各32/32，合104；真实拖25°/倾20°预览不写、释放一次、34°快速抬手、无误选误删、撤销六缓冲精确，实际保存夜景与旋转，选择/精调/菜单/虚影面板可见，取消无写，控件44px实际命中与无重叠。最终WASD独立真实鼠标移动/撤销、W键连绘相机移动3.0404m，7→9件、单撤销回7六缓冲原样。0GL/page/net，实际软件WebGL2。用户已收到最新独立HTML。UI-01–04窄子切片LIMITED_PLAYABLE_PASS，不勾整个H13/H14及15核心；更高阶原UI/第一人称、真实人手与GPU未验。H7/H8三渲二未改且仍原owner返工；H1/H3/H10–12 V2真实反例保持，不重领不混合。**新增消费者精确重建唯一b80bae644；64199076明确第九步前置，已在途任务先按自己原精确树完成并报告兼容。** 不新建分支、不动产品main。 

> **15:36用户实玩否决**：当前b80bae644作为唯一精确复现树而非可发布玩家版；P0左键/镜头、UI审美、H7/H8美术返工已重开。64199076仍供对照，勿将前置替换为最新或开新分支。

## 12月30日15:48｜所有者纠偏：建造不是点击放置预制件（P0体验需求）
用户此前描述左键/镜头坏，随后明确“是我形容错了”“我想要的不是点放构建”。**不得把15:47的“刚打开HTML就坏了”定性为已确认启动回归。** 当前根软件A/B短左键选择、点击放件、空处左拖镜头均正常，但点击放件的通过不是用户要的玩法。保留实际输入稳定门禁，不把用户反馈解读为单纯鼠标绑定故障；真实故障若有另实测。主线改为通用画/拖伸建造：先选材质/用途、先确定起点，按住鼠标/触摸拖动实时生成可见真实几何虚影，拖动中形状/长宽高/厚度/旋转等可变，松手一次真正提交；取消零写，保持选中后再编辑/撤销/保存、真实破坏接口不丢。不能用固定大小现成盒子点击摆放代替玩家画形状；既有点击放置仅可保为非默认精确选项或少量确需固定的小摆件，不把点击建造准入当完成。

**细化原H9–14、UI-01–04/07、VW-181/613/633/635/636/657/671/680现有消费者任务，原owner，不增加新编号/分支：**
- P0 墙/栅栏/路径：连续拖出线段、曲线、闭环；实际材质驱动真实构件（错缝砖/独立木杆等），从首点实时重算，正确端点，快速最后点松手、移镜同时绘制；闭环不靠逐块点，路径交墙的真实门洞仍沿H10，未支持显示原因。
- P0 面与体：地板/顶板可以拖出平面面积，再用选定构件的局部拖柄改变尺寸和厚度，立柱/横梁可以以真实起点拖长/拖高至有效尺寸，拖动中真实反馈非单一尺寸示意矩形。复用真实source、bake与现有事务，不按材质硬编码特例。立柱、墙、面、屋顶等不同构件使用适合自身的生成规则，用户可随意搭配，非强制模板；非矩形/曲线高级支持如仍待注明。
- P0 输入模式：选择状态下短左键选件、拖动观察；建造工具下左键拖绘/伸展而不是立刻摆放成品，镜头操作方式明确不冲突（保WASD；单独明确镜头入口、可用的右键观察/触屏操作应实际测试），Esc/失焦等恢复正常，手柄与画布不抢输入。不要把自动测试模拟称真人体验。
- 真实验收：实际最新版b80bae644→新候选，冷启动直接选材→按住画10种不同长度/方向和闭圈、预览每帧跟随鼠标且不落件→松手只一次历史；同一起点短拖与长拖长度确实不同，不以点击固定块达标；在楼板上继续建、墙转角/门窗/屋顶依现有能力，不可用明确WAIT；取消与鼠标快放、按W移动同时拖、切换视图和尺寸、保存重开、一次撤销全笔，真实鼠标/触屏事件、真实六缓冲与软件WebGL2。保证原558回归及专门8正12反/联合6正8反。三渲二和原创简洁UI仍P0，建筑规则不限制用户自由。所有者实际反馈高于测试。当前唯一精确复现基线b80bae644不变，无新分支、不动产品main。

### 15:49 进一步确认：轨迹驱动生长动效与构件联动是核心，不只是虚影
用户：“而是tinyglade那样放下来就随着动效生成，而且会最终鼠标轨迹自动接触其余构建的形式”。将 H9/H12/H13/H14 与 UI-02/04/07/08 原任务统一验收为 **轨迹→几何→连接建议→生长动效→真实提交**。初始接触点后，鼠标沿线/弧/平面移动，真实构件随着轨迹连续伸展、逐段出现（而不是全长从天上突然出现），预览与实际结果必须同源，真实确认后继续自然短动效和材质匹配的非音乐音效。接近现有墙端/墙面/柱/楼板/屋顶，系统根据实际几何及材质提出续接、转角、T形交汇、封边、贴面、开口或覆盖等可解释形态；实时显示建议变化，迟滞防抖，允许自由忽略/取消/关闭，不强行吸附到粗网格、不悄悄永久改邻件。不同用途由共享几何、材料规则演生，不给每个样板写特例。原H10真洞、H11真实闭合墙轮廓的屋顶仍需严格前置，尚未支持的关系明确拒绝或保持独立，不用假贴图。实际3套真实鼠标轨迹：慢拖直墙接已有墙端、快速弯线接墙形成转角、接近柱/楼板后改变方向脱离；按住W移动和预览一起变；按下至松开录屏逐帧真实几何增长、帧间不跳闪；预览时真源/邻件不写，提交真实关系及变形写同一事务，撤销后原邻件/新构件六缓冲完全回退；重复轨迹不同采样密度形状一致（合理容差），取消/无合法接触无写。不得以“单个构件点放成功”冒充体验通过。以本条为最新方向，P0优先，原编号与原owner不变。

## 12月30日18:52｜CREATIVE-FPS-HANDFEEL-1-CHORDS 限定试玩交付
[根独立验收](https://github.com/handlast/vector-world/blob/70cbca7b93622cf82588e7b30bc76803bbb8ee25/reviewed-receipts/CREATIVE-FPS-HANDFEEL-1-20261230-1848/INDEPENDENT.md)：用户收到真实可玩HTML，base b80bae64408c29c8adb8d39c101fb9f82d9940c1→**27e92b3a65f5cc31b84a2fb2b2bb34dd2f8935aa**→base→candidate精确，原80/80、根Node579/579、独立浏览器76/76（桌面23、双键/安全14、锁5、两模拟触屏14+14、AB6），0GL/页面/外联。真实左拖+WASD、右键临时观察、松右再松左一次提交、先松左仍按右时立即取消零写，恢复可新画、一撤六缓冲；两视角跨编辑/撤销同一源。AB原鸟瞰/B鸟瞰/B回鸟瞰/反向A2的PNG SHA完全一致。HTML 1727788B SHA964013758123da92354f14d658bcb78722554160f207b60f02361cd7d25de847。新视角为限定试玩，眼高1.62m、水平10m平台、固定入场，建筑碰撞/可走真实坡地/角色/人手与GPU未验，R5智能拟合和艺术未合；保持真实源与目标。**FPSP-01/02/03/05/12 对应狭义软件浏览器已通过的子项，不重复实现，真机/完整控制仍WAIT**；FPSP-07/08下一步跟真实用户反馈，与B组角色/H15地形衔接。当前优先实际试玩反馈，15核心整体仍未勾，不改产品main。
新候选仅通过[归档](https://github.com/handlast/vector-world/tree/70cbca7b93622cf82588e7b30bc76803bbb8ee25/reviewed-receipts/CREATIVE-FPS-HANDFEEL-1-20261230-1848)的 `original/forward.patch`（35809B SHA6e6c8a1b4bc99b44274f368b6ada9c8b7493d46e296762a445382a3eb5671a90）添加至十步b80树；只复建目标候选，不从archive整条开发。**b80 是原Helium前置基线，已在途继续原基线并报告兼容；新建实际玩家入口验证才用27e92b3a，不是生产main。** 无新分支。


## 12月30日22:45｜CREATIVE-CONTROL-POINT-AB 有限实际试玩候选
[20文件公开授权归档与独立验收](https://github.com/handlast/vector-world/tree/7ad2d45a49b756d2f9fcb66790c9c81917137ccb/reviewed-receipts/CREATIVE-CONTROL-POINT-AB-20261230-2238)。**最新窄实验玩家树 dbf3d3521d802af47274b6c674efe3551aa4482f**，精确第11步27e92b3a65f5cc31b84a2fb2b2bb34dd2f8935aa→正→逆→再正，根重包HTML 1801747B SHA256 3c6dd4cf0653b9b29515dd1ced1b1aa21fe33622a8456a4b2d206aaad3e8a68c，根实际Node602/602、原浏览器76/76、新控制点33/33，0 GL/页面/外联错；已交用户试玩。A为原连绘，B是可切换实验：原木/陶砖直墙、单折角的实时真实虚影、同一路径疏/密同源ID与六缓冲，确认一次事务、草稿可拖端点和转角、显式拉直/取消/撤销、第一人称与鸟瞰共用账本。原始窄交叉、闭环及361°过画零写。**LIMITED_PLAYABLE_PASS 仅本子项**，真人手感、B触屏、圆弧/多折角/闭合确认、已放整组控制点持久化、墙/路/屋顶联动与完整美术仍WAIT；15核心不勾、不以测试数量代替体验。后续Helium原I01/02、FPSP06、VW613/680只做独立数据合同和消融（固定密度无关的自适应段、真实5cm/预算、稳定点/边身份、闭合意图），既有原领取按原精确前置树完成并注明兼容；共享app/gesture/stroke_input不并发改。新实际玩家入口才从第12步树复建，先用户反馈，不新增正式VW编号、不新建branch、不动产品main。

12. [CREATIVE-CONTROL-POINT-AB forward.patch](https://github.com/handlast/vector-world/blob/7ad2d45a49b756d2f9fcb66790c9c81917137ccb/reviewed-receipts/CREATIVE-CONTROL-POINT-AB-20261230-2238/forward.patch)（79479B SHA256 b6edd87cba806d11325e478ab60659a5297d3da3508b7dbfcae45f74de249ce5）从第11步27e92实际应用，→ **dbf3d3521d802af47274b6c674efe3551aa4482f**。独立正逆再正精确。已验真实桌面两视角有限试玩，A保留、B可选，禁止把归档branch整条当源码。


## 22:48｜所有者反馈分支过多造成遗忘
重新枚举实际20条，当前与17:40数量一致：main 1、archive 2、art 3、review 4、exp 3、pilot 3、codex WIP 1、main2.0 1、patches 1、test-combined 1。精确分支与main比较：仅main2.0 ahead=0 behind=140；余18均有独有提交，archive/verified-tools ahead=113，patches/revise-44-offline-rework 被开放PR #3使用。**不删除任何未合并唯一成果，不新增branch。** 日常模型只认本导航明确的main、现有archive以及任务仓main；其他历史/取证分支默认冻结，按原任务精确引用读取，不用于新的默认开发。若进一步减少可见分支，先逐一验证可恢复的原始提交/依赖和持久归档引用，再给用户具体清单审批，不盲删。用户主要监督[TODO顶部五方向](TODO.md)而非仓库分支。


## 23:27｜两批具体原件授权公开、最新第13步可重建
33份文件经所有者明确批准，现有 archive/verified-tools 前进至 a5c09de95e47f220b631fa1917e75035e4a032a2，tree c285f25437af43ab1a6cc71e8d8136eb85d1f81e；33/33文件远端逐字节核对，产品main c24d267 不变、无新branch。
- [CREATIVE-DIRECT-BUILD 20份归档](https://github.com/handlast/vector-world/tree/a5c09de95e47f220b631fa1917e75035e4a032a2/reviewed-receipts/CREATIVE-DIRECT-BUILD-20261230-2310)：第13步唯一真实玩家入口 **b80d57a7c1c5455fb2b68a9362f6bf1199918f97**，由第12步 dbf3d3521d802af47274b6c674efe3551aa4482f 应用已验[forward.patch](https://github.com/handlast/vector-world/blob/a5c09de95e47f220b631fa1917e75035e4a032a2/reviewed-receipts/CREATIVE-DIRECT-BUILD-20261230-2310/forward.patch)（41401B SHA256 afc6f93dc9b755f6e754fad883f3f0c5d066ecad085efdda53e3c263570010bd），逆回同树再正精确；根重建HTML 1817097B SHA9b55b8307de744c5eb178fe6faf05fc7518b63e93310de8dace3607dbdcf9eee，613/613 Node+157/157最终软件WebGL2，已交主人。默认墙板/地板选材即拖，实际滚轮厚度、微调端点/墙高、松手一笔、一次撤销、旧FPS双键；仍限桌面直/单折墙与轴向矩形楼板，闭环曲线、真实触屏/GPU、角色、美术与人手验收未过。15核心保持未勾。正式main不动。新玩家入口验证仅按第13步重建，所有在途原Helium前置按原领取精确基线并验证兼容，不把归档整条或R2数据树当玩家源码。
- [Helium H13-CP-R2 13份原件及独验](https://github.com/handlast/vector-world/tree/a5c09de95e47f220b631fa1917e75035e4a032a2/reviewed-receipts/helium-20261230-2300-h13-cp-r2)：LIMITED_PREP/REVISE，半圆疏密实际段数一致；真实schema、闭环身份和预算仍有反例。沿23:05原I01/I02/FPSP06继续，不盲合、不作为玩家树，不重复认领。两批公开仅本次具体33文件，后续回件按独立授权范围处理。

13. [CREATIVE-DIRECT-BUILD forward.patch](https://github.com/handlast/vector-world/blob/a5c09de95e47f220b631fa1917e75035e4a032a2/reviewed-receipts/CREATIVE-DIRECT-BUILD-20261230-2310/forward.patch) 从精确第12步 dbf3d352 实际应用 → **b80d57a7c1c5455fb2b68a9362f6bf1199918f97**。正逆再正、重打包精确；该有限试玩是当前唯一累计实际玩家测试入口，不是产品发布。


## 12月31日00:02｜两批34份公开归档，第14步唯一真实玩家试版
所有者明确批准本次Sol UI+Helium R3具体34份文件。现有archive/verified-tools 前进至 56fb990766bda6a778aeee16ea7061308ba432b6 tree1b2681daca33887b96df7988b0833abc562212c5；34/34远端逐字节一致，产品main c24d267未动，无新分支，用户原始参考截图不公开。
- [CREATIVE-LINE-UI 22份项目源码及独验](https://github.com/handlast/vector-world/tree/56fb990766bda6a778aeee16ea7061308ba432b6/reviewed-receipts/CREATIVE-LINE-UI-20261230-2350)。第14步唯一实际玩家入口 **ee9bf7321eac1730f894f1dbf511ef675c70a6ff** 从第13步 b80d57a7c1c5455fb2b68a9362f6bf1199918f97 应用[forward.patch](https://github.com/handlast/vector-world/blob/56fb990766bda6a778aeee16ea7061308ba432b6/reviewed-receipts/CREATIVE-LINE-UI-20261230-2350/forward.patch)（45576B SHA256 3000d3ae039fdffd994fcef3a745b5feee613a006afff81bd603241bb0a2db45），正逆再正精确；根独立重建HTML1831906B SHA256 ba948a6fb1269255dd92d51d88beffe5aee39803fd9ca6d722a4d27c3b397f21，613/613 Node、224/224最终软件WebGL2检查（新增67、旧157）、0GL/页面/外联。真实393×852同机位选中柜台，浮控矩形面积由24862.5降至2904 CSS px²（非像素覆盖率），底栏158→94 CSS px，44px有效触区不缩水；拖高宽厚、移动、旋转倾斜、拆除及单撤、草稿、旧直接鼠标路径实际通过。已给主人改前改后图和实际HTML，真实用户手机/审美待复验；仅有限线条控制，辅助网格邻接自动对齐、小鼠爪、材质/美术、圆弧闭环和完整玩法仍WAIT，15核心不勾。新实际玩家入口只能按实际第14步重新建。已在途Helium前置按原指定精确树、回件注明兼容；旧第13步仅对照。
- [H13-CP-R3 12份原件及真实独验](https://github.com/handlast/vector-world/tree/56fb990766bda6a778aeee16ea7061308ba432b6/reviewed-receipts/helium-20261230-2348-h13-cp-r3)。有限5材7构法枚举与闭环删除ID修正可留；真实构件直传仍0/35、origin/seed/yaw真实接口错误、明确确认凭据可重用和真实预览预算不一致。原I01/02返修保持，要求真构件/真实消费者测试，不继续用stub冒称ready；绝不把R3树当实际玩家候选。两批仅本次授权，后续新邮件及源码包单独明确授权。

14. [CREATIVE-LINE-UI forward.patch](https://github.com/handlast/vector-world/blob/56fb990766bda6a778aeee16ea7061308ba432b6/reviewed-receipts/CREATIVE-LINE-UI-20261230-2350/forward.patch) 从第13步 b80d57a7 实际应用 → **ee9bf7321eac1730f894f1dbf511ef675c70a6ff**。正逆再正和HTML字节精确，当前唯一真实玩家试版、非生产发布。
