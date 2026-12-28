# 01:50 三源｜让真实创作街区的树不再像四个绿球
只做虚构普通建造/艺术显示。与 12月28日13:50 植被实际放置（#348–350）区分：本次不重新撒树、不做公园、不改道路地块；只解决现有16株的轮廓、柔和光感与克制动感。最新影格候选仍 REVISE；真实产物见 [01:42独验](creative-style-1-independent-20261229-0140.md)，不因美术将主线先合。
## #402 Alexander Kharlamov, Iain Cantlay, Yury Stepanenko (2007)
*Next-Generation SpeedTree Rendering*, GPU Gems 3, ch.4，[NVIDIA作者原文](https://developer.nvidia.com/gpugems/gpugems3/part-i-geometry/chapter-4-next-generation-speedtree-rendering)。§4.2/4.4/4.6区分树皮内表面纹理和真实可见轮廓、背光叶片与远景细节淡出、抗锯齿过渡。为现有粗树干及冠簇优先小尺度几何变化，再评估亮度、远处闪烁；不移植旧 DX10 geometry shader、SpeedTree资产或性能数字。
## #403 Tiago Sousa, Crytek (2007)
*Vegetation Procedural Animation and Shading in Crysis*, GPU Gems 3, ch.16，[开发者原文](https://developer.nvidia.com/gpugems/gpugems3/part-iii-rendering/chapter-16-vegetation-procedural-animation-and-shading-crysis)。§16.1把植被整体和局部枝叶摆动分开、每株参数独立、风向在世界坐标中一致。本项目仅采用创作街景的显示衍生轻微摆动，非物理、非现实应用；不复用其它玩法或原代码。
## #404 Victor Karp (2025-01-28，更新2025-05-26)
*Shader based foliage wind in Godot 4*, [独立开发者技术原文](https://victorkarp.com/godot-foliage-wind/)。树根/枝基约束与枝端轻动、世界坐标方向及位置相关非同步相位。参考原则自行实现，不移植Godot代码/素材；用真实 ShaderMaterial 和固定时间采集来核实。前两项为开发者技术书章节，第三为一手博客，均非新同行评议论文，未找到对应 DOI 不编造。
## 真源、真实浏览器对照
精确独立候选树 f83c2e6cec32bd2d48730b8c4691e78e05582627，Node24.24、vendored Three r180。实际 createPreviewCity(seed,count=6,art) 三seed 11/17/23 × stock/terrace。此处不为重复13:50摆放而派单，新增树形结构/实例身份/软件WebGL时间对照。
- 6/6 均16株、64冠簇、每株4冠簇；每株4簇同色，全街仅3种冠色，冠簇各轴scale比例仅1类。每株有粗树干加2条盒型枝条。16个树干和64冠簇记录均缺显式ID（有按顺序的格栅ID）；当前不要求权威树物理。格栅中心与树干锚点全部一致，最近邻13.7m；影格同seed位置hash改变是已知643地块映射返工，别增派布局。
- 真实冠簇80三角×64=5120实例三角、共享position/normal与实例数据8832 B；树干576实例三角。为当前少量树做比较后再决定性能优化，不把逻辑几何字节当GPU耗时。
- 真实离线 HTML Chromium SwiftShader 1120×740，street机位选影格，测试中仅让实际 city-tree-canopies 和 city-inst-treeTrunks 可见（隔离诊断，不是正常画面），uTime 0→2→10→0，RGBA SHA256 四次相同 2d635e9f6d69b82c9a7a448832a74fc3e973705e9ac18652630f0a4b0c0d1dca，28082个像素与背景角点不同，GL 0，0页面错误/外联。实际 canopy 顶点噪声使用坐标而非时间，固定树冠当前确实无风动。审美可选风动，不是把静止判作bug。
- 树干锚与已有街景角色必须保持；预览几何不要改权威记录、玩家自由布局；静态阴影与显示动感分列，若动态影子与叶片不同步须标示限制，299/306原工作不重复。
## 仅6个验收增量（现有编号，不重复领取）
1. **P2 VW-328（由P3提升，仅有合格原件才领）**：真实树干轮廓、枝条和冠簇不能只改色；复用旧向外绕序网格但先解决历史枝环空隙/退化与叶片来源；用现有16株的其中3种可复现形态在原预览验证根锚、冠幅/比例、近远显示；不增加固定楼/树种特例，不上复杂生长模拟。缺旧原件 WAIT_INPUT。
2. **P2 VW-329（由P3提升）**：同树的格栅/主干/叶簇稳定来源ID，保留按种子的变体但不随其他实例增删重新随机；补已有缓存键/容量/撤销边界。如新形态尚未验，仅用原真实16株源确认身份和预算；不新造枝图或改位，不冒称玩家种树已接入。
3. **P1 VW-643 /645**（在途则只附验收）：同机位展示原冠与合理轻微大小、轮廓、叶片深浅差别；街景中选单个真实树/组而非全场染色。分离形态与调性，全seed颜色限制不束缚玩家。643已有位移反例先修；不从本次试验重复领。
4. **P2 VW-432**（手动前置）：用当前CANOPY_FS高频法线/冠色近中远实际渲染作一项可选细节衰减试验，测同机位像素/连续移动闪烁、实际资源和能力，保持默认旧帧；不重新发已有城市UV/法线任务。背光只当艺术衍生近似，不冒充树冠透光物理。
5. **P1 VW-563/565/582**（共享资源任务附验收，606在途）：可选风动从固定时间与显式强度驱动，基部不漂，世界风向不随树旋转颠倒，independent seed相位但相邻风一致；A1 time=0, B time=2, A2独立 time=0；源/实例buffer不漂，无每帧重建或资源泄露。风动不修改真实源；如果现有几何无法支持同源根基，WAIT而非假完工。禁与正在修的风格清理入口并行改相同文件。
6. **P0 VW-424/425/464** 共同独立门禁：实际同一源/固定时间、近远与风速/关闭状态，拒负/NaN/Inf、伪源/错误身份、错误归属、未更新可见画面却报通过。原版像素/上一有效状态可恢复；不重复造眼睛。每独立代码包8正12独立代表反，联合6正8反及所有历史反例、精确正逆树、实际显示证据；没有软件WebGL/原生GPU/真机分别WAIT。
不和677公园/新地表程序化已领取工作重合；323/324/325/326/327/330留P3只读历史，不把一整组都抬升。此次只提升328/329：真实当前画面与低成本实例入口存在，优先级P2不代表验收通过，也不自动授权领取。主线、原状态和其他优先级不变。
## 实际 Node 原始结果
```jsonl
{"seed":11,"art":"stock","trees":16,"canopies":64,"clustersPerTree":[4],"samePerTreeColor":true,"colors":3,"scales":1,"missingTreeId":16,"missingCanopyId":64,"grateTreeExact":true,"minGap":13.7,"canopyVertexPerInstance":240,"canopyTriTotal":5120,"canopyBytes":8832,"trunkBoxes":3,"trunkTriTotal":576,"trunkSource":"0bc28173d8abcf334a283a34a4ce37909ff0ac77c7082df4e4416ad39e2ac68b","canopySource":"6064b39973a7c2d36a4df7282517a5c0a4ccd29800c48469a41e518e8cfd1691","grateSource":"57066ce542e6c441993194df52a48e7a01f70c0ec78185fba6bc8df5dea98bea"}
{"seed":11,"art":"terrace","trees":16,"canopies":64,"clustersPerTree":[4],"samePerTreeColor":true,"colors":3,"scales":1,"missingTreeId":16,"missingCanopyId":64,"grateTreeExact":true,"minGap":13.7,"canopyVertexPerInstance":240,"canopyTriTotal":5120,"canopyBytes":8832,"trunkBoxes":3,"trunkTriTotal":576,"trunkSource":"6c1c6b7f14975f2e63e0fb504f0ca1219868d9c2bb326d0bc766eb1a97fc8d69","canopySource":"eae1a1209508b967f174404f8414635a41a0ddb80b45ec48373e0408641a2253","grateSource":"27898b88af4fa60b5f822d0a01c7de1fd92e0cc7528a67021185f470aaab5c78"}
{"seed":17,"art":"stock","trees":16,"canopies":64,"clustersPerTree":[4],"samePerTreeColor":true,"colors":3,"scales":1,"missingTreeId":16,"missingCanopyId":64,"grateTreeExact":true,"minGap":13.7,"canopyVertexPerInstance":240,"canopyTriTotal":5120,"canopyBytes":8832,"trunkBoxes":3,"trunkTriTotal":576,"trunkSource":"4c229959457bdaeb1f99c07d5d47e63c9d106e1d29b856bf91d50869bca0d521","canopySource":"3d073b3ccf1d645be27a99ccb994163eb26639c01e71617df7cb2bb4dc08f7b8","grateSource":"57066ce542e6c441993194df52a48e7a01f70c0ec78185fba6bc8df5dea98bea"}
{"seed":17,"art":"terrace","trees":16,"canopies":64,"clustersPerTree":[4],"samePerTreeColor":true,"colors":3,"scales":1,"missingTreeId":16,"missingCanopyId":64,"grateTreeExact":true,"minGap":13.7,"canopyVertexPerInstance":240,"canopyTriTotal":5120,"canopyBytes":8832,"trunkBoxes":3,"trunkTriTotal":576,"trunkSource":"e0760b3893958bf0d13ada8573ecabe3dba61c49622df615af216f1b59723a66","canopySource":"356c71012c78e0eb49931942cc106d8aff8420949f1ca36543cec4e90f3501d4","grateSource":"790964cb3811c84ddcb6a8e74efdeeab1968e377b91fc4be66acd2cb0b0898fa"}
{"seed":23,"art":"stock","trees":16,"canopies":64,"clustersPerTree":[4],"samePerTreeColor":true,"colors":3,"scales":1,"missingTreeId":16,"missingCanopyId":64,"grateTreeExact":true,"minGap":13.7,"canopyVertexPerInstance":240,"canopyTriTotal":5120,"canopyBytes":8832,"trunkBoxes":3,"trunkTriTotal":576,"trunkSource":"cec5bb2eaebf143f179dcee1f6e3476e2fe76835fe0a45da56885d3d7e3dc03a","canopySource":"03df846c81fc82e28054c2a6b96122587e66653a71340f8716dcbb2eb66e1b17","grateSource":"57066ce542e6c441993194df52a48e7a01f70c0ec78185fba6bc8df5dea98bea"}
{"seed":23,"art":"terrace","trees":16,"canopies":64,"clustersPerTree":[4],"samePerTreeColor":true,"colors":3,"scales":1,"missingTreeId":16,"missingCanopyId":64,"grateTreeExact":true,"minGap":13.7,"canopyVertexPerInstance":240,"canopyTriTotal":5120,"canopyBytes":8832,"trunkBoxes":3,"trunkTriTotal":576,"trunkSource":"c8a5a5e8c3d5e08e190e790c1dcb0980a702410d7bb7f22a164dc8f1560df866","canopySource":"1cbdc09e08bf651e8e658f9890b93c9388acdacd0e33f95016d42e5e60efe0d3","grateSource":"516105381bccd8c0f3d5459fcbc0cdd472b290dcded3ecbf6d9204b50c2a4c2f"}
```
复跑：把下段保存为tree-probe.mjs；在精确候选根，用已有Three加载器运行 `node --experimental-loader ./tools/vw138_three_loader.mjs /path/to/tree-probe.mjs "$PWD"`。
```js
import {pathToFileURL} from 'node:url';
import {createHash} from 'node:crypto';
const root=process.argv[2];
const {createPreviewCity}=await import(pathToFileURL(root+'/web/tw-buildings/city/render.mjs'));
const {parseOff}=await import(pathToFileURL(root+'/web/tw-buildings/city/flags.mjs'));
const {PROP_TEMPLATES}=await import(pathToFileURL(root+'/web/tw-buildings/city/bake.mjs'));
const hash=v=>createHash('sha256').update(JSON.stringify(v)).digest('hex');
for(const seed of [11,17,23])for(const art of ['stock','terrace']){
 const c=createPreviewCity({seed,count:6,art,on:parseOff(''),presetKey:'neutral_clear_day',shadowSize:512});
 try{
  const {trees,treeCanopies:a}=c.street.instances, g=c.group.getObjectByName('city-tree-canopies').geometry;
  const t=c.group.getObjectByName('city-inst-treeTrunks').geometry;
  const unique=x=>new Set(x.map(JSON.stringify)).size;
  const clusters=trees.map((tr,i)=>a.slice(i*4,i*4+4));
  const perTreeColors=clusters.map(c=>unique(c.map(a=>a.color)));
  const v=g.attributes.position.count,tri=v/3;
  const safeBase=trees.map((tr,i)=>({pos:tr.pos,grate:c.street.parts.find(p=>p.id==='street/grate/'+i)?.origin,clusters:clusters[i].length}));
  const minGap=Math.min(...trees.flatMap((a,i)=>trees.slice(i+1).map(b=>Math.hypot(a.pos[0]-b.pos[0],a.pos[2]-b.pos[2]))));
  console.log(JSON.stringify({seed,art,trees:trees.length,canopies:a.length,clustersPerTree:[...new Set(clusters.map(c=>c.length))],samePerTreeColor:perTreeColors.every(x=>x===1),colors:unique(a.map(x=>x.color)),scales:unique(a.map(x=>x.scale)),missingTreeId:trees.filter(t=>!Object.hasOwn(t,'id')).length,missingCanopyId:a.filter(t=>!Object.hasOwn(t,'id')).length,grateTreeExact:safeBase.every(x=>x.grate[0]===x.pos[0]&&x.grate[1]===x.pos[2]),minGap,canopyVertexPerInstance:v,canopyTriTotal:tri*g.instanceCount,canopyBytes:g.attributes.position.array.byteLength+g.attributes.normal.array.byteLength+g.attributes.iA.data.array.byteLength,trunkBoxes:PROP_TEMPLATES.treeTrunk.length,trunkTriTotal:(t.index?.count??t.attributes.position.count)/3*t.instanceCount,trunkSource:hash(trees),canopySource:hash(a),grateSource:hash(safeBase)}))
 }finally{c.dispose()}
}
```
实际浏览器复跑：打开上述精确HTML，点街区-街面/影格；同一相机用测试脚本仅保留两个真实树对象可见，固定场景光源；分别给 `m.city.uniforms.uTime.value` 写0、2、10、0调用 `m.renderer.render(m.platform.parent,m.camera)`、读canvas RGBA hash和非背景像素。完成后恢复可见性；本测试不改产品源码。
