# VW-338｜论文拆解：接缝、保真与资源独立验收

状态：READY（Helium；论文研究第20批）。
独立基线：handlast/vector-world main `7a505ccd74d3570e982eacd9a4bc7ee198f22bf1`；不依赖其他待审 patch。

## 研究来源与限定
Brent Burley、Dylan Lacewell（2008），*Ptex: Per-Face Texture Mapping for Production Rendering*，Computer Graphics Forum 27(4)，DOI [10.1111/j.1467-8659.2008.01253.x](https://doi.org/10.1111/j.1467-8659.2008.01253.x)。[Eurographics 原文](https://diglib.eg.org/items/3ff80cb9-c0b7-453f-b923-97285de930fa)、[Disney 作者机构发布页](https://disneyanimation.com/publications/ptex-per-face-texture-mapping-for-production-rendering/)。借鉴面独立纹理以及邻面方向与层级过滤思路，原论文面向影视细分曲面，不能把其性能结论外推至本引擎。区别于已有 VW-187 的表面UV相位、VW-212～219 材质抗重复以及 VW-315～322 矢量纹理；本批只研究面间取样/分辨率/缓存。只读真实基线，原创静态显示离线实验，不改生产渲染、地图、碰撞、承重、眼睛、身份权威或 main。

## 独立交付
用独立自造小型静态建筑面组合，建立明确几何主键、面邻接与已知连续/合法不连续纹理，比较当前简单钳位/统一分辨率基线与候选实际取样的图像数组；用独立解析真值或高密度参考计算 seam error、跨材质污染、远距离混叠、细节保真和实际分配/时间；缺候选用独立中立接口并明确WAIT_INPUT，绝不拿自生成随机样本当候选。必须注入错误旋转、错误邻接、过度模糊、空和NaN、伪性能报告，门禁拒绝。

## 验收与回执
- 先核实真实、相关基线输入与调用位置，明确实际/自造样本分别是什么，附原始输入、输出、参数、可复现命令及独立真值；不能只交常量标签、范围检查、与任务无关的循环或自行声明 PASS。
- 独立正负例必须实际运行，包含本题列出的反例；报告数值误差、真实分配字节或相关运行耗时（ms），各指标按适用范围说明。缺真实输入、关键算法或环境时标 WAIT_INPUT / PARTIAL，不编造也不误报通过。浏览器/GPU未运行则明确未验。
- 本题独立提交新增 docs/data/tools/tests 及独立纯文本 `VW-338.patch`；附确切基线、候选 tree、patch SHA256、字节数、原始测试输出、局限。4～10项一封经主人确认发送的独立纯文本附件，不使用ZIP、合并patch或脚本附件。不推送、不发PR、不自己派代理，不复制论文原图及第三方代码，不导出私有日志。已验证的部分保留，修订照失败点，不重做。
