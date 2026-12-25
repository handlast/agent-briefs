# VW-445｜同帧批量观察：共享遍历与每条射线独立最近可见构件

状态：REVISE（独立验收后定向返工；仅原编号）
产品固定基线：`9b03fe4767bcee809bf2a7d79878bca23d84a215`（handlast/vector-world）。

## 来源与范围
Ingo Wald, Solomon Boulos, Peter Shirley (2007), *Ray Tracing Deformable Scenes using Dynamic Bounding Volume Hierarchies*, ACM Transactions on Graphics 26(1), DOI [10.1145/1189762.1206075](https://doi.org/10.1145/1189762.1206075)，[作者提供的论文](https://www.sci.utah.edu/~wald/Publications/2007/BVH/download/togbvh.pdf)。借鉴对相近射线分组共享访问与保守排除的思路，不复制论文原文/原图/伪代码或源码。区别既有VW356–363单射线真值和VW364–371线性BVH建树/节点更新；本批只研究真实数据同帧批量只读观察，绝不更改碰撞、游戏技能、破坏、物理或生产渲染/眼睛权威。主线现有 [单栋R3工具链](https://github.com/handlast/vector-world/blob/9b03fe4767bcee809bf2a7d79878bca23d84a215/docs/VW_SINGLE_BUILDING_TOOLCHAIN.md)，如采集必须记录可信源/身份/全局LOD与所有必要属性，避免假输入。

## 独立工作
仅独立只读可见性/眼睛取证：在相同实际三角中保留每射线最接近交点、稳定真实member ID及face索引，访问顺序可改变但最终结果不可。使用独立逐三角 oracle，不将结果变成游戏碰撞或技能决定。

## 验收与反例
真实nw_01/街区不同朝向抽样，验证空隙穿过、相等距离tie、镜像/旋转、可见表面与背面规则、相邻不同材料/同ID重名；不同顺序、packet size及真实属性变化时每条ray的结果与独立oracle一致，错误源/几何必须拒。

## 交付
- 仅新增 `tools/vw_coherent_ray_445/`、`tests/test_vw_coherent_ray_445.*`、`docs/research/VW-445-COHERENT-RAY.md` 必要独立文件；不改生产/旧工具、不推产品、不依赖未回候选、不自行派代理。
- 精确基线及候选tree、实际输入和输出SHA/字节、独立正反例及适用域/回退/实际CPU成本；未证屏幕/GPU/实战标WAIT_INPUT。
- 单独纯文本 VW-445.patch 附SHA256/字节和报告，4–10项联合一次人工确认回执、不打ZIP、不含私人文件。


## 2026-12-25 18:23 独立复验定向返工
原4/4通过，真实387件4644三角，144固定视线独立 plane/oriented-edge oracle 105 hit 正反顺序0差，最大t误差5.33e-15。普通有界数值域核心可保留，但合法近等距链（t=5.00000004/5.00000012/5.00000020）4种访问顺序产生3种member ID；缺访问序列[]漏真实命中、负索引返回face=-1、bool和无限t_eps接受，微小真实三角被固定det阈值滤掉。需要以真实最近t定义一致、传递的tie集合和确定性身份规则，完整覆盖真实三角索引且拒非法输入；窄小/极端范围明确前置约束或独立精确回退。不能以两种遍历的普通样本通过解决顺序不变门禁。
固定原基线9b03fe4，继续仅独立离线补丁，真实GPU/实战WAIT_INPUT。不重复创建新任务。
