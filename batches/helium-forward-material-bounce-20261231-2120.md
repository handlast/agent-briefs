# BOUNCE-01–08｜太阳照亮木墙后，附近阴影自然得到微暖反射色（前瞻）
前瞻假设旧材质、形体、实际接触阴影已完成；下一代可把体积感推进至周边材质影响间接漫射光，不是调全局滤镜，也不是把墙变成发光体。实际当前仍需验收 CELM 与 L02，现阶段不实装。沿 VW299/306/609、431/434/671、503、H5/HOUSEP15 既有阴影链；原 H5 有色近场遮挡仅扣除间接环境光，本批新增真材质反射色源及一次可见性受限补光，不重复阴影/AO/路灯/天气/水镜面。WebGL2低成本近场，不要求光追、SDFGI 或重写渲染器。
实际创作候选源；真实 city/render.mjs 先收街道/楼体发光 emitter，静态 bakeUrbanLightField；创作编辑 refresh 不独立更新材质反射，shader urbanLightField 受 uLampOn 与 uFb.z 限制。原函数推测是正确夜间 2D 设计，不是现有bug。实际调用 bakeUrbanLightField, 16×16 RGBA32F 4096 B：无发光源全0；同一红 emitter y=1 和9 纹理 SHA 完全相同、320非零值，中心 [0.385636,.053915,.014096,.431701]；蓝色替换中心 [.008628,.052634,.385636,.431701]。证明该夜灯纹理不能充当带高度/遮挡的漫反射解，不改现有夜灯。未做真玩家实拍或GPU预算，待真正消费者。
一手参考：
- [Bunnell, GPU Gems 2 ch.14](https://developer.nvidia.com/gpugems/gpugems2/part-ii-shading-lighting-and-shadows/chapter-14-dynamic-ambient-occlusion-and)：局部面元位置、法向、面积与直接照度参与漫反射转移；不移植整套GPU算法。
- [Majercik et al., DDGI 2019](https://research.nvidia.com/publication/2019-05_dynamic-diffuse-global-illumination-ray-traced-irradiance-fields)：照度场可按空间采样、可见性需分离；不宣称本产品实现光追。
- [Godot SDFGI 文档](https://docs.godotengine.org/en/stable/tutorials/3d/global_illumination/using_sdfgi.html)：间接光能量限制、跨层漏光及更新成本；仅取工程边界，不引入Godot。
真实精确入口公开固定Step14 ee9bf7321eac1730f894f1dbf511ef675c70a6ff（见 [REBUILD_PLAYER.md](../REBUILD_PLAYER.md)），按当前实际源重建并复用真正同一 Board/bake/shader，若累积接口没到以实际单独前置或明确 WAIT；不新分支、不改 main。

|切片|优先|具体边界及验收|最低正/反|
|---|---|---|---|
|BOUNCE-01|P0|实际手建 opaque 面元由真实source+child面、法向/面积、线性色与太阳可见度生成，身份稳定；玻璃/非受光/背面/虚影/失效源不得当太阳反射源。|12/20|
|BOUNCE-02|P0|有限单次漫反射能量转移，仅近场真实朝向相见、距离/面积限幅、可见性；不能以AABB当最终遮挡，不以墙色覆盖接收件颜色；测试白/暖木/红砖/冷蓝同亮度，遮挡及移除严格恢复。|12/20|
|BOUNCE-03|P1|控制上限：固定低密度网格或少量可见面元采样，空间局部脏区、无新 per-part shader/灯；真预算显示，超过安全限回退旧光场，不无限递归反馈。|10/14|
|BOUNCE-04|P1|从实际共享Board commit/撤销/保存恢复更新仅受影响区域，零预览写，版本过期不套旧数据；同身份移动/增删不残留旧色；禁 camera-only 改世界值。|12/18|
|BOUNCE-05|P1|仅接真实 shader 漫反射间接项，保原直射光、真实阴影、AO、夜灯和透明路线；强度零在A1/A2各面/像素完全相同；测试太阳关/夜间/灯开不会把颜色烧进albedo。|12/18|
|BOUNCE-06|P1|实际隔墙、真门洞、楼层、薄墙、45°空角等可见性失败边界；不得穿墙补光；未供应真实开洞/动态遮挡明确WAIT并仅试实际可证表面。|12/20|
|BOUNCE-07|P1|用实际玩家建造一个暖木柱/中性墙/砖色墙同场，移开着色件、加挡板、开门洞、变天，晴日暖暮近中远同机位；看阴影是否自然、有层次且不变成霓虹色；只接入可信样例。|10/14|
|BOUNCE-08|P2|单一局部照明入口合测与低配自动降级、关闭后无成本/颜色残余、各资源释放、既有材质/操作/旧shader回归，无重复夜灯/AO；硬件、真机、审美未验标WAIT。|12/18|

联合12正18反、实际A/B/A与真实玩家源/几何/编辑；分担实现时一个 shared shader/consumer 负责人，先1/2→3/4/6→5→7/8。原613旧回归与CELM已有有限证据保留；每切片独立正逆patch、BASE/TREE/SHA及实测数据。不要以弱颜色变化或理论耗时冒充画风明显改善，不因额度凑量。
