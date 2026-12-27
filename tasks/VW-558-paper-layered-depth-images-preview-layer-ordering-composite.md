# VW-558：静态显示预览的深度顺序与合成对照

状态 READY｜Helium 独立离线研究。精确基线 handlast/vector-world 9b03fe4767bcee809bf2a7d79878bca23d84a215 / tree 0738805e6b949020a3b9575502c6ccff714609ed。

## 论文与适用域
Jonathan Shade, Steven J. Gortler, Li-wei He, Richard Szeliski (1998), *Layered Depth Images*, SIGGRAPH '98, 231–242, DOI 10.1145/280814.280882，[作者机构](https://grail.cs.washington.edu/projects/ldi/)。多视图样本在统一参考图像中分层保存，便于合成受控新机位的显示预览。本批与VW260–267单深度法线和VW529–536静态占用不同，严格限自制虚拟建筑静态美术QA、只使用已实际渲染的可见样本，不探测未观测对象，不用于实体定位、碰撞、导航、实战或瞄准。后层及重投影均不能冒充当前相机实际观察。禁止改权威/生产。

## 独立任务
针对已有可见色彩的静态离线预览样本，研究目标像素的顺序、遮盖及透明度合成；不声称物理可见性，不把后层暴露给实战眼睛。独立参考深度排序，不依赖不透明简化假设。

## 验收
同机位和已渲染小角度目标图；先纯不透明，再已知透明显示标记；交换次序、重叠同深度、无颜色、非有限alpha反例，报告局部颜色/覆盖误差。

从固定主线真实源开始，定位web/tw-buildings和tools/vw_toolchain及已归档眼睛深度工具；实际运行，绑定精确commit/tree、源文件哈希、seed/building、相机和数据版本。固定快照不兼容则WAIT_INPUT；不可重签假源、不能把合成夹具当真实。任务彼此独立；只新增离线tools/tests/docs，提供原创实现或受限研究、独立正负例和复跑，交原始独立纯文本 .patch、SHA256、字节数、候选tree、实际输出/局限，不改变生产、不推main、不发ZIP、不复制原论文源码或图片。软件渲染与原生GPU/实机分列；未测标WAIT_INPUT，不虚报通过或加速。

## 2026-12-27 北京11:40 新回独立复验（REVISE）
REVISE：原2/2通过，但depth_z=NaN仍进入排序并合成(0.5,0,0.5,1)；拒无效/非有限深度与不确定排序；保留正常alpha核心。
29项（P3最后22 READY，P1 606–612七项）实际回稿，33/33附件字节、29/29patch SHA及独立树、反向应用全部精确，P1联合tree5d0434f400a0343e785261496931fd23b7cf887f、29联合tree0f48a25b8005ddbdfac55abaa369ef82a8083753。根实际Node24真实Three r180七P1 32/32断言；P3原测试固定其他环境fixture目录，根以仓内R3真实重新采集seed11 nw/ne及seed17 nw、同rev独立A2，测试代码不改仅运行时绑定本次实际目录，60/60通过；另rev3 A2七缓冲相等但3门禁拒及550旧快照拒。GPU/浏览器/实际眼睛/生产均未验；2 PREP、18 PARTIAL、9 REVISE。三族common分别6/8/7份字节一致，归组时去重。
详见[本批复验](../batches/p3-cleanup-and-p1-lifecycle-20261227-1140.md)，原编号处理，缺真实GPU/实战保持WAIT，未改main。


## 2026-12-27 12:26 R2 独立复验
PREP_REVIEWED：NaN/Inf/重复排序键旧例已拒4/4，限离线层合成；实际眼睛像素仍WAIT。。详[九项复验](../batches/lifecycle-p3-r2-20261227-1226.md)。不修改产品main、未验真实GPU/生产。
