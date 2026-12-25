# VW-394｜论文拆解：有界纹理图集打包和边缘隔离

状态：READY（由所有者指派后领取）
产品固定基线：`10a9fb36c11c9680e0d15a9a3065eeae7227d437`（handlast/vector-world）。

## 来源与边界
Bruno Lévy、Sylvain Petitjean、Nicolas Ray、Jérôme Maillot (2002), *Least Squares Conformal Maps for Automatic Texture Atlas Generation*, ACM TOG 21(3):362–371. DOI [10.1145/566654.566590](https://doi.org/10.1145/566654.566590)，[作者全文](https://brunolevy.github.io/papers/LSCM_SIGGRAPH_2002.pdf)。 借鉴表面分片、近似保角展开和图集组织的思路，用于向量编译器和眼睛定位材质错位、连续性及展开失真；不同于Ptex面间采样、随机纹理、QEM简化或339单件周期。仅原创离线原型，保角不等于全局无重叠或真实纹理保真。不改生产、碰撞、物理、技能、真实几何/UV，不移植论文代码或图。

## 独立工作
独立实现有限chart平面多边形/矩形候选打包、像素尺寸及多级mip边界留量；保守边界或独立栅格验证图集不重叠，明确旋转能否保留切向方向和重复纹理语义。报告实际占用、分配总字节（各通道与mip）和退回比例。

## 独立验收与反例
不同形状、密集细条、边缘贴合、极端长宽、重复名称、旋转方向和超尺寸预算；独立逐像素/边界参考，禁止自报占用或假GPU数据。若硬件/纹理采样不可测标WAIT_INPUT。

## 交付
- 仅新增 `tools/vw_lscm_394/`、`tests/test_vw_lscm_394.*`、`docs/research/VW-394-LSCM.md` 中必要文件；不依赖同批未回执候选，不自行派代理、不推送。
- 精确基线及候选tree、真实来源路径及SHA/字节、独立正反例、适用范围及回退、复跑命令、CPU耗时和空间成本。实际GPU、浏览器像素或实战缺输入标WAIT_INPUT；合成测试不是实测。
- 独立纯文本 `VW-394.patch` 附SHA256/字节和报告，4–10项合并一次用户人工确认回执，不含ZIP、合并补丁、私人配置或日志。
