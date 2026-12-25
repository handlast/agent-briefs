# VW-485｜持久参数特征身份与向量编译：参数面边界拆分合并后的来源与覆盖追溯

状态：READY（由所有者指派后领取）
固定产品main：`9b03fe4767bcee809bf2a7d79878bca23d84a215`（handlast/vector-world），tree `0738805e6b949020a3b9575502c6ccff714609ed`。

## 来源与范围
Rafael Bidarra, Paulos J. Nyirenda, Willem F. Bronsvoort (2005), *A Feature-Based Solution to the Persistent Naming Problem*, Computer-Aided Design and Applications 2(1–4):517–526，[DOI 10.1080/16864360.2005.10738401](https://doi.org/10.1080/16864360.2005.10738401)，[TU Delft 作者页](https://graphics.tudelft.nl/~rafa/myPapers/jrnl-bidarra.CAD05.html)。借鉴在参数域保留特征及面名称，通过它们关联输出边界并显式处理多义性；不复制论文代码图，也不宣称当前引擎实现CAD系统。区别VW457–464玩家建筑语义编辑、397–398真实三角材料身份，本组研究底层**参数特征面、交线边缘及当前观察面之间的关联**，服务向量编译器和眼睛。固定真实R3离线链不改生产。未来多人玩法不在本轮范围。

## 独立工作
为真实构件表面的派生显示面建立一对多/多对一来源关系，适用轮廓修改、细节分片或合并的游戏几何；保留已不存在的旧引用及原因而非复用其ID。用真实R3多LOD数组和受控离线候选表示分片，严格限定同一局部面/属性完整。

## 验收与反例
独立检查投影并集覆盖、正面积重叠、缺片和跨面/跨构件混合；验证同面分片和合并可追溯、删面不冒充保留、替换材质及错版本拒；未实现权威几何重算不可标生产可用。

## 交付
- 仅新增 `tools/vw_feature_naming_485/`、`tests/test_vw_feature_naming_485.*`、`docs/research/VW-485-FEATURE-NAMING.md` 独立必要文件；不改生产、原工具、不推、不自行派代理，不依赖其他新候选。
- 提供真实源文件hash及实际调用链、完整原始输入输出SHA/字节、独立正反例、复跑命令及CPU实测；未实际执行浏览器、原生GPU、实战、联机，明确WAIT_INPUT。观察数据只读，不从显示反向修改权威几何。
- 每项独立纯文本patch、报告、SHA与字节，4–10项合并一次由所有者人工确认发送；不打ZIP、不含私人文件。
