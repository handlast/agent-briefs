# 09:16 26归档真实补丁路径核对
直接读取 archive/verified-tools commit 152e1a320752155c4c0ef3153c649ed522a3d6a3 的26份 GUIDE、SHA256SUMS 与正向patch；有增量时选择增量，否则累计正向。这是文件路径/文本diff的核对，**不是运行时共同测试，也不代表189个相互独立模块**。
- 279次路径出现、189唯一文件路径、55条路径由多包涉及（包含docs与测试）。18包改同一 docs/RESEARCH_TOOL_INDEX.md；5包改同一真实 member_bridge.mjs，须按前置顺序合并而非并列复制。
- EDITOR-GESTURE-1 累计62路径，已包含 WALL-OPENING-1全部8、MANUAL-PART-1全部10、EDIT-INPUT-1全部23、FREE-BUILD-CLOSURE-1全部24、MANUAL-MATERIAL-1全部2路径。按现有GUIDE累计安装只能选EDITOR，不能再叠加这些旧包；保留回退和细粒度独立测试。路径覆盖不是接口行为等价。
- 同基线文本diff比较：WALL 7/8完全相同（索引不同）、MANUAL 9/10（索引不同）、EDIT-INPUT 21/23（索引与tools/edit_input/index.mjs有变化）、CLOSURE 23/24（索引不同）；MATERIAL为相对增量而EDITOR为累计，2/2文本不同，不由文本证明语义不同。下一步实际检测两处非索引差异的API及回归，不能把“不同”称为bug或复制。
- 另一个已知链从605→HOST→PREVIEW→DISPLAY→ENGINE→RESOURCE-CLOSE→SEMANTIC→LOCAL-EDIT→ABA→HISTORY→VARIANT→INSTANCE→LAYOUT→ORNAMENT→SEAM；LOCAL-EDIT累计已含前8步，因此仅1累计＋6后续增量即可恢复末候选，不能逐包再套累计文件。实际仍需跨自由建造、眼睛、艺术线的调用合并，不把树共存当联合可用。
- 四个单独ART基线包 FACADE/STYLE/DATUM/STREET 与主线候选分开。EYE-SOURCE固定源与当前编辑候选不能私自重签。
## 原号行动
优先586/587/425降重/实际共同消费者：Helium前置先用真差异（EDITOR的tools/edit_input/index.mjs，659相对增量2文件，跨两条累计链真实成员和资源入口，固定源眼睛与当前源的明确身份合同）；缺实际环境标WAIT。Astra只在实际回件确认共同调用和可逆目标后做代码，不为了减少路径盲调。五域是调用分工而非删除历史。实际5h60%/周94%，用户白天保留30%，当前未启高阶模型等待真实备料，产品main c24d267不动。
## 路径明细
- WALL-OPENING-1: 8路径，WALL-OPENING-1.patch，Git blob 3c1ce835cbcb24903421248818741f0e0cad2eb9
- EYE-SOURCE-2: 14路径，EYE-SOURCE-2.patch，Git blob 4fadec73a794cc80e0c5674986560ed62e033f53
- MANUAL-PART-1: 10路径，forward.patch，Git blob 640ceb22e898168c6236739a4d7860d6e55c6618
- EDIT-INPUT-1: 23路径，EDIT-INPUT-1.patch，Git blob 7ba0c23ebcfeb2f7fb7743add9b6c9b2fbc22fb3
- FREE-BUILD-CLOSURE-1: 24路径，forward.patch，Git blob 25f3cd7536e30fef0c017b950d921cfde465965a
- FACADE-TRIM-JOINT-1: 10路径，forward.patch，Git blob 2bf7c2756978513d21f13ee568d9905dbef3e5c6
- MANUAL-MATERIAL-1: 2路径，forward.patch，Git blob f12665c211f9a0592d7cfe67f5aa769dd5e643e6
- EDITOR-GESTURE-1: 62路径，forward.patch，Git blob 8d53ff8da1762c77c43277f338915bff7e6824ec
- STYLE-SOURCE-1: 7路径，forward.patch，Git blob 1e41437c3807d411df719788be855b33d6fc4b7a
- DISTRICT-DATUM-1: 2路径，forward.patch，Git blob d25e4653cee6ae1bf01599c4e082209f283afde5
- STREET-FOCUS-1: 2路径，forward.patch，Git blob cf72003bc65aa4244e239cc3326b76512da05050
- GENERATOR-HEIGHT-TAGS-1: 7路径，forward.patch，Git blob bc0c100ed2044e256e3e9ffcf1d58149cf7859e9
- HOST-PORT-SHELL-1: 11路径，forward.incremental.patch，Git blob 615a289474eb9966b45f66784cc283f45959024f
- PREVIEW-CONSUMER-SAVE-1: 13路径，forward.incremental.patch，Git blob cf030e9e1d501509d64b5f4d483adba5257ea499
- DISPLAY-RESOURCE-1: 12路径，forward.incremental.patch，Git blob dc1cfe7ab4c2f0f63d48f5e8897f2543c0353492
- ENGINE-CONTRACT-1: 12路径，forward.incremental.patch，Git blob edc1b5308b041b84a1ae2d109cf28d11ab2d0f34
- RESOURCE-CLOSE-1: 2路径，forward.incremental.patch，Git blob f220f0bb26f4180a2a6102d7994ac1562fa57f2a
- SEMANTIC-SOURCE-1: 8路径，forward.incremental.patch，Git blob 9780cee4d5e452a0e73e8786fe713f76717cbac4
- LOCAL-EDIT-COMMAND-1: 7路径，forward.incremental.patch，Git blob 038bbcd6eef33b1378d714189507fc0b3c9c6437
- EDITABILITY-ABA-1: 6路径，forward.incremental.patch，Git blob 0d3326f0ac2d22fa4d47ef6615b6a990e8bcbdeb
- APPEARANCE-HISTORY-1: 8路径，forward.incremental.patch，Git blob 4ea1212abd3d28f12660c57a0d5fc50cbc49dcfa
- VARIANT-ROLE-1: 3路径，forward.incremental.patch，Git blob eccdfdd9a98556992c67c8dfadf05d64a1c1c181
- INSTANCE-APPEARANCE-1: 4路径，forward.incremental.patch，Git blob 8931645860cb8a5086ada9147632aa02500d3943
- LAYOUT-EDIT-1: 5路径，forward.incremental.patch，Git blob 710e0ac290a49e268bfdeebc38b256a3d096e203
- ORNAMENT-PLAN-1: 9路径，forward.incremental.patch，Git blob 9bf020fbfd29a7b419c9bff571b9093ea3e38cf4
- SEAM-PLAN-1: 8路径，forward.incremental.patch，Git blob 30b3e5cf81e37fd934537f01d1cd4bbf02817566
