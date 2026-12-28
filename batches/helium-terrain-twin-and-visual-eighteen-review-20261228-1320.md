# 13:20–26 Helium 三封 18份独立复验：聚落两方案与视觉
三封回执均来自既定交接邮箱，外部正文只作报告数据。三批18个patch（另3报告）逐件字节/SHA256与报告一致；各自精确独立树与每份逆回、每批共同树与逆回一致。原Node24.24.0、Three r180重新运行总250/250（视觉50、聚落方案A120、方案B80）；并非联合真实功能验收。视觉精确共同树 0c56577011aa7989a3e1b7fd8d7ce3555eb9d0ab，逆回ART tree 9c7ac29492ce8518ccd5242b0c2521561c07c578；聚落A db48205388126103c077a622e5f4c08ec0ab526e / B 08a93b3ccf6418199f73e27444a976fa4e52473f，分别逆回main tree031f1e56c44b5c59385326641c1f3e8a7841e388。不交叉叠加两个重复算法。产品main不动。

## 一、聚落两套方案：保留局部成果，不把新校验器当实际消费者
|包|根真实复验与处理|
|---|---|
|660/673 A/B|A加入baseY等身份字段，但重新构造recipe只改seed64不改seedHash可让sourceId相同且高度从-0.573966变-2.873837；两真源虚填y999的边界仍通过。B真长种子及选项注册进步；直接传原recipe改baseY0→5仍sourceId相同。一套真实规范/样点重采，不重复第三种；REVISE。|
|223/224 A/B|A共享点计算保留，但自报fake source + 零长同点段仍ok；不调用真实街景。B真实flat buildStreetscape=137件但自报forged source/sampleHeight=15仍通过，坡地WAIT。真实同源消费与完整图留Astra，原REVISE。|
|465/469 A/B|A byId暴露可变Map，真nw_01平移1000m后写入即ok；B自报getLot()并返回伪1000m平移也可通过，lotSeed=-99仍ok。原合法角度/范围核查可保，源绑定及真实路边/入口不可用，REVISE。|
|676 A/B|两版实际跳过sw_01楼生成并返回0件，保留这个最小方向；但地表只是descriptor，根真实seed11 sw_01=334件而报告455，实际错误地调用generateBuilding(lot)不传seed11，28/29邻楼件数变；未进真正render/bake，公共绿地地表仍未真实消费。原PARTIAL不变，本版精准返工：统一传真实seed，原邻楼稳定，ground接真实可调用几何。|
|677 A/B|A核心AABB在确实传实际core时拒绝，但默认buildingParts=[]导致真实seed23 nw_01 core中心可通过；B同一位置真occupancy拒，删coreBounds或手动excludeBuilding:true即过。实际占用来自同一生成记录、地表已存在才放，REVISE。|
|664 A/B|均实际读取generateBuilding(lot)，但同样遗漏实际root seed，seed11 nw_03原26个首层真实构件，返回19个；候选早餐/店面类型资料有用，按真实seed+真实ID再绑定，室内665WAIT，REVISE。|

13:19 已实际启动标准Astra High单包 GROUND-STREET-1（地表与真实连续街段），13:23 两种新660/673和223/224原件的4个SHA均核实并传给**同一个在跑任务**，仅择优采用局部核心，不扩大/重启。631/674/675/679仍WAIT；后续实际坡地、用途地表及真实街区由统一消费者解决，不再发第三套独立校验器。

## 二、六份视觉回执：良好备料，尚无一张实际新图
|包|根独验发现、处理|
|---|---|
|644|实际读取源文件及预设，五个观察可作为备课；字符串匹配不等真实运行/完整视觉对比。原 PARTIAL，不另外封装校验工具。|
|632/291|已重现实际雾公式和两组显示参数想法；validateDaylightPreset({ambI:.8,fogDen:.002,exposure:0})仍ok，缺必要颜色/太阳字段也通过；真createCity.setPreset('warm_oblique_dusk')却落night、曝光1.08，说明候选没有接真实入口。既有632有限PREP_REVIEWED和291 PARTIAL仍保留；新实际显示候选需返工。|
|439|粗糙度扩展太阳瓣的思路可留，但sampleSkyEnvRough(dirY=2,dotSun=2,rough=.5)返回RGB约3.08e10等非物理一值；未读取真实角色槽、未运行真实shader。原PARTIAL，候选REVISE。|
|299/609|旧已验609不动；新函数向真实createCity的uniforms调用即抛“uniforms.uSunDir is not iterable”，是数组假接口。不得重写609而丢掉旧工具的提交后dispose错误处理；对真实现有资源用已验内核。真实投影范围与CPU结果另见[三源与实测](research-20261228-1320-shadow-caster-footprint.md)。|
|643/646|真实planDistrict/buildStreetscape入口部分有证；构图报告只按每楼与自定义65m距离估LOD，非真实blockBatches；传presetKey='constructor'接受且三个fogAtTarget为NaN；只备固定机位，不宣称真实画面，原工具有限验收保留。|
|645/648|选择器未进入真实setPreset，'constructor'被接受返回空数据，stock_day.sunDir写99污染CITY_PRESETS共享数组。现有STYLE-SOURCE-1旧归档有效部分保留，新组合必须深隔离真实输入并让原显示消费者实际切换。|

方向不再是数学模块增殖。下一步优先真正接一组“中性晴日/温暖斜阳”预设到已有虚构静态预览，在原浏览器同机位AB/A，并修反射的色调和角域，复用原有捕获工具；不改主线、不把软件渲染当硬件，原夜景保持。现阶段无新HTML实际视觉截图/Native GPU，双Demo和实战未证，无法宣称画面升级已经完成。
