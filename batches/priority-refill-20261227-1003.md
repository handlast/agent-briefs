# 2026-12-27 10:03｜P0/P1/P2增量任务：真实工具可用与自由建造

本轮根据实际11个独立候选、真实源码、可重放反例重新扩任务；不是按论文机械增加编号。主线固定c24d267347167d932f0bc8b84139ff7ddfd53852 / tree031f1e56c44b5c59385326641c1f3e8a7841e388，无生产改动。唯一优先级仍为 [priority-index.json](../priority-index.json)。原任务均不自动重复。P0保留独立合包与独立复验，P1直接填充实际缺接口，P2针对必要消费差距。

| 优先级 | 任务 | 状态和领取方式 |
|---|---|---|
| P0 | [VW-586 十一批真实通用工具联合候选（首阶段）](../tasks/VW-586-eleven-toolchain-joint-candidate.md) | RESERVED_ASTRA |
| P0 | [VW-587 十一批候选的独立消费者交错与冲突复验](../tasks/VW-587-joint-consumer-semantic-conflict-replay.md) | WAIT_INPUT |
| P1 | [VW-588 真实城市生成器的自由高度与楼层参数端口](../tasks/VW-588-city-generator-height-parameter-port.md) | READY |
| P1 | [VW-589 同一构件的随机参数局部稳定与无歧义分域](../tasks/VW-589-stable-local-random-keys.md) | READY |
| P1 | [VW-590 生成器原生楼层和立面标签的真实来源输出](../tasks/VW-590-generator-authoritative-floor-facade-tags.md) | READY |
| P2 | [VW-591 真实城市烘焙色与源色材质工具的双域接口](../tasks/VW-591-material-source-baked-color-domain.md) | READY |
| P2 | [VW-592 屋顶可编辑参数与檐口屋脊装饰的真实锚点适配](../tasks/VW-592-roof-detail-anchor-handoff.md) | WAIT_INPUT |

- VW586 已由Dot的额度自动化保留，其他agent不得重复启动；等待该包的VW587独立消费者复验，不写新验证框架。
- VW588/589/590 是三个**可认领**P1：真实高度端口、随机流隔离、楼层立面真实标签。已获所有者授权的自动P0/P1执行端可按实际无重复认领开工。
- VW591 P2可由所有者另行指派；VW592 P2等待真实屋顶/装饰候选输入。不要只因P0/1/2分级就跨依赖或自动迈入P2。
- 本轮不启一个额外高模，不推产品main，不把候选当合入。Helium或指定执行端自测要求沿用[强制合同](../HELIUM-SELF-CHECK.md)。

依据：[近期实证与研究](packaging-hypotheses-20261227-0050.md)，最新11个候选静态合计168路径变化记录/158唯一路径、唯一共享索引，待实际联合验证；原始私有补丁由Dot依法向指定任务交付，不复制其内容到公开仓。
