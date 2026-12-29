# 2026-12-29 11:50｜木柱真端面与加工组织（M包精确补充，不新领）
本轮从当前试玩树 5dd4c1943d799a302a314c49ae98295d1d745831 的真实 HTML（SHA256 cb7a6867015e1f80d0ed456b094c3b5b12d8f843aeb2ce594f622e5ab99a4bc7）执行独立浏览器诊断，非生产修复。用户已经指出木柱横纹与拖绘；11:07 M/G 本轮仍无新回件，G不重领。

## 一手资料（历史去重未完全证实，不新增统计）
- [Liu, Dong, Hašan & Marschner 2016, Simulating the Structure and Texture of Solid Wood, ACM TOG, DOI 10.1145/2980179.2980255](https://www.cs.cornell.edu/projects/wood/) 统一实体内的生长结构、纹理与纤维方向，比每面独立条纹更适合任意形状、切面、旋转。仅借体积连续/纤维轴思想，不移植复杂完整模型。
- [Larsson et al. 2022, Procedural Texturing of Solid Wood with Knots, ACM TOG 41(4)](https://www.ma-la.com/procedural_knots.html) 作者提供简化shader与完整代码，树干/枝节三维生长标量形成同一木料截面和侧面。文献所报约0.5秒/图并非游戏预算；先小规模近景算法、远景降频，不能照搬成本。
- [Hafidi & Wilkie 2025, From Words to Wood, Computer Graphics Forum, DOI 10.1111/cgf.70066](https://cgg.mff.cuni.cz/publications/from-words-to-wood-text-to-procedurally-generated-wood-materials/) 多特征可控参数（年轮、孔、节、木射线），本项目仅借可控独立工艺参数，非引入另一个生成模型。三篇并不说明Tiny Glade私有实现。

## 真实诊断
ManualPartTransactionPort → bakeCreativeParts → 真实 Three/WebGL2 SwiftShader 384x384 离屏；同一ID、真实0.28×2.4×0.28m柱、木色0x9a6b42，分别默认、明确grainAxis=y、明确y但诊断克隆shader禁solidPattern假粘合缝，使用相同相机采样真实原着色器最终反照率分支（非整街最终灯光）。仓库原代码不改。
- 正面/侧面默认x，垂直相邻通道变化3.644/3.639、水平.255/.255；显式y变为垂直.206/.206、水平3.584/3.584，证实方向修复可独立实现。两组position/normal/aCol/aSem逐值相同，UV实际变化。
- 顶面(法线0,1,0)是垂直纤维端面，但仍编码 solidPattern=true，原轴时垂直.717/水平.046，显式y时水平.543/垂直.039，禁假缝仍水平.445/垂直.025；并非端面年轮。真实六面24顶点UV与角色bit表明该shader没有真正区分锯切端面与顺纹表面。关假缝也不消除规则环纹；不是简单调90°解决所有。
- 所有6面solidPattern=true：同一个实体木柱与粘合板饰纹混为一谈，原着色器.22m假接缝、24周期/m正弦及重复mod节疤，单根实体不应自带粘合板缝。
- 三面各A2像素精确、GL/页面异常/外联均0，实际board未改变，原图仍REVISE；这里只定位问题，未做最终美术/原生GPU。证据JSON含实际六面位置、UV和mode；附复跑py。

## M包验收增量（不重复新工具或认领）
VW-187/393/430：真实局部三轴加工坐标。显式木材自身纤维方向在真实纵面连续；端面以局部法线与纤维轴关系判别，不根据世界轴或角色名字；至少两侧+顶/底、倾斜/旋转、横梁与立柱、尺寸编辑、裁切/开洞不漂移；限制实际可表达几何。原默认x→明确y的上述实证为基线。若现有顶点能力不足用完整同源局部体积坐标的兼容路径，不滥用世界空间UV。
VW-431/434：木材加工面与结构分离，整木无虚构粘合缝，明确真实拼合/胶层构法才有接缝。侧面自然少量不规则纤维、端面同一木料年轮、节疤跨面连续，粗糙度与纤维高光跟随结构，近/中/远和移动相机防闪，保留旧基色/涂层/金属返修。不能把绘制噪声或图片变多当作审美通过。
VW-659/671：工艺选择不得强制关联材料用途，仍维持35/35材质×构法合法组合；真砖/木件身份和几何缝不被显示噪声反写。真实0.28m柱、横梁、薄板、木条与独立拼板的正反例纳入原8正/12反、联合6正/8反，不新增重复门禁；原186测试、历史四失败、实际前后UI回归不减。产品main不动。