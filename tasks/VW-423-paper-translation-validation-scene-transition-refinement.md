# VW-423｜向量编译器与眼睛的有限转换校验：前端场景JSON与VEC1提交状态机有界验证

状态：READY（所有者指派后领取）
产品固定基线：`10a9fb36c11c9680e0d15a9a3065eeae7227d437`（handlast/vector-world）。

## 来源与范围
Nuno P. Lopes, Juneyoung Lee, Chung-Kil Hur, Zhengyang Liu, John Regehr (2021), *Alive2: Bounded Translation Validation for LLVM*, PLDI 2021, DOI [10.1145/3453483.3454030](https://doi.org/10.1145/3453483.3454030)，[作者论文页](https://web.tecnico.ulisboa.pt/nuno.lopes/pubs.php?id=alive2-pldi21)。借鉴在有限资源内独立验证具体转换是否保持原语义、输出可复跑反例的思想，不引入LLVM/Alive2框架、不复制论文代码或图。有限覆盖不是全域证明。 先读[研发工具索引](https://github.com/handlast/vector-world/blob/10a9fb36c11c9680e0d15a9a3065eeae7227d437/docs/RESEARCH_TOOL_INDEX.md)。396–411工具串联验收反复暴露伪来源/假通过，本批聚焦现有运行函数的输入→输出独立语义对照及有限可证范围，而不是再造工具注册表、缓存或简单自比hash。严格单一事实源：同一真实成员、版本、几何、属性；渲染与眼睛衍生记录不得篡改权威状态。禁止默认盒、假来源、固定hash自验；无接口或真实证据标WAIT_INPUT。不改生产或权威/碰撞/破坏/技能。各任务独立于未回候选。

## 独立工作
复用现有web/arena/vec1_scene_snapshot_gate.js ArenaSceneFrames及真实vectorFrameHeader/isCompleteVectorSnapshot，在不启动正式游戏的隔离入口，独立描述新场景/重连/重开/旧帧/残缺帧的语义约束，构造有限事件序列长度1–5。验证提交必须是同一场景修订的配对，不让旧身份覆盖当前状态。区别292–298压缩，仅验证已有提交语义。

## 验收与反例
实际函数独立事件序列与小型参考状态机对照，覆盖乱序/重复JSON、多full/sparse、截断、tick回退、同ID重启、旧generation、取消重连、非法长度；旧合格路径必须保持，不能将所有输入拒绝假通过。真实WS/浏览器未跑则WAIT_INPUT。

## 交付
- 只新增 `tools/vw_translation_validation_423/`、`tests/test_vw_translation_validation_423.*`、`docs/research/VW-423-TRANSLATION-VALIDATION.md` 中必要文件，实际原始入口只读，不推送、不自行派代理。
- 精确基线/候选tree，真实源码、输入输出SHA/字节、定义枚举域/边界/超时/状态、独立oracle及可复跑正负例、实际CPU成本。真实GPU/像素/实战未验标WAIT_INPUT；不把有界核验当形式化全域证明。
- 独立纯文本 `VW-423.patch` 附SHA256/字节及报告，4–10项一次人工确认回执，不打ZIP/合并patch，不含私人日志配置。


## 2026-12-25 17:05 独立复验：REVISE
固定10a9fb36的补丁SHA/bytes/tree匹配。原1/1；实际基线两VEC1 360/471 cells，6504/8502B。截1B/改魔数/多1B原权威gate3/3拒，候选仅SHA长度3/3 VERIFIED，非hex/bool rev/异scene重复payload仍过，list hash抛；真实FSM支持变scene tick20→1、同tick重启、JSON-only，候选错拒。需实际snapshot gate和scene/frame pairing/reconnect/schema输入，明确阶段与重启反例。 未接生产、GPU与实战WAIT_INPUT。只按该编号返工；不得把合成测试替代真实入口验证。交完整独立文本patch及复验报告。
