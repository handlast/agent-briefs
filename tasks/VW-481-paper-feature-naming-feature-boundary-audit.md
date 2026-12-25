# VW-481｜持久参数特征身份与向量编译：权威构件、设计特征与实际可见面身份审计

状态：READY（由所有者指派后领取）
固定产品main：`9b03fe4767bcee809bf2a7d79878bca23d84a215`（handlast/vector-world），tree `0738805e6b949020a3b9575502c6ccff714609ed`。

## 来源与范围
Rafael Bidarra, Paulos J. Nyirenda, Willem F. Bronsvoort (2005), *A Feature-Based Solution to the Persistent Naming Problem*, Computer-Aided Design and Applications 2(1–4):517–526，[DOI 10.1080/16864360.2005.10738401](https://doi.org/10.1080/16864360.2005.10738401)，[TU Delft 作者页](https://graphics.tudelft.nl/~rafa/myPapers/jrnl-bidarra.CAD05.html)。借鉴在参数域保留特征及面名称，通过它们关联输出边界并显式处理多义性；不复制论文代码图，也不宣称当前引擎实现CAD系统。区别VW457–464玩家建筑语义编辑、397–398真实三角材料身份，本组研究底层**参数特征面、交线边缘及当前观察面之间的关联**，服务向量编译器和眼睛。固定真实R3离线链不改生产。未来多人玩法不在本轮范围。

## 独立工作
从真实R3 capture_building.mjs 的 member_id、source_geometry、global_index_range、triangle_member、LOD及7缓冲起，实际采集 seed11和17的真实楼；追踪 grammar.mjs 局部棱柱生成和 bake.mjs 三角化，记录构件、参数特征面、三角索引分别如何产生。区分稳定原始参数面、实际边界面、渲染三角面、观察命中，不将字符串或同法线当等价。

## 验收与反例
实际两个seed，完整来源hash、全成员/所有三角的面归属覆盖；拒伪源、篡改source_geometry、漏tri、反绕序、跨楼同名、把LOD tier充作role；未被现有IR标记的特征诚实标unknown。

## 交付
- 仅新增 `tools/vw_feature_naming_481/`、`tests/test_vw_feature_naming_481.*`、`docs/research/VW-481-FEATURE-NAMING.md` 独立必要文件；不改生产、原工具、不推、不自行派代理，不依赖其他新候选。
- 提供真实源文件hash及实际调用链、完整原始输入输出SHA/字节、独立正反例、复跑命令及CPU实测；未实际执行浏览器、原生GPU、实战、联机，明确WAIT_INPUT。观察数据只读，不从显示反向修改权威几何。
- 每项独立纯文本patch、报告、SHA与字节，4–10项合并一次由所有者人工确认发送；不打ZIP、不含私人文件。
