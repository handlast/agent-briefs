# VW-395｜论文拆解：真实建筑UV连续性与成本独立对照

状态：READY（由所有者指派后领取）
产品固定基线：`10a9fb36c11c9680e0d15a9a3065eeae7227d437`（handlast/vector-world）。

## 来源与边界
Bruno Lévy、Sylvain Petitjean、Nicolas Ray、Jérôme Maillot (2002), *Least Squares Conformal Maps for Automatic Texture Atlas Generation*, ACM TOG 21(3):362–371. DOI [10.1145/566654.566590](https://doi.org/10.1145/566654.566590)，[作者全文](https://brunolevy.github.io/papers/LSCM_SIGGRAPH_2002.pdf)。 借鉴表面分片、近似保角展开和图集组织的思路，用于向量编译器和眼睛定位材质错位、连续性及展开失真；不同于Ptex面间采样、随机纹理、QEM简化或339单件周期。仅原创离线原型，保角不等于全局无重叠或真实纹理保真。不改生产、碰撞、物理、技能、真实几何/UV，不移植论文代码或图。

## 独立工作
使用真实当前基线至少3类都市构件及屋顶、家具，独立从原UV/真实3D几何组一个有限chart原型（不依赖本批未回执代码）；比较伸缩、角度、正负面积、边缘差/密度、全局重叠、身份映射和图集空间。不要把连续无纹理单色当改善。

## 独立验收与反例
固定输入/源hash/相机，A/B/A显示对照仅实际浏览器像素可称视觉；保留高频砖缝、开口、木纹方向、窗/屋顶及未支持材料回退。总CPU构造时间、分配字节、UV额外字节、源顶点不变及实际被采用比例。独立反例需拒空样本、假hash、同源自证、相同或全零图。GPU实战缺输入如实WAIT_INPUT。

## 交付
- 仅新增 `tools/vw_lscm_395/`、`tests/test_vw_lscm_395.*`、`docs/research/VW-395-LSCM.md` 中必要文件；不依赖同批未回执候选，不自行派代理、不推送。
- 精确基线及候选tree、真实来源路径及SHA/字节、独立正反例、适用范围及回退、复跑命令、CPU耗时和空间成本。实际GPU、浏览器像素或实战缺输入标WAIT_INPUT；合成测试不是实测。
- 独立纯文本 `VW-395.patch` 附SHA256/字节和报告，4–10项合并一次用户人工确认回执，不含ZIP、合并补丁、私人配置或日志。
