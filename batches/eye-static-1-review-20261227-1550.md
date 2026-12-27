# 北京15:50 EYE-STATIC-1 可用离线静态观察及三源研究

产品 main c24d267347167d932f0bc8b84139ff7ddfd53852 / tree031f1e56c44b5c59385326641c1f3e8a7841e388。Astra High 标准速候选 tree2fb4d8353cecd0b0e3779dde66b7b807a389fba0；真实原 349/357 两件保留，中间tree447bc4129684c748e45d1f46360b23420c431e3b。10路径的累计 patch 46225 B SHA2560e6adf4136d0914b7b64788b9e05d2f291dea43a14fb7838db864eb61a3e19ab，回滚46261 B SHA2564b478e194e9179c9e8362664f85db7c6ddbe5e215514c59c26e5ea576bd2094c。四份原件已私有交付所有者，不另公开原件。

## 实测独验（只读真实静态建筑）
- 根四份逐字节SHA一致，干净基线正向tree精确、独立Python3.12测试5+4+1=10/10，联合VW-425实际新采集，回滚tree精确、工作区干净。
- `tools.eye_static.capture(out_dir,lot)` 直接用可信静态采集入口，选 `nw_01` 或 `ne_01`，查实际三角序号，返回构件ID/role/LOD/顶点世界坐标/首点法线与局部变换；不是屏幕可见性。提交者验证 nw；根额外**实际 ne_01 独立 A/B/A** 通过：

| 地块 | A1: seed11 | B: seed17 | A2: seed11 | A1/A2 标签字节 |
|---|---|---|---|---:|
| nw_01 | 387构件 /4644三角 | 578 /6936 | 387 /4644 | 18576 |
| ne_01 | 1081 /12972 | 923 /11076 | 1081 /12972 | 51888 |

ne_01 A1/A2 packedSHA a6f022ccb05852ea65332c3a3ecb1929aff6e49f2e5567b19193ff9a928f0048；B为2590db5bb89a1f684cec2168d02d96e65cb1434c62d55a031c2fcf657010034c。两栋 A1 共有17616三角/1468 owner，标签合计70464B（仅紧凑标签，不含全部几何和CPU对象）。

## 三条新一手来源 #219–221：身份和属性域
- #219 Mario Botsch, Stephan Steinberg, Stephan Bischoff, Leif Kobbelt (2002), OpenMesh – a generic and efficient polygon mesh data structure, OpenSG Symposium. [作者机构](https://vci.rwth-aachen.de/publication/03130/)、[全文](https://cg.cs.tu-dortmund.de/publications/2002-openmesh.pdf#page=1)。网格拓扑将点、边、面作为不同实体，支持相应元素的附加数据。本文不要求导入 OpenMesh 或替换向量块，仅借鉴类型明确的面级属性和索引关系。
- #220 OpenUSD UsdGeomPrimvar [官方 API](https://openusd.org/release/api/class_usd_geom_primvar.html#details)，插值域分别有 constant、uniform（mesh每面）、vertex 与 faceVarying（面角，允许材质UV/法线不连续）。索引能表达面角属性的边界而不是单纯压缩。不能把离散构件ID或语义做插值，不能假定每个顶点只能有同一面法线。
- #221 VTK 9.6.0 [官方 XML File Formats](https://docs.vtk.org/en/v9.6.0/vtk_file_formats/vtkxml_file_format.html)，几何 Piece 按点和单元分别附 PointData、CellData，数据位置归属必须与本 piece 对齐；并行片段可只描述类型/数组形状，不意味着实际数据已读取。借鉴明确区分数据域、版本和资源分片，不改文件格式或增加第三方依赖。

## 实际额外证据和精准后续
根另从独立新采集中的原position/normal/index/triangle_member缓冲逐三角计算三角三个法线是否相等、法线与有向几何叉积方向。nw_01/ne_01各A1/B/A2共53244三角，三角内法线不同的数量0、退化0、反向0，最大夹角0°（本次计算浮点精度）。所以当前平面建筑首点法线这一派生在所测范围成立，**新曲面/自由构件的面角法线不能直接套用**。这是静态切片而非全部向量系统，后续保留实际三个角的法线与平整面法线、需要插值时独立验证；切勿把 ID 插值或用首点属性替代全三角。

两栋真实 A1 首三角 owner_index=0、ordinal=0，两者紧凑32位 word 都是1；地块与构件实际不同（nw_01/core/main 与 ne_01/core/main）。因而必须携带 world/lot/seed/revision/source-bundle/record hash，才能将局部32位标签解析为真实身份。A1/A2恢复几何但修订号不同，不能偷换旧版为最新。根未宣称独立屏幕观察/GPU/生产/实战。

- VW-349、VW-357：已形成可调用 EYE-STATIC-1 独立有限包，不重复封装或发旧任务，不改 PREP_REVIEWED 的诚实适用域。当前实测 2 个真实静态宿主，不代表其余地块；
- VW-350：复用现有读取器作为实际离线静态身份来源，明确同编码跨lot/seed/revision不是同源，跨 lot word=1 的真实反例与原重复ID反例必须拒绝。不新造屏幕或遮挡证据，仍 REVISE。
- VW-351：按该次真实 source/lot/seed/revision/record 解析索引及属性域，拒绝 map键/tri_id 不同；逐面三个角读取/法线，首点代表法线只能在同法线平面夹具范围内成立。新增合法同源平面和非同法线三角负例；不将局部法线变换第三分量称屏幕深度。尚无真实屏幕输入，仍 REVISE。

本轮结合旧件，不新增编号；641登记17/112/291/221，221来源。散装候选400−2=398（70 PREP/243 PARTIAL/85 REVISE），这两个已被独立封装，不等于已合产品main或完善生产。5h35%、周78%，停止新增高级模型以保留白天额度。Opus V2 四项继续等待真实 Helium 候选。
