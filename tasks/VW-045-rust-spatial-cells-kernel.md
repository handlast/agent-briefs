# VW-045｜Rust 批量空间索引内核（不改默认开关）

基线：handlast/vector-world main `05d6e476af6cffaa2a3fefb25b75d87b5378f8ca`。执行者只做本独立工作单元，不再分派 agent，不 push，不建远端分支。交付精确基线、累计 patch、SHA256、候选树、复跑命令、原始耗时与 PASS/FAIL/UNTESTED。无需旧私有候选。

用户要求走向向量布局+Rust+局部更新。现有 Rust 物理 crate/bridge 已存在；默认涩谷切区 `web_bridge._apply_ward_arrays` 会对 `arrs["pos"][:used]` 做 floor/转换，再 `PackedSpatialCells.build_from_xyz` 构建索引，关联移动、瞄准、屋顶、攻击与场景破坏。不要另造一套索引，也不要整引擎重写。

1. 核对 `engine/spatial_cells.py`、实际生产输入/查询调用链，取默认涩谷真实换区至少五站的 xyz、used、稳定 owner 与查询轨迹；冷、热、损伤、空列、负坐标、边界与卸载回访。独立从同一 ndarray 输入比对所有 bucket/索引与查询 ID 顺序和集合，不能只比数量。
2. 仅实现现有 Rust crate 或独立候选中的一个批量索引构建/查询内核，接口兼容且返回显式状态，支持合法范围和空批次，越界/失败无部分结果；旧 Python/NumPy 默认保留。尽可能连续缓冲区、单次跨语言交接，不在循环中逐槽 Python list。现有接口不能安全表达时先交契约。
3. A/B/A/B 对照实际空间索引及查询，计入 Python→Rust 打包、复制/解包、构建、查询、写回与内存。冷热分开，峰值/均值/p95/p99/max，真实输入样本足够；只赢核内却输端到端则 FAIL。可提供将内核接入真实路线的可选实验入口而不打开默认。不能拿合成随机表的倍率代替实际游戏证据。
4. 只改 Rust 空间索引候选模块、bridge 的独立候选接口、独立测试工具，不改 web_bridge 默认行为、碎块交接、支撑算法、技能、材质或装配。跨区真实回归未覆盖不可发布。
