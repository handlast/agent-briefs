# 18:20 三源：真实非主立面的层次与类型

1. Fuzhang Wu, Dong-Ming Yan, Weiming Dong, Xiaopeng Zhang, Peter Wonka (2014), *Inverse Procedural Modeling of Facade Layouts*, ACM TOG 33(4), article 121. DOI [10.1145/2601097.2601162](https://doi.org/10.1145/2601097.2601162), [作者稿](https://peterwonka.net/Publications/pdfs/2014.SG.Wu.InverseFacadeModeling.pdf#page=1), [ASU记录](https://asu.elsevierpure.com/en/publications/inverse-procedural-modeling-of-facade-layouts/)。使用分割层次与描述长度评价可复用布局，近似动态规划生成语法；本项目只借结构/角色分组和少量可读参数，不引入逆求解大系统。作者PDF检索摘要可见，直接全文打开失败，不能宣称逐节读完。
2. Julien Weissenberg, Hayko Riemenschneider, Mukta Prasad, Luc Van Gool (2013), *Is There a Procedural Logic to Architecture?*, CVPR 185–192, DOI [10.1109/CVPR.2013.31](https://doi.org/10.1109/CVPR.2013.31), [作者页面](https://research.hayko.at/paper/cvpr2013_weissenberg_logic/), [CVF全文检索](https://openaccess.thecvf.com/content_cvpr_2013/papers/Weissenberg_Is_There_a_2013_CVPR_paper.pdf#page=1)。两种建筑风格的立面布局解析与规则共享；层次化变体、结构距离的概念有益，不能把真实城市统计或论文毫秒结果当作项目数据。
3. Ignacio Martín, Gustavo Patow (2019), *Ruleset-rewriting for procedural modeling of buildings*, Computers & Graphics 84:93–102, DOI [10.1016/j.cag.2019.08.003](https://doi.org/10.1016/j.cag.2019.08.003), [University of Girona](https://recerca.udg.edu/en/publications/ruleset-rewriting-for-procedural-modeling-of-buildings/), [出版社](https://www.sciencedirect.com/science/article/pii/S0097849319301311)。以规则图替换表达风格迁移和非局部变化，明确局部替换可能产生几何重叠。这里只借有限替换合约和冲突验收，不直接引入完整图改写。机构摘要和出版社检索段落，未获完整全文。

三 DOI/题名与已有研究去重，#234–236。结合实际公开 art commit 60b086bf24ee2de539083231789032951184d3bb tree9c7ac29492ce8518ccd5242b0c2521561c07c578，Node24真实 planDistrict→generateBuilding：seed11/17/23*30=90栋，真实上层背面 win/solid 槽1338个；全数符合 (b+f)%2 固定奇偶，6种实际楼型全部如下：

| 楼型 | 栋 | 槽 | 实墙 | 违反棋盘格 | 后立面窗框/竖梃件 |
|---|---:|---:|---:|---:|---:|
| department |9|102|51|0|0|
| curtain_wall |13|328|166|0|0|
| office |25|496|251|0|0|
| shopfront |17|94|47|0|0|
| mansion |18|294|146|0|0|
| house |8|24|12|0|0|

实际 grammar.mjs 561 的固定判定短路到 solid；余者生成真实 recess glazing，非主立面没有 sill/head/mullion，代码中注释“小窗”实际上没有单独缩小所选窗宽。无室内用途事实，不虚构实际房间。652只主面格栅，650只主面入口，648亮窗组，651主面异宽，互不重领。654受约束的后立面角色/开窗布局，655仅已有非主面窗的可选真实饰边/深度；不得改变权威几何或假称可通行洞口。两项可按独立候选开发，联合时同一自然生成入口。628原风格桥增补有界规则证据、等待实际统一候选；590原标签返工继续，一手来源绑定真实生成节点比反向字符串拼接更可信，不另派。未公开的 HOUSE-ART-2/MANUAL-PART-1 不作Helium依赖。源固定旧公共候选，不以代码不可读的私有增量作为交付前提。
