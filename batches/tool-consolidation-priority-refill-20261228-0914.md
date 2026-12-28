# 26套工具降重与P0–P2接单队列（2026-12-28 09:14 北京）
用户要求优先恢复P0–P2任务、去重合并重复工具。真实索引652项，P0 17/P1 123/P2 291/P3 221。README状态表与分级交叉核对：P0 READY_PREP 1 (100)、REVISE 6、PARTIAL 3、PREP_REVIEWED 2、BLOCKED 4、WAIT_INPUT 1；P1 READY 1、READY_PREP 2、REVISE 17、PARTIAL 46、PREP_REVIEWED 31、WAIT_INPUT 7、BLOCKED 4、RELEASED 1、HOLD 1、历史未确认13；P2 READY 1、READY_PREP 1、REVISE 27、PARTIAL 110、PREP_REVIEWED 66、REVIEWED 30、LIVE_MAIN 3、PROTOTYPE_MAIN 8、RELEASED 20、WAIT_INPUT 6、历史未确认19。账面6可预备/领取，不代表6项均具备执行输入；50 REVISE部分已有限归档，禁止重做。夜间归档26套，实际归档 commit 152e1a320752155c4c0ef3153c649ed522a3d6a3，索引为真实取证；账面旧状态不覆盖逐项新证据。
## 目标：26归档保留，5个共用调用域（不是简单拼文件，也不删除历史）
| 域 | 归档包 | 共享的唯一责任 |
|---|---|---|
| A 来源、构件与眼睛 | EYE-SOURCE-2、GENERATOR-HEIGHT-TAGS-1、HOST-PORT-SHELL-1、PREVIEW-CONSUMER-SAVE-1、SEMANTIC-SOURCE-1 | 同一真实构件、版本、LOD、坐标和缓冲身份；配方读写独立边界 |
| B 自由建造与命令 | WALL-OPENING-1、MANUAL-PART-1、EDIT-INPUT-1、FREE-BUILD-CLOSURE-1、MANUAL-MATERIAL-1、EDITOR-GESTURE-1、LOCAL-EDIT-COMMAND-1、EDITABILITY-ABA-1、APPEARANCE-HISTORY-1 | 同一命令、事务和撤销；材质与厚度独立，真实洞口不填满；A/B/A作为独立测试而不是运行时重复工具 |
| C 种子与视觉 | FACADE-TRIM-JOINT-1、STYLE-SOURCE-1、DISTRICT-DATUM-1、STREET-FOCUS-1、VARIANT-ROLE-1、INSTANCE-APPEARANCE-1 | 生成审美默认、独立样式键、真实角色、单次材质消费；玩家自由建造不强制美术规则 |
| D 参数与规划 | LAYOUT-EDIT-1、ORNAMENT-PLAN-1、SEAM-PLAN-1 | 共用局部坐标、锁、残差、可释放导引；仅PLAN_ONLY，未经证据不写回拓扑 |
| E 显示资源 | DISPLAY-RESOURCE-1、ENGINE-CONTRACT-1、RESOURCE-CLOSE-1 | 同一拥有者、生命周期和活动范围；释放后拒绝旧版本、真实上下文隔离 |
一个统一独立验收入口（既有425/586/587）贯穿五域，不再新增同义验收器。先依赖图/公共接口，再精确累计独立树或非重叠增量；同一前置不能重复应用。不同基线、工艺角色和状态边界不能仅为降工具数强融。没有跨域真实消费者证据不宣布合并完成。
## 本轮可领取前置，沿既有VW编号（Helium）
1. P0 586/587/425：以26套索引、实际可获取候选及旧十一套记录，列出重复文件/接口/基线、重叠累计包、实际引用和5域依赖闭包；生成可重放联合方案而非新验证器。原586/587有限归档勿重做，仅增量接入差异。报告可独立完成；原包缺失明确WAIT。Astra只在复验真实联合候选/明确冲突后处理代码。
2. P0 424/464/472/488/504/512：共同验收矩阵、一次A/B/A真实源和派生输出，六原号只补剩余缺口，统一独立判据；不得并发各造验收器。缺入口保留WAIT/REVISE（其中464已有有限静态成果）。不自动改等级或宣称生产。
3. P0 100（READY_PREP）、P1 101/103（READY_PREP）、P2 102（手动）：现有眼睛/编译器/合法静态房屋真实入口的能力和缺口，来源、可见真值、可复跑的接口证据。实战入口若缺输入标WAIT；不以显示代理证明通行。
4. P1 637/638/656（依赖尚WAIT）：以真实 EDITOR-GESTURE、FREE-BUILD-CLOSURE、HOST-PORT-SHELL 和当前D域明确共享命令/局部坐标与导引前置，查到实际可合法消费后才实施；先提出重复API合并方案。保留独立材质、厚度及玩家意愿。
5. P1 625/628（WAIT）、624/626/627现有有限成果：以真实art与seed消费者查单楼重生成是否扰邻、配色角色与格网/非格网参数接口重叠，准备种子+风格总接口。缺实际候选则仅报告差异，不生成新的建筑样板。
6. P2 614（READY，仅所有者指派）及585（REVISE）：真实显示资源上下文、发布与关闭共同消费，优先补E域未测的实际WebGL观测。软件WebGL与原生GPU区分，缺实际设备WAIT。P1 59 READY但必须先有真实可视入口，禁止靠更改材质视觉来掩盖源几何问题。
## 验收与领取规则
本轮按用户授权的已有P0/P1执行端准备上述前置；P2人工领取。已领取/已归档限定范围跳过，不重复领取或重新编号。每个真正代码增量在实际精确基线：正常5正8反，高风险8正12反，联合6正8反，至少三真实种子/两栋楼/支持LOD；历史反例、原始七缓冲、真实依赖、正反精确树及完整真实变更/恢复。缺真实输入，报告WAIT，不能制造空测试。共同工具目标是五个稳定调用域和统一文档/API，不要求文件数量降至5；只有减少实际重复逻辑/独立入口且跨域实际调用成功才归并。所有权、角色、拓扑、GPU、实战边界不抹平；不改生产main。先Helium备料，再按额度/真实门槛启单一Astra High Standard，无Fast/Ultra，白天保留30%。
