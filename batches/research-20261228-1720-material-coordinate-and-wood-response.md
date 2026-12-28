# 17:20 三源｜材质质感应随构件，而不是随世界坐标漂移

按所有者今日要求：材质衍生通用构件、构件自由组合、材质决定表面对光的响应。几何形状决定真实投影；外观是衍生层，不反写几何。保持风格约束只控制自动生成，玩家自由搭建不受审美暗改。
 
## 三份原始资料
- #369 Ryan Geiss (2007), *Generating Complex Procedural Terrains Using the GPU*, GPU Gems 3, Chapter 1 §1.5，[NVIDIA 原章](https://developer.nvidia.com/gpugems/gpugems3/part-i-geometry/chapter-1-generating-complex-procedural-terrains-using-gpu)，非同行评议论文。本轮仅参考材质章节，不迁移地形引擎。任意表面可按法线权重融合三轴投影，避免单一平面投影伸长；每个投影的细节梯度须变换至同一坐标系。对砖石、泥土等近各向同性材质有意义，不能把定向木纹和拉丝统一成轴间随机混合。
- #370 Stephen R. Marschner, Stephen H. Westin, Adam Arbree, Jonathan T. Moon (2005), *Measuring and Modeling the Appearance of Finished Wood*, SIGGRAPH 2005，[作者原文及数据说明](https://www.cs.cornell.edu/~srm/publications/SG05-wood.html)，DOI [10.1145/1186822.1073254](https://doi.org/10.1145/1186822.1073254)。木材抛光的特殊方向高光来自内部纤维散射，并非普通随机颜色或直接套金属反射。当前引擎仅可先实现可控方向与材质响应的低成本近似，不声称复现完整物理模型。
- #371 Albert Julius Liu, Zhao Dong, Miloš Hašan, Steve Marschner (2016), *Simulating the Structure and Texture of Solid Wood*, ACM TOG 35(6), 170:1–11, DOI [10.1145/2980179.2980255](https://doi.org/10.1145/2980179.2980255)，[作者项目与原文](https://research.cs.cornell.edu/wood/)。体积式纹理将年轮、孔隙和纤维方向联系起来，同一材料可在不同表面生成连贯外观；这里只借鉴稳定物料坐标与多尺度参数，不复制其资源、代码、论文效果图，也不直接套用复杂离线光照。

## 真实引擎源码与 CPU 对照（不是像素验收）
精确 ART 候选 60b086bf24ee2de539083231789032951184d3bb / tree 9c7ac29492ce8518ccd5242b0c2521561c07c578，Three r180 / Node24。源[城市材质palette](https://github.com/handlast/vector-world/blob/60b086bf24ee2de539083231789032951184d3bb/web/tw-buildings/city/palette.mjs#L24-L54)、[meter-UV bake](https://github.com/handlast/vector-world/blob/60b086bf24ee2de539083231789032951184d3bb/web/tw-buildings/city/bake.mjs#L12-L72)、[woodAccentMat](https://github.com/handlast/vector-world/blob/60b086bf24ee2de539083231789032951184d3bb/web/tw-buildings/city/shaders.mjs#L283-L288)。
1. 原真实角色映射有七组共享shader语义：concrete/precast/parapet；cladding/tile/stone；metal/mullion/railing/hvac/frame；glass/storefront；sidewalk/curb；sign/vending_face；beacon/lamp。角色间有颜色增益区别，但前三组各自共享同一图样及基础 rough/spec。砖石/墙面/石头不同的材料角色，目前不能保证独立材质行为。尤其所有 cladding/tile/stone 走同一0.48×0.22m砌块图样（现有程序纹理，不是缺贴图）；裸平漆不该冒用此图样。
2. 真实 planDistrict(seed,30,'terrace') → generateBuilding(lot,seed)：11/17/23 各 10288/10960/10651 件，其中木件187/254/202（合计643），cladding 311/239/297、tile 809/1252/686、stone 304/324/305。已有木/石/涂层不能靠增加颜色替代真实独立材质消费者。
3. 实际木件 nw_01/gf/front/canopyWood（11、17），sw_01/gf/front/canopyWood（23），分别将同一件保持 ID/role/color/轮廓仅在世界 X 平移 0.0625 m。实际 bakeSector 前后 aSem/aCol 完全相同，但 8 个真实顶点的 U 变化约 -0.0625m（如 11.380000114→11.317500114）。源 woodAccentMat 的周期8/m、smoothstep分量在该顶点从约0.19826变为1.0（独立CPU计算原公式）。不是已录屏的材质闪动证据；它说明同一材料+构件ID仅移动，就会在世界投影下改纹理相位。全场连续砖墙可选世界锚定，但玩家移动木板/家具应选构件/材料局部锚定，避免纹理“滑动”；真实多构件同材质拼缝可以显式共享材料锚。
4. 原 faceBasis 按每面最长边选择 U/V，方位及不规则面存在跳轴的可能；当前 wood 的固定条纹还未受独立footprint消隐控制。源 shader 已有微高/粗糙度/高光近似与分米尺度；不要重写整个 shader 或强拉清漆/金属BRDF。三轴方案只能用于确实需要的各向同性面。
 
## 现有任务的六项可操作增量（不重开任务或工具）
- **671 / 621**：材料身份与功能角色分离，用已有材料目录、真实侧面绑定、厚度独立与真bake输入实现最小合法消费者。第一轮只覆盖木、石/砖、裸水泥/漆、金属、玻璃现有可表达面；必须现场实际颜色/rough/spec/方向输入发生可观测变更而不是单独描述。保护道路paint、原图样/默认回退、无重叠面及源身份。
- **187 / 393**：同一材质、构件整体移动/旋转、重复复制、不同尺寸与厚度；局部纤维/纹理密度应保持，确需世界拼接时才显式共享锚。原真实三seed/8点相位反例作为回归，区分坐标设计与视角采样；禁止静默改变厚度或实体尺寸。
- **430 / 431**：石/水泥等可试三平面或现有空间噪声；木和拉丝明确局部主轴、端面可不同、漆层用独立微粗糙度而不是砖缝。复用已存在 bumpN/footprint/材质层，验证锐角和真接缝，避免同材质“贴图块”变成每面重复斑点；不要伪造实际结构边。
- **434** 只读依赖：真实材质的参数由同源统一消费者读取，不靠硬写角色常数强制覆盖；木/金属/玻璃在正面与掠射角、昼夜同相机的差异，先测实际显示路径再讨论完整PBR。预览软件WebGL2由Dot核，原生GPU/生产仍WAIT。

本轮不新增任务ID，不拆纯数值工具；优先是真入口能表达材质差异，继而让批量种子和手动自由搭建同时复用。与[17:16 五补丁验收](helium-five-visual-prep-independent-review-20261228-1716.md)一致，不重复发已有首版。
