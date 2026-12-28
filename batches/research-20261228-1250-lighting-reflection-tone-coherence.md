# 12:50 三源补证｜让真实现有日光、反射和输出一致
本轮与[12:44 Helium视觉学习六包](helium-visual-lookdev-learning-20261228-1244.md)合并取证，不加新编号、不又发一批重复工具；用户要学习普适画面表现，本轮只使用虚构普通建筑显示。已查以下三条一手来源的正文，与历史题名/DOI去重。

## #342 Lukáš Hošek, Alexander Wilkie (2012)
*An Analytic Model for Full Spectral Sky-Dome Radiance*, ACM TOG 31(4), DOI [10.1145/2185520.2185591](https://doi.org/10.1145/2185520.2185591)，[作者机构](https://cgg.mff.cuni.cz/publications/an-analytic-model-for-full-spectral-sky-dome-radiance/)，[作者全文](https://cgg.mff.cuni.cz/projects/SkylightModelling/HosekWilkie_SkylightModel_SIGGRAPH2012_Preprint.pdf#page=1)，实际读§1、§2.3和参考生成。作者将太阳高度、空气浑浊和地面反照率联系起来拟合天空辐亮度；原工作针对昼间及日落临近，不等于日落后夜景或局部雾。借鉴一致的天光、太阳、地面反射概念；本项目已有解析天空与指数雾，先用已有参数做一致性实验，未经验证不移植光谱模型，不能把fogDen冒充物理浑浊参数。与632/291同包，非新天气系统。

## #343 Brian Karis (2013)
*Real Shading in Unreal Engine 4*, SIGGRAPH 2013 course notes，[Epic作者原文](https://cdn2.unrealengine.com/Resources/files/2013SiggraphPresentationsNotes-26915738.pdf#page=5)，非单独同行评审论文，无虚构DOI。实际读材质模型、预过滤环境反射与 split-sum 近似，其环境图的不同层级表示不同粗糙度，另计算观察角度相关项，作者明确近似误差及掠射角限制。借鉴用同一材质参数控制直接高光与环境反射，粗糙表面反射应变宽，而不仅是亮度下降。先据当前已有skyEnv做可控低成本试验；不盲搬UE4完整PBR/贴图系统，不用天空反射冒充真实邻楼镜面。439原号。

## #344 Krzysztof Narkowicz（2016-01-06）
*[ACES Filmic Tone Mapping Curve](https://knarkowicz.wordpress.com/2016/01/06/aces-filmic-tone-mapping-curve/)*，作者技术博客，无DOI。核正文、更新与作者说明；该有理式是利用ACES输出采样的近似，并非完整ACES色彩管理。作者指出简化拟合可能过饱和亮部，并强调曝光应在曲线之前、gamma 在之后。当前自身着色器使用同系数：先曝光、逐通道有理式、夹限、2.2 gamma近似。不是缺少色调映射，而应检查饱和高光、同一色调映射、一次颜色输出及预设。645/648共同视觉预设，非另造色彩系统。

## 根实际源对照（明确仅源码和JS数学转写，不是WebGL运行）
固定所有者批准的 ART-GRAMMAR-1 commit 60b086bf24ee2de539083231789032951184d3bb / tree 9c7ac29492ce8518ccd5242b0c2521561c07c578，产品main c24d267不变。实际读取 [city/light.mjs](https://github.com/handlast/vector-world/blob/60b086bf24ee2de539083231789032951184d3bb/web/tw-buildings/city/light.mjs)、[shaders.mjs](https://github.com/handlast/vector-world/blob/60b086bf24ee2de539083231789032951184d3bb/web/tw-buildings/city/shaders.mjs#L30-L128) 和 [render.mjs](https://github.com/handlast/vector-world/blob/60b086bf24ee2de539083231789032951184d3bb/web/tw-buildings/city/render.mjs#L212-L253)。
- day太阳仰角46.04°、dusk13.87°，夜47.91°是月预设；现有曝光分别1.02、1.04、1.08。无需另写黄昏算法，先试用户看得见的暖斜阳方向和合理阴面。
- fogDen三档0.0022、0.0034、0.0052，按实际式在距相机200m，高度0/20/60m的雾混合权重分别 day(.3181/.2344/.1219)、dusk(.4466/.3382/.1820)、night(.5954/.4681/.2645)。400m地面夜间已碰.78上限。这个是现有公式的数值转写，不是目测屏幕像素。近景不要整体套远景雾；实拍同机位确认。
- 可见天空与反射天空两套不同梯度：skyEnv L30–37 uses smoothstep，天空背景 L418–441 uses pow及其他云/日盘项。day方向y=.1/.5/.9，**仅基础天空梯度**反射RGB分别(.5483,.6904,.8379)/(.3618,.5368,.8050)/(.2200,.4200,.7800)，可见天空分别(.4474,.6073,.8201)/(.3162,.4992,.7970)/(.2368,.4338,.7830)。这些是未加太阳/云/雾/曝光的分项差异，不判定视觉缺陷已证；优先核是否造成玻璃颜色与眼前天空割裂，保留屏幕表现必要的艺术独立项。目标共享基础环境源而非要求整个反射图与天空逐像素相同。
- L108–118的skyEnv(R)不接收rough，粗糙度直接乘(1-rough)，同方向基础反射形状并不按粗糙度扩展；直接太阳高光另有rough调幂。先用同真实角色/固定照明和相机试粗糙度变化，观察金属、玻璃、石材反射是否区别；保留能量和实际材质身份。
- L126–128与L445–447已有同系数曲线。按现有 day exposure1.02，输入0.18/1/2/4/8按源公式与gamma转写的输出为.5542/.9076/.9614/.9884/1.0。曲线夹限的线性输入（曝光后）阈值约7.2417；高亮值层次压缩不是缺少HDR式映射。不要继续单纯加亮所有材质；先辨亮白招牌、金属高光和淡色墙是否挤在高端。不能把这些值当截图像素实测。

## 原任务精准补证（无新任务）
632/291同现有昼夜实际切换，对照“太阳与天空对应关系、地面填充、近远雾”三个变量；439同一方向、同真实构件，粗糙度直接高光与环境量/形状分开；645/648共同预设的高光层次/材质色彩、A/B/A与既有夜灯完整。用12:44的共同门槛、真实近/街/远固定机位及原有工具；不重新派首版、不再命令新增独立校验器。无法接实际入口明确WAIT。图像、浏览器性能、真实GPU均仍待量测，不将JS数值当渲染。收件查本轮21页，cursor之后无新增（含边界1封此前已处理），聚落与双Demo状态不变。
