# 第一人称花枝鼠创作 Demo｜根与原生 Sol 独立验收（18:35 北京）

## 实际验证
- 7份独立patch与报告已收齐，七份SHA256/字节逐项匹配。实际产品 main c24d267347167d932f0bc8b84139ff7ddfd53852 / tree 031f1e56c44b5c59385326641c1f3e8a7841e388，真实合装基线 forward.patch → 926cd4e7fc78a058d4e16bbdd77a4cca14620be9，再独立应用七份得到 c847006e7979534215f4935df913f5ae8e8aa362，与交付一致。Node24.24.0 + 仓内 Three r180，145/145实际通过（无跳过，4282.585939ms）。逆回合装树，再逆回产品主树，工作树干净。
- 真 Chromium 软件 WebGL2，原报告命令从 web/ 服务：/research/vw_636/manualPartTransaction.mjs 与 /research/vw_659/manualMaterialThicknessConsumer.mjs 404；另原始 entry_audit.mjs:7 静态 import node:fs 导致浏览器拒绝。改以仓根服务、/web/...路径后404消失但 node:fs 仍拒绝。两次 window.__demo 不存在。**原候选不可启动，非可玩版。**
- 为定位第二层缺陷，根仅在隔离HTTP响应临时把 node:fs 导入改为抛明确信息的不可用替身，以仓根服务。没有修改候选；不是正常启动验收。此时实际浏览器显示10栋建筑及两个爪子，软件画面建筑全部黑色；切第三视角不移动相机，角色不可见；同样的真实浏览器按钮进行了放置/换材/改厚/撤销/导出/加载/seed11→17，真实board revision 0→1→2→3→4，加载后1，selectedId 为null。页面未报错，但出现下述真实语义缺陷，不能据按钮成功语句判定完成。

## 根与 Sol 6.2 High 独立一致结论（纯创作显示）
1. **浏览器启动**（425/联合）：把Node只读文件审计与浏览器可用模块分离；入口路径和离线依赖实测。正例必须从发布的同一命令打开页面，无HTTP、CORS、GL、页面异常；不能用诊断替身宣称通过。
2. **真材质消费**（636/659/624/联合）：demo_app.mjs:72–73 的 MeshLambertMaterial vertexColors 需要标准 color，但实际构件BufferGeometry仅 position normal aCol aUv aSem；Sol 实测改木材aCol/aSem变化、position不变，根实拍仍黑。必须使用可用现有真实材质消费者，或明确验证的有限颜色桥；同一真实构件从concrete切wood实际可见色变，几何ID不变，不能把有限色桥冒充PBR。
3. **角色/视角**（680/681）：demo_app.mjs:362–366 只改avatar mode，camera始终[0,1.05,18]；Sol算默认视角0个身体mesh落入视锥，真实页面同样不可见。第三人称观察需真正控制相机、同一角色姿态、回第一人称爪可见，非仅切布尔。鼠标控制外部 unlock 后仍保留W导致Z17.45→16.9；requestPointerLock异步Promise拒绝立即报REQUESTED且未处理，明确修退出/失焦/拒绝。
4. **真实选择/自由搭建**（633/636/659/657）：自由件真事务内核部分可用（按钮放置、颜色/厚度数据、撤销、seed真重建）；现页面无选择已有已放置件的控制，导入后selectedId=null导致不能编辑既有件。placement固定全球-Z：在yaw π/2，创建点不在实际相机视锥。加载含rat_part_1后新页面ID计数从1重启，正当放置DUPLICATE_INSTANCE_ID。必须真选择、可见目标位置、已有源及唯一ID，不以新账本解决；redo及洞口原WAIT保持。
5. **存档精确性**（612/573/575/659）：真实合法0.4m厚度anchor=min，保存z[-.1,.3]→加载[-.2,.2]，真实位置hash不同；任意合法三角形z=[4,4.25]经验证接受却重构成居中矩形；必须无损保留真实形状和局部端点，不能支持就明确拒绝。warm_daylight存档导入后style标签变化、background/ambient却仍旧1a2538/9ab4d6，真实重建目标d9e8f5/fff3e0。拒绝不受支持形状，保持既有真实可重建范围。
6. **证据真实性**（425/575）：非零伪SHA及echo foobar仍可报native_gpu；source仅有UNKNOWN_KEY注释可被标GUARDED。仅表单格式校验，非可信取证；真实入口而非新门禁。

状态：原7件保留、独立新候选整体 REVISE；真生成几何、事务、配色/厚度数据以及花枝鼠几何有限可保；真实UI启动、画面材质、第三视角、选择、存档及可信证据返工，原生GPU、联机、其他玩法WAIT。Astra正在独立做最小真实联合入口，已补充上述实际启动/材质反例，勿重复启动。Helium沿原号可修独立模块，不造新工具、不改产品main、不重领Astra在途工作。
