# VW-170｜前端缓冲扩容与真实画面耗时拐点

状态：READY，Helium 独立并行。产品 main `a47c6e5ee7ab64d34fbd57ef2d2c0d52810b5009`（最新交接资料，游戏生产源与6b2baf1相同）。93,220试用版尚未合仓；不能假称已发布。用户要求解释什么档位最稳以及为什么，不只比较最大槽位。

P0。源码已知 VectorArenaRenderer 初始100000不是硬上限，full env超过后自动 resize(ceil(n*1.25))，角色另1.35。核对所有消费者、GPU buffer/TypedArray大小、索引、mask、压缩、上传与复用；以真实VEC1档位数据测试resize瞬间与稳态，区分JS提交耗时/驱动/GPU读回/浏览器原生帧率，无法GPU则不报。真实 camera turns、旧场景重新进入、较小帧回退；记录p50/p95/max、峰值内存与错误，说明为什么某档开始不稳。只做独立可复用采样，不改生产 renderer、不动核心。

交付：最小独立资料/采样工具与复跑命令，真实输入来源、基线/候选树/SHA256、原始数据和未测边界。使用现有合法接口，独立QA不改生产/受限核心，不推、不建远端分支/PR、不自派代理。与其他任务按模块分离。按编号接单及原回执渠道反馈。


**新增实证反例**：真实 VEC1 高槽案例中，正式顺序 setBuildingFrames 在 full resize 前，frameKeys 仍只有100000，扩容后高索引 source.frameKeys[i] 为 undefined，而 compacted Uint8 frames[j] 写0，比较一直不等。真实高槽附近固定可见数量，同一镜头每帧微移0.00001m，12次CPU位置attribute version 1→12不断dirty；按已有API重发同一 building_frames 后，12次 version 保持12，几何数量不变。120k每帧额外position待上传4752B、150/200k 8688B（仅CPU已标dirty，不是GPU实测）。回退旧full 97560数据正确，但大buffer容量保留156950/194450/256950，不能宣称内存已释放。请独立复核原因与最小可逆前端修订候选（仅合法已支持的renderer frame key默认值/resize对齐，保持原键语义及真实数据与回退，不改物理/核心/额外功能）。最好真实浏览器同数据控制复测；GPU不可用就标UNKNOWN；仍不要推送。与172热图共享归因，不把假数据当实战。