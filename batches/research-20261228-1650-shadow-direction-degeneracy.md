# 16:50 三份原始工程资料｜正上方光照使实际街景阴影图完全为空

本轮只针对向量世界虚构普通建筑的静态展示，复用 VW-299/306/609 与 LOOKDEV-1，不迁移渲染架构、不新开工具或编号、不碰生产。

## 三份原始资料（Three.js r180，工程源码，无论文 DOI）
- #366 [WebGLShadowMap.js](https://raw.githubusercontent.com/mrdoob/three.js/r180/src/renderers/webgl/WebGLShadowMap.js)：按真实光影资源、投影视锥与更新条件生产影图，保留当前渲染目标。对于本项目有用的是资源和投影更新合同，不是直接改成 Three 的另一套影图。
- #367 [LightShadow.js](https://raw.githubusercontent.com/mrdoob/three.js/r180/src/lights/LightShadow.js)：光视角矩阵、归一化深度偏移与沿法向的世界空间偏移分别负责不同问题；变更影图尺寸与相机范围后，要同步其真实查询空间。现有六点比较仍可保留。
- #368 [Matrix4.js 的 lookAt](https://raw.githubusercontent.com/mrdoob/three.js/r180/src/math/Matrix4.js)：对视线与参考上方向共线、眼与目标同点作专门的退化保护。借鉴非退化坐标基原则，不照搬源码，不让光方向随意偏转。

## 精确源码与已复跑的反例
产品 main c24d267347167d932f0bc8b84139ff7ddfd53852，Node24、Three r180。本轮无产品改动。原 [finish/volumes.mjs](https://github.com/handlast/vector-world/blob/c24d267347167d932f0bc8b84139ff7ddfd53852/web/tw-buildings/finish/volumes.mjs#L21-L50) 建横向坐标基时用固定世界上方向与归一化光方向叉积；正上方二者共线，U、V 同时零。来自真实生成器的建筑体量影图，不是合成数据。
`planDistrict(seed,30) -> generateBuilding(lot,seed) -> b.occluders -> bakeDistrictSunDepth(boxes,dir,256)`；直接读取实际 Float32Array：

| seed | 真实盒 | 原 day 非零像素 | 正上方 [0,1,0] | 近正上方 [1e-7,1,0] |
|---|---:|---:|---:|---:|
| 11 | 69 | 29437 | 0 | 27607 |
| 23 | 72 | 30459 | 0 | 27737 |
| 47 | 71 | 29462 | 0 | 27911 |

三组正上方返回尺寸仍是 256×256 且所有数值均有限，但 U/V 都为 [0,0,0]，texelWorld 0.0015625m（正常 day 0.53928–0.54085m，近正上方 0.41328125m），全部深度值 0。仅检测数组大小、有限数和 hash 的测试无法识别。原有三个昼夜方向都不正上方；**这是未来光照时间/自由编辑参数的真实 CPU 边界，而非声称现有白天屏幕全无影子**。

复跑（仓根、原工具的 Three loader）： 
```js
import {planDistrict} from './web/tw-buildings/city/district.mjs';
import {generateBuilding} from './web/tw-buildings/city/grammar.mjs';
import {bakeDistrictSunDepth} from './web/tw-buildings/city/volumes.mjs';
import {CITY_PRESETS} from './web/tw-buildings/city/light.mjs';
for (const seed of [11,23,47]) {
  const boxes=planDistrict(seed,30).lots.flatMap(l=>generateBuilding(l,seed).occluders);
  for (const dir of [CITY_PRESETS.day.sunDir,[0,1,0],[1e-7,1,0]]) {
    const b=bakeDistrictSunDepth(boxes,dir,256);
    console.log(seed,dir,b.U.toArray(),b.V.toArray(),b.texelWorld,
      b.tex.image.data.reduce((n,d)=>n+(d>0),0));
    b.tex.dispose();
  }
}
```

## 原任务补验收，不扩工具
1. 299：现有共享光影坐标基必须是有效正交三维坐标系，光方向仍为输入光方向；非有限/零光向量明确拒绝且不改变上一有效状态；正常预设保持回归。方向共线采用稳定的非共线参考方向，近退化的选择应确定，不能通过拨动真实光方向掩盖。原门廊/细构件真实投影要求保留。
2. 306：正例包括三个真实 seed 的正上方、近正上方及普通昼暮；独立观察实际深度覆盖、投影范围、正常方向 A/B/A。反例包括零向量、非有限向量、尺度/投影不一致；不能以非零样点代替正确阴影，尤其检验边界和与图中的真实遮挡一致性。原 WebGL2 屏幕与 GPU 边界保持 WAIT。
3. 609/LOOKDEV 只读复用，检查失败时旧纹理及光方向复原；不能引入第二套阴影工具或只改变显示标签。源码线索足以精确定位，CPU 实跑已复现，修复未实施。
