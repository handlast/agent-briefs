# VW-559：静态多视图缓存的误差和资源盈亏点

状态 READY｜Helium 独立离线研究。精确基线 handlast/vector-world 9b03fe4767bcee809bf2a7d79878bca23d84a215 / tree 0738805e6b949020a3b9575502c6ccff714609ed。

## 论文与适用域
Jonathan Shade, Steven J. Gortler, Li-wei He, Richard Szeliski (1998), *Layered Depth Images*, SIGGRAPH '98, 231–242, DOI 10.1145/280814.280882，[作者机构](https://grail.cs.washington.edu/projects/ldi/)。多视图样本在统一参考图像中分层保存，便于合成受控新机位的显示预览。本批与VW260–267单深度法线和VW529–536静态占用不同，严格限自制虚拟建筑静态美术QA、只使用已实际渲染的可见样本，不探测未观测对象，不用于实体定位、碰撞、导航、实战或瞄准。后层及重投影均不能冒充当前相机实际观察。禁止改权威/生产。

## 独立任务
对比实际单层参考及变长可见样本缓存，测生成、输入读取、重投影、临时与持久内存、有效覆盖和目标图片误差。仅离线诊断，视点超范围或源变更必须重采集。

## 验收
真实两seed×至少三机位，近远与相机小位移；重复冷/热p50/p95、记录真实文件与全部负载字节；超预算和源版本过期时拒绝用旧结果。没有原生GPU据实WAIT_INPUT。

从固定主线真实源开始，定位web/tw-buildings和tools/vw_toolchain及已归档眼睛深度工具；实际运行，绑定精确commit/tree、源文件哈希、seed/building、相机和数据版本。固定快照不兼容则WAIT_INPUT；不可重签假源、不能把合成夹具当真实。任务彼此独立；只新增离线tools/tests/docs，提供原创实现或受限研究、独立正负例和复跑，交原始独立纯文本 .patch、SHA256、字节数、候选tree、实际输出/局限，不改变生产、不推main、不发ZIP、不复制原论文源码或图片。软件渲染与原生GPU/实机分列；未测标WAIT_INPUT，不虚报通过或加速。
