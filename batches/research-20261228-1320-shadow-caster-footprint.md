# 13:20 三源补证｜先让现有阴影投得对，再考虑软阴影
只为虚构普通建筑预览，沿12:44视觉学习六包与VW-299/609原号，不另建算法或验收平台。

## #345 William T. Reeves, David H. Salesin, Robert L. Cook (1987)
*Rendering Antialiased Shadows with Depth Maps*, Computer Graphics 21(4):283–291，[Pixar原文](https://graphics.pixar.com/library/ShadowMaps/paper.pdf#page=2)，书目候选 DOI 10.1145/37401.37435（原文作者/刊卷页已核，DOI解析本轮未独立打开）。论文提出先逐样点作深度比较再过滤结果，区别于先平均深度再比较。当前自研方案已有逐深度比较6点采样，无须从零写PCF，先确认实际覆盖、偏差及是否缺遮挡几何。

## #346 Randima Fernando (2005)
*Percentage-Closer Soft Shadows*, SIGGRAPH 2005 technical sketch，[NVIDIA作者原文](https://download.nvidia.com/developer/presentations/2005/SIGGRAPH/PCSS.pdf#page=1)。书目候选 DOI 10.1145/1187112.1187153（作者文档/方法已核，DOI解析本轮未独立打开）。按遮挡与接收距离和光源大小估半影，再改变PCF核，原推导有平行面近似；原论文老GPU结果不外推当前浏览器。当前静态城市场景固定核，不宜盲加几十样点。只有真实影子源正确且现有预算允许，才试有界随距离变化的显示核；不要直接套点光公式给方向光。

## #347 Microsoft Learn 官方开发资料
*[Common Techniques to Improve Shadow Depth Maps](https://learn.microsoft.com/en-us/windows/win32/dxtecharts/common-techniques-to-improve-shadow-depth-maps)*，非论文、无DOI。实际读投影紧度、bias、近远视角与像素对齐。影子边缘锯齿和浮离可来自投影/遮挡源/偏差；提高分辨率只是其一；动态贴合可能出现抖动。当前是静态全街区烘焙，先修保守真实尺寸和同一光源的投影，不迁移DirectX或CSM。

## 实际基线原 CPU 运行与可追溯发现（非WebGL）
原main c24d267347167d932f0bc8b84139ff7ddfd53852 / tree031f1e56c44b5c59385326641c1f3e8a7841e388，Node24.24.0、Three r180。核安全的纯显示[city/volumes.mjs](https://github.com/handlast/vector-world/blob/c24d267347167d932f0bc8b84139ff7ddfd53852/web/tw-buildings/city/volumes.mjs#L13-L57)、[finish/volumes.mjs](https://github.com/handlast/vector-world/blob/c24d267347167d932f0bc8b84139ff7ddfd53852/web/tw-buildings/finish/volumes.mjs#L21-L50)、[city/shaders.mjs](https://github.com/handlast/vector-world/blob/c24d267347167d932f0bc8b84139ff7ddfd53852/web/tw-buildings/city/shaders.mjs#L38-L51)，三个与ART候选同blob。
真实 planDistrict(seed,30) → generateBuilding(lot,seed) → b.occluders → bakeDistrictSunDepth(...,size)：
- seed11/17/23 实际楼件12641/13311/12798，实际阴影烘焙盒69/73/72，仅828/876/864三角。现有投影主要来自楼体大盒，不是每个门檐、栏杆、细构件或树；这解释可表达范围，不宣称每个物体应投影或已经在屏幕证实漏光。CPU原影图是真，不是样板合成。
- 日/暮、三seed、三尺寸共18次真烘焙。1024影图世界texel .1332–.1352m，六点核最大半径因2.4倍系数为 .3197–.3245m；按着色器公式 normal偏移 .2065–.2096m，另有深度偏差区间约 .1465–.4259m（角度依赖，不应把数值直接相加当可见间隙）。对近距离细构件可能过大，仅待像素实测。512/1024/2048单张Float32数组为1/4/16 MiB。单次CPU计时受热身和运行干扰：512 6.31–35.32ms，1024 26.50–87.20ms，2048 77.25–163.06ms；不是稳定性能基准，也不是GPU时长。
- seed11 day 1024非零深度样点470557/1048576，dusk378426/1048576；32bit深度数组实际存在、光源变化重新烘焙；真实影纹理如何投到玻璃和门廊仍需浏览器。
- 首先使用原框架测试细构件真实显示投影支持、源占用与当前AO区分、原固定近景及街区机位，尝试现有1024与有限偏移调整，必要才选2048或局部更细真实遮挡候选；不可单纯四倍内存或改假AO掩盖错误。原609资源原子性工具保留，不以新数组适配器替代真uniform。与[同轮18份独验](helium-terrain-twin-and-visual-eighteen-review-20261228-1320.md)互证。未得真实GPU/像素继续WAIT。
