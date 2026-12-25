# VW-390｜论文拆解：单三角局部坐标及保角残差公式

状态：READY（由所有者指派后领取）
产品固定基线：`10a9fb36c11c9680e0d15a9a3065eeae7227d437`（handlast/vector-world）。

## 来源与边界
Bruno Lévy、Sylvain Petitjean、Nicolas Ray、Jérôme Maillot (2002), *Least Squares Conformal Maps for Automatic Texture Atlas Generation*, ACM TOG 21(3):362–371. DOI [10.1145/566654.566590](https://doi.org/10.1145/566654.566590)，[作者全文](https://brunolevy.github.io/papers/LSCM_SIGGRAPH_2002.pdf)。 借鉴表面分片、近似保角展开和图集组织的思路，用于向量编译器和眼睛定位材质错位、连续性及展开失真；不同于Ptex面间采样、随机纹理、QEM简化或339单件周期。仅原创离线原型，保角不等于全局无重叠或真实纹理保真。不改生产、碰撞、物理、技能、真实几何/UV，不移植论文代码或图。

## 独立工作
从有限非退化3D三角构造稳定正交切向基，独立推导分片线性UV的两个Cauchy–Riemann残差与面积权重，返回原始顶点索引和明确单位；比较等角映射、剪切、拉伸、反射，独立计算雅可比奇异值。

## 独立验收与反例
解析平面和上千刚体、尺度、平移对照；独立高精度参考检查退化、近平行、巨大有限数和极小面；不让NaN/零能量塌缩通过，不将低残差当全局无重叠。

## 交付
- 仅新增 `tools/vw_lscm_390/`、`tests/test_vw_lscm_390.*`、`docs/research/VW-390-LSCM.md` 中必要文件；不依赖同批未回执候选，不自行派代理、不推送。
- 精确基线及候选tree、真实来源路径及SHA/字节、独立正反例、适用范围及回退、复跑命令、CPU耗时和空间成本。实际GPU、浏览器像素或实战缺输入标WAIT_INPUT；合成测试不是实测。
- 独立纯文本 `VW-390.patch` 附SHA256/字节和报告，4–10项合并一次用户人工确认回执，不含ZIP、合并补丁、私人配置或日志。
