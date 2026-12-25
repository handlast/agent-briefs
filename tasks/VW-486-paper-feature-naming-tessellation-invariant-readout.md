# VW-486｜持久参数特征身份与向量编译：三角重排与细分后眼睛读取同一参数面

状态：READY（由所有者指派后领取）
固定产品main：`9b03fe4767bcee809bf2a7d79878bca23d84a215`（handlast/vector-world），tree `0738805e6b949020a3b9575502c6ccff714609ed`。

## 来源与范围
Rafael Bidarra, Paulos J. Nyirenda, Willem F. Bronsvoort (2005), *A Feature-Based Solution to the Persistent Naming Problem*, Computer-Aided Design and Applications 2(1–4):517–526，[DOI 10.1080/16864360.2005.10738401](https://doi.org/10.1080/16864360.2005.10738401)，[TU Delft 作者页](https://graphics.tudelft.nl/~rafa/myPapers/jrnl-bidarra.CAD05.html)。借鉴在参数域保留特征及面名称，通过它们关联输出边界并显式处理多义性；不复制论文代码图，也不宣称当前引擎实现CAD系统。区别VW457–464玩家建筑语义编辑、397–398真实三角材料身份，本组研究底层**参数特征面、交线边缘及当前观察面之间的关联**，服务向量编译器和眼睛。固定真实R3离线链不改生产。未来多人玩法不在本轮范围。

## 独立工作
实际从真实7缓冲和 triangle_member 找到面归属，测试同一合法平面改变对角线、三角排序、分辨率的离线候选；独立校验面域和所有属性仍对应同一参数面，保持当前真实triangle索引作为该次观察事件的瞬时真值，而非跨版本身份。区别VW244–251渲染索引重排，重点观察引用不随重三角化错误迁移。

## 验收与反例
真实两seed屋顶/门窗/墙面采样，核对有几何影响的重三角化、材料缝、删除面、坏索引、真实命中共享边tie等反例；无实际眼睛捕获标WAIT但能验证真实源离线引用。

## 交付
- 仅新增 `tools/vw_feature_naming_486/`、`tests/test_vw_feature_naming_486.*`、`docs/research/VW-486-FEATURE-NAMING.md` 独立必要文件；不改生产、原工具、不推、不自行派代理，不依赖其他新候选。
- 提供真实源文件hash及实际调用链、完整原始输入输出SHA/字节、独立正反例、复跑命令及CPU实测；未实际执行浏览器、原生GPU、实战、联机，明确WAIT_INPUT。观察数据只读，不从显示反向修改权威几何。
- 每项独立纯文本patch、报告、SHA与字节，4–10项合并一次由所有者人工确认发送；不打ZIP、不含私人文件。


## 2026-12-25 独立复验：REVISE
真实face 2→8三角面积一致，但整体平移100m、同sem换色、重复半面并删除另一半均ok，samples_checked=0。须独立覆盖几何、位置/方向/属性及完整面集合，不能只比较面积。
保留原有限内核；本次仅离线，禁止直接合入生产，提供原编号独立文本补丁及真实证据。
