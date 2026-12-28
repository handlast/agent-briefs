# VW-660 世界长种子/文字种子的规范输入与兼容版本

状态：REVISE；优先级：P1。当前双Demo优先，不阻塞；未满足条件不得认领代码。

## 实际任务
当前安全整数可到9007199254740991，超过回落11；64位边界及文字实际回落11。设计并实现版本化 seedV2：规范十进制有符号64位文本/BigInt（明确溢出拒绝、前导符号规则），有意选用文字种子时无歧义UTF8入域，输出规范字符串与算法版本，绝不通过Number或>>>0，不和旧数字种子静默混用。先定义最小接口，v1原样保留。验收边界-9223372036854775808/+9223372036854775807，9007199254740992/3、123456789012345、城中村与空/非法种子，保存再读精确、v1同seed结果保持；不声称全部随机流已升级。

## 依赖与复用
624/589旧种子域和兼容；新需求不等重复旧接口。

## 研究和约束
[三份新资料及真实长seed取证](../batches/research-20261228-1020-wide-seed-village-and-complete-shops.md)。仅虚构游戏普通建筑静态/建造显示，复用真实现有向量构件、材料、稳定源身份和命令；用户自由建造不强制审美/用途。精确 c24d267 或明确公开艺术基线，不混树。正向/逆向精确tree及SHA，真实正反至少5正8反、高风险8正12反（联合6正8反），历史反例真实复跑；缺实际前置/浏览器/原生GPU或实战一律WAIT。禁止新建同义工具、修改生产main、远端推送、擅自实施真实工程或物理功能、外联。由已获授权者无重复认领P1，P2人工；所有者确认回执。

## 种子与类型独立（所有者明确要求）
**10:24 用户明确的强制合同：种子和类型是独立输入。** 生成配方至少含 `seedVersion/seed`、`scope`（单栋/街区）、`styleId/styleVersion`、`buildingType`（适用时）及显式选项；先由玩家选择类型/风格，再以任意合法 seed 在该类型内确定性生成。禁止按数字范围、阈值、取模或 seed 哈希自动分类，禁止切换类型时改写 seed。类型未知明确报错或标 WAIT，不偷偷回落都市；旧版链接的既有默认都市兼容须显式版本区分。类型内部的随机变体可以按 seed 选择。单栋与街区共享真实生成器/构件源，不另造工具。
规范种子解析与类型解析独立，数值合法性不得因风格不同而改变；保存完整字段，禁止把类型编码成数值前缀。

## 2026-12-28 11:03 独立复核：REVISE
Node24原24/24，64位十进制字符串和显式文字解析内核可保；`deserializeRecipe('null')`抛TypeError，styleId='constructor'抛TypeError，options:{n:NaN,f:函数}接受但JSON回读丢失/改值；导出SUPPORTED_STYLES.urban可push任意版本再通过。应复用626真实风格注册表，输入/配方校验严谨且可序列化、版本深不可变、未知拒绝；历史合法v1及新长seed A/B/A保持。不要声称实际PRNG/UI已贯通，不新造并列生成器。 [核查报告](../batches/helium-vernacular-seed-intake-20261228-1103.md)

## 2026-12-28 11:25 根复核：REVISE
R2原20/20；旧null/constructor/options NaN/冻结问题确修；但0011自动变文本，未明确文本模式；篡改seed.mode/version/hash被重新规范化不报，imaginary单栋建筑类型可接受，城中村实际styleId urban_village_pingshan却在种子注册表不被支持，额外数组属性静默丢弃。保留int64规范化核心；解析方式、配方字段/校验、共享唯一风格与类型注册表，再真实消费；不重启另一套解析器。 [两批原件审查](../batches/helium-terrain-r2-twelve-intake-20261228-1125.md)

## 2026-12-28 12:18 独验：REVISE
leading-zero、多种错 seed 元数据与未知类型修；真实mansion楼型被拒，未知styleVersion v999被接纳；options.a=[NaN,undefined]静默存成[null,null]，嵌套对象可修改冻结后配方，用户文字seed交673直接报错。仅保有用64位配方内核，实际生成器与六风格注册待统一。 [两批11项对照](../batches/helium-settlement-eleven-independent-review-20261228-1218.md)。

## 12:20 所有者明确继续派发（原号接入前置）
与673共用原配方，不另造独立注册表；文本模式、版本、完整参数身份及嵌套配方。 [本批六包](../batches/helium-real-settlement-consumer-prep-20261228-1220.md)；[三源研究](../batches/research-20261228-1220-semantic-ground-geometry-consumption.md)。状态保持，不重复领在途任务。

## 13:20–26 三封回执根独验
两新候选：A伪seed64保持原hash导致同sourceId不同高程；B自报recipe改baseY0→5仍同sourceId。保持REVISE，由正在运行的Astra单包择优修真实消费者。 [18份独立复验](../batches/helium-terrain-twin-and-visual-eighteen-review-20261228-1320.md)，原编号/旧有效结果/优先级保留。新候选未通过的不可视为已封装；无真实浏览器/GPU/生产证据保持WAIT，不重复首版。

## 13:30 GROUND-STREET-1 有限PARTIAL（已入仓）
原真实直段接入共享地表并通过13测试、独立文字seed17点/484三角；[根验收](../batches/ground-street-1-packaging-20261228-1330.md)。不重复领取已验切片；完整世界风格/街区路网/路边地块和UI、GPU待验，原优先级不变。
