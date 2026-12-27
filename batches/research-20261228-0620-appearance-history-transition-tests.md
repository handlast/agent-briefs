# 2026-12-28 06:20 北京｜实际外观历史的状态序列，以及有界命令账本

当前产品main c24d267，19套归档3ce2be67226bd150b8590c50514ac59b7249ebb2，A3 464实际运行中，不重复派。三份新资料已读相关原文、核对去重；以下为已有任务准备，不是新实测。

## #303–305
- #303 Atif M. Memon (2007), *An event-flow model of GUI-based applications for testing*, Software Testing, Verification and Reliability 17:137–157, DOI 10.1002/stvr.364，[作者原文](https://www.cs.umd.edu/~atif/pubs/MemonSTVR2007.pdf#page=1)，§1、3、5。将可执行事件及前置、效果组成可测试序列；覆盖单个动作并不保证组合事件。借鉴真实编辑动作顺序与独立预期，不移植GUI抓取模型或宣称已测真人UI。
- #304 fast-check 官方 [Model based testing](https://fast-check.dev/docs/guides/model-based-testing/)（页面2026-12-14更新），命令前置、真实系统与简化模型比较、失败路径复跑。本项目避免模型直接复制实际实现；使用已有Node测试处理有限序列即可，不新增依赖与重复测试平台。
- #305 Leslie Lamport，[A High-Level View of TLA+](https://lamport.azurewebsites.net/tla/high-level-view.html)，State Machines、Checking Properties。初始状态/下一步关系和不变量分开；抽象模型不证明真实实现。只借鉴明确边界和可观察状态，不引入TLC，不声称形式化证明、多线程或网络一致性。

## 具体新接口限制（来自第19套已实际验收）
[LOCAL-EDIT-COMMAND-1](https://github.com/handlast/vector-world/tree/archive/verified-tools/archives/verified-tools/LOCAL-EDIT-COMMAND-1) 已限定真实单件、每楼每视图256成功ID，含UNCHANGED，旧成功同ID可重试，但显式恢复需新ID；唯一PREVIEW线性RGB写会话开启后裸setMemberColor/restoreBuildingColors拒绝。根真实seed31 已验A→B后迟到A重放不覆盖B、旧rev恢复拒、合法新ID恢复七数组。这不是561多件事务、562历史或566批量角色目录。
原B旧A.undo覆盖B为真实反例，详[03:20](research-20261228-0320-appearance-history-reversible-state.md)、[05:20](research-20261228-0520-commit-boundary-and-stale-command.md)。必须在同一实际现成写口的真实状态基础上处理，不用ENGINE hex另写A2相同存储，不把依次提交N条单件命令称为原子组。

## 下一小切片候选 B-HISTORY 561/562
1. 先核真实支持域，决定是否可在已有A2同一会话内加一个最小组合入口；原票的实际有效部分可保留，不开第二颜色写者或再次生成楼来伪装状态。若现成写口不能给联合原子提交，报告缺口并缩域。不能依赖事后钻过单件限额的“补偿命令”来声称所有失败可恢复。
2. 必须保留实际账本的容量限制并解释组大小与撤销、重做消费预算。测试剩余容量0、1、恰好能提交但没有充分恢复能力、合法宽裕四域；合法组/撤销若不能保证完整则预先拒绝、当前颜色/历史不变。不强行预言新的容量公式，须按实际实现（组统一记一次或每子命令独立）审计。禁止静默淘汰已成功ID、回滚游标却遗留已写的色或耗尽恢复ID后假称可撤销。
3. 待跑有限状态序列（模型保持简单：当前代、两个真实成员颜色、未选成员校验、历史条目及游标、账本版本、容量/写者）：
   - 组A同时两件，组B重叠一件。旧A直接撤拒，按序撤B再撤A真实颜色复原。单件与多件操作不互相穿插越权；同ID同内容重试无额外改变。
   - A→B→C→undo→undo→redo→D，截断C对应redo尾；旧ID不恢复分支；无变化或非法动作不移游标。重生成恢复同一内容仍旧键失效，当前明确重选。
   - 第二件非法/隐藏LOD/过期、故障在第一项之后第二项之前；读取实际全七缓冲与历史，看见的只能是完整A或完整B，若失效明确失败状态。第二楼的真实数组及源记录逐步保留。模型为待执行预期，不使用实现自己的结果当真值，保留失败动作及执行顺序以便复跑。
4. 566稍后按角色实际适用性及合法调色目录作为统一提交的消费端，不把角色色直接反写权威源。A2仅单件RGB/均匀色可用，合法角色方案展开若不具组原子能力则只读预览或WAIT。返回palette/spec/instances应是独立普通数据快照，不重新定义活构件身份。

三个既有编号补证（561/562/566），原状态/优先级不变，不新建工具或任务号。652任务、305来源；A3当前唯一高级任务运行，19套归档不动，5h启动前69%/周39%，21页收件无新增。
