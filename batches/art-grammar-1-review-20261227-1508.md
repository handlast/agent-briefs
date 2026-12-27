# ART-GRAMMAR-1 可复用站前街美术规则｜15:08 独立验收与后续

产品 main 仍 `c24d267347167d932f0bc8b84139ff7ddfd53852` / tree `031f1e56c44b5c59385326641c1f3e8a7841e388`。Astra High 标准速度候选 tree `9c7ac29492ce8518ccd5242b0c2521561c07c578`；9 个路径，累计补丁 42471 B SHA256 `4b502aecd3b30e678040c54cba66c1440d4a1b71e61780ab4a5d0e3a2f8d5912`，反向补丁 42516 B SHA256 `d72433ca361da6a684b53a2c0194ac7bc97c4de4a3b6a0a0c802c6e45f48fa82`。原件和真实截图已经私有交付所有者，不在公开任务仓另放。新调用 `createCity({seed,count,art:'terrace',on:parseOff(''),presetKey:'day'})`，默认 stock 保持；真实 `planDistrict → generateBuilding → bakeSector`。非生产接入、非视觉全部验收。

## 真结果
- 独立当前干净基线 git apply / --index 正向 tree 精确一致，17/17 城市 Node24 + Three r180 测试独立通过（约 73s），反向精确复原原 tree，工作区干净。未另运行真实浏览器。
- 五份交付 bytes/SHA256 均精确/视图压缩包内 11 张原始 PNG SHA256 均独立匹配。报告为 Chromium WebGL2 SwiftShader 软件渲染；根实际看过同机位四组昼夜、街角与鸟瞰 A/B 图，街角大广告去除后确有较强的实体横檐与退台，暗底夜景的立面层次更清楚，鸟瞰仍显方块、城市边缘明显。A1/A2 原始 PNG SHA256 相同；但不证明硬件 GPU 或实战。
- 提交方实采 stock→terrace 三种 30 栋 seed 11/17/23：构件 12641→10288、13311→10960、12798→10651；sign 75→15、78→16、81→16；三角 151692→123444、159732→131508、153576→127804。住宅低点 3/3/2 栋。
- 根额外在 seed 0/1/2/7/11/17/23/47/99/100/-1 的实际 30 栋共 330 栋生成完成。同种子 count10→30 共享的 10 栋完整生成数据全部字节等同；但 11/11 种子均有一棵街树位置随 count 改变。原因是 `crossTreeX` 查询当前 `district.lots`（活动子集），并不使用完整计划。不是全街景固定，也不是随机道路。后续如果 count 是显示/加载范围，必须选择完整计划并保持同种子共用场景位置；如果故意编辑街道/增建，则可显式变更，而不能默默把两类操作混用。
- 实际 [Opus V2 原文](https://github.com/handlast/vector-world/blob/581bc731fc44c5f12827a35c4e26e2b4163894c0/docs/vw_art_grammar_v2.md) commit `581bc731fc44c5f12827a35c4e26e2b4163894c0`、blob `87ec118058978a81d3b4c4381da29e7e0139d7bf` 已获取全文；影格 V2 仍 DRAFT。候选采纳了整开间、成组亮窗和低层住宅等部分方向，不声称采用全部规则。美术稿 0.4m 是生产可用模数建议/边界，不推广为整个向量系统限制；实心内核无法证明真实可进入，禁止虚构。

## 下一步（给 Helium，需所有者交付实际候选补丁并认领）
- VW-641：复用上次脚本与本实际候选，集成纯显示旧材质方案必须有独立 A/B/A，避免把色斑与几何效果混淆。优先先比新站前街自身，核查 Opus V2 不可越界条件，真正材质区域像素（无法真实分区则 WAIT），不重写测试平台。
- VW-642：按实际候选补齐种子覆盖、不同楼型的近远视觉层次。不把研究数字硬当美术阈值；真实百货首层、楼体冠部、立面重复等；标注 V2 已实现/未实现/不适用，给 Astra 一份最有价值的 3–5 条下一阶段改进。不要另造样板或替 Opus做审美。
- VW-643：精准修正上述 count10→30 树位漂移，保证同 seed 完整计划/活动区切片语义一致；检查树池/树干/树冠同一锚点，重复 ID、非法地块和遮挡异常明确拒绝；沿用真实 11 种子正反和独立 A/B/A。不能变更真实道路/物理。街段调性、基准线与高低节奏分别给可表达方案（已有工具优先），不自报运行成功。
- 当前候选只属 DISPLAY_ONLY / 有限离线通过。权威几何真实碰撞、进入、原生 GPU 与生产全部 WAIT_INPUT；不推 main。高模后续先让 Helium 做实际前置。无需再开 Opus 做工程。

## 16:05 公开候选交接

## 2026-12-27 16:05 所有者批准独立候选分支，输入已解锁
真实 [ART-GRAMMAR-1 公开独立候选](https://github.com/handlast/vector-world/tree/review/art-grammar-1)，commit `60b086bf24ee2de539083231789032951184d3bb`，tree `9c7ac29492ce8518ccd5242b0c2521561c07c578`，九路径已逐一回读，main 仍 c24d267。执行者可 `git fetch origin review/art-grammar-1` 后 `git worktree add --detach ../vw-art-review 60b086bf24ee2de539083231789032951184d3bb` 验 `git write-tree`；不必手动等待原件。仍只在独立工作区、不能推 main/远端分支，不假证实际GPU或实战。详[分支交接](../batches/art-grammar-1-public-handoff-20261227-1605.md)。
