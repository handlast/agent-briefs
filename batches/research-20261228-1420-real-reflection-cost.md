# 14:20 三来源：真实城市玻璃的反射策略与捕获预算
日期 2026-12-28（北京）。用户 14:15 提出镜面；当前唯一 Astra 已启动 MIRROR-1 小切片；本研究不是再派一份同类实现。只研究虚构城市的显示。

## 三个一手来源（#351–353）
1. **#351 Three.js r180 CubeCamera.js**，[固定版本原代码](https://raw.githubusercontent.com/mrdoob/three.js/r180/src/cameras/CubeCamera.js)，169–220 行。六个90度相机渲染立方体的六个面；正常完成恢复 render target、face/mipmap 和 XR。图片内容来自实际场景；成本是每次更新六次场景渲染，不是每个反光像素都射线求交。此实现不是失败事务，外层需保证状态恢复。
2. **#352 Sébastien Lagarde（2012-09-29）Image-based Lighting approaches and parallax-corrected cubemap**，[作者原文](https://seblagarde.wordpress.com/2012/09/29/image-based-lighting-approaches-and-parallax-corrected-cubemap/)，26–32、64–92、405–413 行。远场环境图缺真实邻楼位置；局部捕获越远越不准确，可用场景代理盒的反射射线交点调整采样方向，但只是近似，不能宣称严格平面镜。局部探针按实际区域、灯光条件复用；低频远场和局部高频分开。
3. **#353 Three.js r180 Reflector.js**，[固定版本原代码](https://raw.githubusercontent.com/mrdoob/three.js/r180/examples/jsm/objects/Reflector.js)，110–211、229–233 行。通过当前相机关于实际平面的镜像变换、裁剪与投影纹理渲染，对有限平整表面最符合真正镜面。每平面至少额外一次场景绘制，正常恢复目标、可见性、XR 和阴影状态；被遮/背向应避免无意义捕获，资源需释放。不能直接拿其独立材质覆盖现有玻璃语义或复刻示例，不另换引擎。

## 真源数量而非假性能
LOOKDEV-1 实际已验 tree `7d4d30569a7fb7013b6dd93dbc3868e212107feb`，Node 实际执行 `planDistrict(seed,30).lots.map(l=>generateBuilding(l,seed))`，读取各构件 poly/z/yaw/origin、真实 face 标签。palette.mjs 36–37 映射 glass 和 storefront 至同一 GLASS；shaders.mjs 中 glassMat 为 rough=.09/spec=.24/metal=.06；既有 shadeUrban 的反射方向和 Fresnel 近似真实在用，但 skyEnv 只有解析天光。现有 finishCol 已曝光、filmic 和 gamma，若捕获再当线性混合会双重变换，必须明确色彩阶段。

| seed | 全部真实构件 | glass | storefront | 不同楼体/面 | 按真实外法线与外面位置5位小数归并的不同平面键 | 每窗6面捕获假设渲染次数 |
|---|---:|---:|---:|---:|---:|---:|
| 11 |12641|2060|129|120|222|13134|
| 17 |13311|2182|136|120|245|13908|
| 23 |12798|2189|134|120|242|13938|

三种子全部玻璃构件有可识别面标签。不能把一个楼体面当一片共面镜子（屋层退台、窗深等还分222–245个平面）。计数仅是实际生成器数据；最坏逐窗重复捕获的次数是乘六的成本假设，不是帧率/实测GPU。仅一张128²六面RGBA8基础颜色纹理约0.375 MiB，256²约1.5 MiB；mip、深度、临时目标、驱动开销不计。不得以此冒充显存实测。

## 当前采用原则与验收
- MIRROR-1 在途，不扩范围。先单个真实局部探针（6面、近似）或单个现有平面的一次实际反射（更准确）；不为两千扇窗逐个渲染，不以贴图冒充。
- 玻璃/店窗同一语义，现有粗糙度、亮窗、几何不改变。真实场景切换时探针按源/光照阶段更新，静止状态不频繁重烘焙；回退原效果。近景邻楼轮廓真实、视角变化合理；失败恢复摄像机共用uniform、目标和可见性，拒递归/自采样及双重色调。真实软件WebGL2同机位A/B/A和原有基线回归；无原生GPU/生产证据即WAIT。
- 既有 VW-439 / 291 / 609 / LOOKDEV-1 作为适配和资源基础，原优先级与验收边界不变。暂不重复派发，待小切片实际结果决定是否补近景镜面精度（平面组）或多探针远景，禁止过度构建框架。
