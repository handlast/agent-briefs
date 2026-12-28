# 11:03 两封Helium回件独立核查：长种子、城中村、食店及三系资料
实际6附件共109805字节（3独立patch、2报告、1 JSON），原4个声明SHA及6个字节数全部一致。完整独立patch SHA：660 89bad53d68c5e28949dadcf1a09e333a727ed9b139720a08b4169b696d184f41；663 f254429aaaabdca5ba85bed74fceb8d1025cc65ee304f2ad70135a25a8a26ba4；664 040e08fe6bf490ca708846380ba7df26a41bb0a9451583d46a2a83339e60f3df；JSON 504846c3216a4e0bd367dc3ac0678a27a5e0ee879357d2a94ff58eea66a6b049。原件保留私有回执，公开仓只存自行提炼的审核结果与原任务变更。产品main不改。

## 三个候选实际独验
基线 c24d267347167d932f0bc8b84139ff7ddfd53852/tree031f1e56c44b5c59385326641c1f3e8a7841e388。干净独立本地副本，逐个 git apply --check、--index、write-tree、Node24.24原测试、反向回退。三棵树精确：660 73e266ea13d633828a8d807c494b4108619abb9c；663 eaf428b3fe91f7c0d2efca868c5766e1bf6bd38e；664 f2c5c571cc482152cdf94ececc91debe702c83fc；联合dd6d77598e985aacaf6e52a8dce53ebf019e12ed、逆向精确回基线。原24+20+20=64/64通过，新增独立反例实际失败。测试不是生产运行，当前双Demo未回。
- VW-660 REVISE：Node24原24/24，64位十进制字符串和显式文字解析内核可保；`deserializeRecipe('null')`抛TypeError，styleId='constructor'抛TypeError，options:{n:NaN,f:函数}接受但JSON回读丢失/改值；导出SUPPORTED_STYLES.urban可push任意版本再通过。应复用626真实风格注册表，输入/配方校验严谨且可序列化、版本深不可变、未知拒绝；历史合法v1及新长seed A/B/A保持。不要声称实际PRNG/UI已贯通，不新造并列生成器。
- VW-663 REVISE：Node24原20/20却真源反例：真实lot字段是frontageW/lotDepth、cx/cz、worldW/worldD、x0/x1/z0/z1；候选用不存在w/d/x/y，seed11 30/30 w/d非有限，实际地块尺寸/坐标/朝向/原类型全部相同，第一栋generateBuilding.parts完全相同。checkLotNonOverlap错误接受同址真实字段两块和NaN，count60实际30；街道宽度仅标签，没有真实道路。先把组合作为数据规则接既有真实planner，有限数/真实lot字段、实际道路和间距的几何证据，城市旧基线不变；城中村本阶段暂后置，不挡三系Demo。
- VW-664 REVISE：Node24原20/20，5种类型数据可保为待绑定清单；`id:'fake/front/upper', role:'roof'`假来源被接纳成noodle_rice_shop，未知style接受，buildingType='constructor'抛错；对真实首10地块全部包括办公/幕墙均匹配，host筛选不是实际门口。必须现有真实角色/层/宿主及材质构件目录绑定，不通过字符串contains/私有假ID；真实可消费部件与房间实现分开，665室内保持WAIT，暂不造样板。

## 七项材料数据（资料初稿保留，不冒充可用工具）
JSON 30记录（每组6），29自标observed_fact、1诚实未核；重复URL 1组（拉祜WAIT与佤族案例共享），不以记录数推独立来源数。12材料族，标注5 supported/4 missing/3 partial只是提交方；根核所有case材料ID存在于目录；11个建议组件ID在至少两个组复用，并非真实引擎ID。报告列8正12反宣称20/20通过，附件仅JSON与TXT，未提供可执行校验器或日志，因此不独立宣称通过。五地区案例进行重点出处抽样而非全30逐条核查。公共工作：数据标识与工具实际能力分开。
- VW-668 PARTIAL：6条记录，Reichstett、Provins、Angles和Bisping有原始出处可核；FR-05/06当前来源打不开，诚实标未核，不能当全6确认。Bisping跨材料改建可作组合的史料。保留可证条目，补直接稳定来源和证据等级。
- VW-669 PARTIAL：6条案例，已有Friuli实物目录和托斯卡纳报告可作资料；其余部分档案目前打不开或具体记录未核，不声称6全独验；补可读具体出处和可共享的参数化部件。
- VW-670 PARTIAL：6条记录，姚宅9m×23.3m/两天井及白族地方资料能保；西递宏村同遗产项目不同资料，集体土楼与开平塔楼应单列特殊比较而非两个普通农居。补普通日常乡居案例，未知不猜。
- VW-629 PARTIAL：6条中5标observed_fact、1 unverified；YN-LAHU-02与YN-WA-02相同URL且原文仅列举拉祜族（提交方已标WAIT），不算第2独立田野。YN-DAI-02链接为ResearchGate需原出版核实。保留可核地区变体，补拉祜第2份独立官方/原始案例，不复制旧验收。
- VW-630 PARTIAL：6条，其中京都实际资料可保（官方租赁项目单屋74.56m²核对，原用途是推断不是确定）；JP-04为设计指南非独立实测个案，JP-05/06同一遗产村群，不能直接当两个独立田野个案；补乡村有明确地点的独立案例。俄美继续留档不做。
- VW-671 PARTIAL：12类材料形态用途目录及11个跨组建议组件ID可作提案；5个supported仅表面角色名存在，不能据此断言对应全部几何/厚度/组合实际受支持。4 missing、3 partial为初筛，逐行与既有公共形状、材质/厚度、编辑、门窗真实消费者验证；未知标WAIT。数据仅有20条PASS结果，无可执行验证脚本，历史反例自测不能独立复跑。
- VW-627 PARTIAL：Node24真实CITY_SEM16、CITY_ROLE_SEM28；真实nw_01 root11=387件、仅变lot.seed仍387件及parts完全相同、root17=578件；building无seed，未知archetype抛TypeError；VW160在Node24成功import 11个导出（解除原Node18加载问题，仍不证明真实风格消费）。原报告94件不同lot夹具不明，不能声称同源复现。必须逐条真实消费材料/几何操作，不拿角色数量或表格当已经实现。
- VW-672 WAIT_INPUT：虽已收到七项资料，尚无可执行独验数据门禁且多个来源/真实消费界限待补；660/663/664亦精确REVISE。可读具体案例和共同角色作为资料，但不启动联合代码/高模型或样板，不提升READY。

出处复核例：[法国IA57000302](https://pop.culture.gouv.fr/notice/merimee/IA57000302)；[京都租赁实例](https://kyomachiya.city.kyoto.lg.jp/en/utilize/)；[皖南姚宅论文](https://www.mdpi.com/1660-4601/20/4/3024/)；[拉祜来源仅提族名](https://www.mdpi.com/2071-1050/11/4/977)。仅建筑风格、普通生活空间之观察，不用于现实承重/破坏。三系范围不变；保留所有研究资料，针对三项具体漏洞返工，不升级未验证的假生成器，不增重复工具。672保持WAIT。
