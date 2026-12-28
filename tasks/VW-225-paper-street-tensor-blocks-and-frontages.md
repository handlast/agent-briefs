# VW-225｜论文拆解：闭环道路提取街坊地块及临街边

状态：READY（Helium；论文研究第06批）。独立基线 main `7a505ccd74d3570e982eacd9a4bc7ee198f22bf1`，不等其他回执。论文：Guoning Chen, Gregory Esch, Peter Wonka, Pascal Müller, Eugene Zhang (2008), *Interactive Procedural Street Modeling*, ACM Transactions on Graphics 27(3), Article 103, DOI [10.1145/1360612.1360702](https://doi.org/10.1145/1360612.1360702)，[作者研究页](https://www2.cs.uh.edu/~chengu/Publications/streetModeling/street_modeling.html)，[ASU研究记录](https://experts.azregents.edu/en/publications/interactive-procedural-street-modeling-2/)。借鉴用连续方向场引导道路图生成及编辑，不将程序化图当现实东京道路或实际可通行状态。合法读文，原创转述、测试与实现，不复制受保护原文、图或代码。

原创只读/离线图到平面街坊面，使用已平面化自建有效图，区分外部无限面、狭窄/自交无效面、洞/水域、断头路和地块临街边。验证面积/方向、共同边不重叠、输入边确实连接、住宅和商铺候选入口有街边可达。无合法闭环明确无地块而非虚造，桥/多层未知不做实战承诺。

交付：独立 docs/data/tools/tests 草稿、精确base/tree/SHA256、可复跑正负例及未测项，论文事实与本引擎工程推论分开。只用自制或已有授权参考数据，既有现实地图、实战碰撞、物理、眼睛与权威源只读，不改生产，不推产品、不建远端分支/PR/自行派代理。没有真实输入写WAIT_INPUT；分批4–10项一封汇总回执，各编号独立补丁和哈希，仍遵守原人工发送确认。


## 2026-12-25 独立复核退回修订（REVISE｜Helium）
- **未通过原因**：三层嵌套面将孔面积扣除两次，净面积48而非64；4e−7 m²合法小面丢失，未经平面化的交叉边未报无效。200图1123割边对照已通过，保留。
- **返工验收**：明确嵌套包含层级与奇偶/面归属，独立三层嵌套反例净面积必须64；不要按无依据阈值丢合法小面；交叉未分段时拒绝或先经准确平面化。逐环面积、孔归属、临街边与源边一一对应，复跑旧测试及上述负例。
- 继续原编号，保留原范围与旧测试，交新独立文本patch、实际SHA256/字节、精确基线/候选tree及独立反例复跑。遵守单一事实源：实际几何、材质、UV、成员及修订版本必须可追溯；禁止重签旧快照或拿自报值当独立真值。不改生产、不推送。
- [原独立复验记录与任务状态](../README.md)；最新状态以README为准。

## 2026-12-28 11:05 地形和道路新要求（原号增量）
在有真实路图后消费不规则街坊和临街边，断头路/开放路径不伪造闭合面；坡地公共高程关联不可省略，保留历史反例。 [实际取证和三源调研](../batches/research-20261228-1105-terrain-organic-street-source.md)

## 2026-12-28 11:25 根复核：REVISE
原13/13。包含非邻接重复点ring [[0,0],[4,0],[4,4],[0,4],[0,0],[1,1],[2,1]]仍ok闭合面积15.5；null下一顶点直接抛而未拒。保留普通凹面/凸面面积工具，检查重复/重叠边和实际分割后的道路图/临街边；不重造街坊验收器。 [两批原件审查](../batches/helium-terrain-r2-twelve-intake-20261228-1125.md)

## 2026-12-28 11:53 rev2 独验：PARTIAL
16/16原测；真实seed11 nw_01轮廓面积238.8814736187686、凹L面积28通过，旧重复/自触被拒；可保留有限二维轮廓检查内核。100km外方形任意边仍标frontageLen=4，未接真实路边与街坊生成，故PARTIAL，不宜再单独封装或重领；等真实图/地块消费。 [共同复核](../batches/helium-terrain-seven-rev2-independent-review-20261228-1153.md)。

## 2026-12-28 12:18 独验：PARTIAL
重复点/null拒，但不同顶点非零面积自交[[0,0],[5,4],[0,4],[2,0]]仍ok area6；此备选比11:53较完整轮廓内核退化，不替换旧PARTIAL，不重新封装。 [两批11项对照](../batches/helium-settlement-eleven-independent-review-20261228-1218.md)。
