# VW-388｜论文拆解：真实显示UV与材质重复来源审计

状态：READY（由所有者指派后领取）
产品固定基线：`10a9fb36c11c9680e0d15a9a3065eeae7227d437`（handlast/vector-world）。

## 来源与边界
Bruno Lévy、Sylvain Petitjean、Nicolas Ray、Jérôme Maillot (2002), *Least Squares Conformal Maps for Automatic Texture Atlas Generation*, ACM TOG 21(3):362–371. DOI [10.1145/566654.566590](https://doi.org/10.1145/566654.566590)，[作者全文](https://brunolevy.github.io/papers/LSCM_SIGGRAPH_2002.pdf)。 借鉴表面分片、近似保角展开和图集组织的思路，用于向量编译器和眼睛定位材质错位、连续性及展开失真；不同于Ptex面间采样、随机纹理、QEM简化或339单件周期。仅原创离线原型，保角不等于全局无重叠或真实纹理保真。不改生产、碰撞、物理、技能、真实几何/UV，不移植论文代码或图。

## 独立工作
追踪真实建筑生成、显示烘焙、aUv/材质槽/法线的现行入口，固定主线至少3栋不同风格，逐面导出顶点位型、UV、三角索引、面朝向、构件ID及材质角色；区分世界米制UV、图集UV和采样阶段重复参数。与339单件周期工具区别：此处诊断实际三角UV，不设想修改尺寸。

## 独立验收与反例
独立从实际CPU bake的上传数组取样并验证相同构件/面和UV，统计不连续边、UV退化/反向和非均匀比例；含贴花、玻璃、木材方向特殊例、不同物体相同几何、不同seed。原始世界属性不可缺失；真实像素未知不能称画面接缝。

## 交付
- 仅新增 `tools/vw_lscm_388/`、`tests/test_vw_lscm_388.*`、`docs/research/VW-388-LSCM.md` 中必要文件；不依赖同批未回执候选，不自行派代理、不推送。
- 精确基线及候选tree、真实来源路径及SHA/字节、独立正反例、适用范围及回退、复跑命令、CPU耗时和空间成本。实际GPU、浏览器像素或实战缺输入标WAIT_INPUT；合成测试不是实测。
- 独立纯文本 `VW-388.patch` 附SHA256/字节和报告，4–10项合并一次用户人工确认回执，不含ZIP、合并补丁、私人配置或日志。
