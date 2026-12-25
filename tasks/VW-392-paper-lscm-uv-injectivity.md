# VW-392｜论文拆解：UV全局重叠与折叠独立门禁

状态：READY（由所有者指派后领取）
产品固定基线：`10a9fb36c11c9680e0d15a9a3065eeae7227d437`（handlast/vector-world）。

## 来源与边界
Bruno Lévy、Sylvain Petitjean、Nicolas Ray、Jérôme Maillot (2002), *Least Squares Conformal Maps for Automatic Texture Atlas Generation*, ACM TOG 21(3):362–371. DOI [10.1145/566654.566590](https://doi.org/10.1145/566654.566590)，[作者全文](https://brunolevy.github.io/papers/LSCM_SIGGRAPH_2002.pdf)。 借鉴表面分片、近似保角展开和图集组织的思路，用于向量编译器和眼睛定位材质错位、连续性及展开失真；不同于Ptex面间采样、随机纹理、QEM简化或339单件周期。仅原创离线原型，保角不等于全局无重叠或真实纹理保真。不改生产、碰撞、物理、技能、真实几何/UV，不移植论文代码或图。

## 独立工作
对候选2D三角和原身份构造独立保守检测，不仅检查有向面积还检查非邻接面交叠、边界自交及共同边界允许接触语义；输出确切三角ID对和面积，支持有限规模分块查询。

## 独立验收与反例
最少覆盖镜像翻转、同绕序大重叠、共边/尖角接触、T结点、极细尖角、共享边拓扑错、重复面和NaN；与独立精确分数真值比对，不接受仅局部保角的假PASS；输入太大保留UNKNOWN而非忽略。

## 交付
- 仅新增 `tools/vw_lscm_392/`、`tests/test_vw_lscm_392.*`、`docs/research/VW-392-LSCM.md` 中必要文件；不依赖同批未回执候选，不自行派代理、不推送。
- 精确基线及候选tree、真实来源路径及SHA/字节、独立正反例、适用范围及回退、复跑命令、CPU耗时和空间成本。实际GPU、浏览器像素或实战缺输入标WAIT_INPUT；合成测试不是实测。
- 独立纯文本 `VW-392.patch` 附SHA256/字节和报告，4–10项合并一次用户人工确认回执，不含ZIP、合并补丁、私人配置或日志。
