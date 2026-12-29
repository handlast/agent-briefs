# 10:20｜同色材质真光照响应与饰面独立输入
沿 10:00 材质优先专项 M-A/M-GATE 与 Neon CREATIVE-MATERIAL-REALISM-1 已保留联合消费者；只增验收事实，不重复领取、不新增工具或 VW 号。仅虚构普通建造。既有 #358/#361/#360 涂层/Filament/材质变体仍是有效参考，非新来源重复计数。
## 三个补充一手来源
- #453 [Three.js MeshStandardMaterial 官方文档](https://threejs.org/docs/pages/MeshStandardMaterial.html)：底材色、金属度、粗糙度与法线等分别输入，真实环境光照仍需要适当环境采样。已有 creativeGlass 就是这一类材质，不能把全城自研 ShaderMaterial 的响应等同于标准材质。参考其输入分离，不强换引擎或整套着色器。
- #454 [Blender 5.2 LTS Principled BSDF 官方手册](https://docs.blender.org/manual/en/latest/render/shader_nodes/shader/principled.html)：基材颜色、金属/非金属、粗糙度及附加涂层各有不同职责；透明材质透过与反射不是统一的透明度。借鉴玩家选材后选饰面的分层，非移植 Blender 或让全部墙变清漆。
- #455 [ASWF OpenPBR Surface 原始规范，Base Substrate / Coat](https://academysoftwarefoundation.github.io/OpenPBR/index.html)：表面可见的裸金属与不透明涂漆区域需区分，独立基材与饰层；材料层的混合/覆盖应和物体真实几何区别。普通不透明漆不等于透明 coat，只有确实实现的子集标支持，现行经验反光不称 OpenPBR 合规。
## 真实创作 HTML 实测，不是参数表
固定 tree 13c53c12c42becc8a759a51393c0c955a0031da3，归档 0df4e59be6bc8f7cd8055614820430793e796c15，HTML SHA256 89bd4af92e59a7df41f7fd6369ccc67be7edaa6cc388de529812cfee91654fb0；Chromium SwiftShader 软件 WebGL2。六个独立真 ManualPartTransactionPort 记录，wood/tile/concrete/metal/paint/glass，全部同源色 #888888、2×1.6×.12m 实体，实际 bakeCreativeParts，position/normal/index 6/6等值（语义仍不同）；正交相机及28,000完全位于正面内部的像素。诊断改动仅独立 shader clone：去底色纹理和微法线改变（s.alb=.30，N=Ng），另一 clone 输出着色器当前 rough/spec/metal。A=(0,0,1)灯方向、B=(.866,0,.5)、再渲染A，实际旗标 uFa/uFb 全开；原 app 未写。glass 正常路径是独立透明 MeshStandardMaterial、诊断仅展示同角色 CITY_FS 对应不透明分支，不能混同。此为隔离六板同场光照诊断，不是当前正式街景改材、UI/生产或独立完整重建 A2。
|角色|真实像素变化 (>2/255, 共28000)|真实平均最大通道差|同底色无微法线诊断变化|内部诊断RGB(粗糙/高光/金属×255)|
|---|---:|---:|---:|---|
|wood|5260|1.85|3094|163/14/0|
|tile|17098|2.46|20093|158/20/0|
|concrete|0|0.81|0|219/10/0|
|metal|28000|10.74|28000|92/87/158|
|paint|1590|1.85|682|166/13/0|
|glass|28000|69.00|28000（非实际透明分支）|23/61/15（同左）|
实际A/B/A 6/6回到精确像素，GL0/页面异常0/外联0；所有原板记录与revision未改。相同底色、去微法线诊断下，metal-concrete平均最大差32.85（0–255），wood-paint仅0.98。说明现有材质已有部分不同光照响应而不是全为纯色；不把低差异本身说成缺陷，尤其粗糙水泥可以对这组灯位几乎无高光；不将单次灯位差当材质物理真实性。
实际 UI 5个材料按钮而没有 paint；手动源API接受独立 paint 角色，当前 opaque shader paint 是固定粗糙/高光的整物角色，并非在原木/水泥/金属上编辑饰面。独立金属真实 board.create 加 finishId、roughness、metalness、coat 各次均 UNKNOWN_FIELD，原revision/head/record完整未变。**真正缺的是不替换基材或构法的受控表面选择与实际着色消费**（不是要求允许任意无验证字段）。当前代码也不能把道路paint全局改成墙漆。原有15:20/15:50和621离线证据不重复。
## 原任务精准验收增量（6切片，不重领）
1. 431：正确保留当前真语义及原低频材质差异，分开结构缝/表面微纹，真同色控制+正常输出，亮/哑饰面可沿真实字段分别定义；不强制视觉差别等阈。
2. 434：按本实际六角色原灯位与B灯位、真实日/暮/多角度复跑，证明参数实际进入当前消费者，保留灯关闭/非有限/错误角色反例；真实透明玻璃单列，不冒充CITY_FS透射。
3. 621、671：涂层和基材独立但共享真实源身份，默认未选不变。木上漆、金属涂漆、水泥抹面等若可表达，用显式饰面而非换role，原材料形态、真缝、洞口、厚度和道路标线不改；无实际接口明确WAIT，不能靠多一层同面盒或只有名字。
4. 659：兼容旧保存记录；合法有限饰面编辑与厚度/颜色分开，未知/越界拒绝且原记录、revision、undo链不变，不直接放开未验证字段。
5. 464：同源切换外观后恢复A，验证真实几何三缓冲、源/子件ID和选择，已放件移动/旋转/尺寸/保存恢复复用真实共享事务；独立A1/B/A2和真实回归依照10:00门禁。
6. 424/425/504 原共同验收：正常实际街景+同色对照板近中远，明暗和掠射下看材质区别；报告颜色/光照/微纹控制、透明和不透明区别、真实前后资源及证据，禁止仅材质表或诊断RGB当视觉成功。软WebGL与硬件/真手机/生产分列。
本次无新代码补丁、无新模型启动及 main 改动。附独立复跑 probe 与 JSON，保留现有任务状态/优先级和认领。不扩大到新材质种类；普通真实材质联合候选归 Neon，Helium只做实际独立前置或定向测试。
