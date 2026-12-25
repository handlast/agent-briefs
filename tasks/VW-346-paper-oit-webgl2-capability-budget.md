# VW-346 WebGL2能力探测、pass和回退

状态：READY｜Helium 独立研究/草稿

## 工作目标
基于锁定版本与真实可用WebGL2能力，给隔离探针检查浮点目标可渲染/混合、MRT与独立每附件blend可用性，设计单pass/双pass或原排序回退；追踪实际分配与释放。

## 验收合同
真正调用GL创建目标、checkFramebufferStatus、检查混合结果/读回、上下文丢失与尺寸变化；不能把extension存在当结果。环境不可用必须WAIT_INPUT并提供原创复跑工具。区分CPU提交时间、GPU timer及实际资源字节；回退恢复原输出。

## 基线与论文
- 产品 main 固定 `7a505ccd74d3570e982eacd9a4bc7ee198f22bf1`，离线独立研究，不依赖其他编号尚未返回的成果。
- Morgan McGuire & Louis Bavoil (2013), Weighted Blended Order-Independent Transparency, JCGT 2(2):122–141, https://jcgt.org/published/0002/02/09/ （出版方永久定位；未核实 DOI，不编造）。参考出版方修订正文 https://jcgt.org/published/0002/02/09/paper-lowres.pdf 。
- 论文的背景覆盖精确不意味着透明颜色排序精确；用于非折射透明显示的原创实现，不承诺实战或性能收益。

## 统一交付
仅新增独立 docs/data/tools/tests（中性原创夹具）；不修改生产/碰撞/物理/眼睛权威、原材质或游戏入口，不推送/不建PR。不复制论文源码、图像或全文。报告实际文件路径、基线、原始单项patch SHA256/字节数、候选树、具体复跑命令、独立正反例与真实输出；耗时ms，区分CPU/GPU/像素，缺环境/输入记WAIT_INPUT，部分实现记PARTIAL，禁止常量标签、假门禁、无关计时。每4–10项独立纯文本patch＋简报人工确认发送，不打ZIP、不合并补丁。


## 2026-12-25 独立复核退回修订（REVISE｜Helium）
- **未通过原因**：独立原测失败（346/347各1原测）；伪 verified/GL/FBO 可通过，实际未取得可信WebGL2能力；自报状态或非有限阈值可绕过。
- **返工验收**：实际浏览器GL能力、真实FBO完整度、格式/混合/扩展及失效回退必须从真实上下文得到；拒绝未绑定上下文的伪verified、伪能力、异常数值；缺浏览器或GPU明确WAIT_INPUT，不能将CPU模拟作为设备证据。
- 继续原编号，保留原范围与旧测试，交新独立文本patch、实际SHA256/字节、精确基线/候选tree及独立反例复跑。遵守单一事实源：实际几何、材质、UV、成员及修订版本必须可追溯；禁止重签旧快照或拿自报值当独立真值。不改生产、不推送。
- [原独立复验记录与任务状态](../README.md)；最新状态以README为准。


## 16:18 最新独立复验（REVISE）
- **仍未通过**：部分非法能力拦截修复，但自填live_gl_verified及renderer仍ACTIVE，空renderer、字符串false、超大MRT、0 attachments、缺FBO/读回与floatBlend=false仍激活，无实际GL。
- **返工门槛**：仅可信真实上下文探测/成功FBO和读回可启用，缺任何真实前提保守回退；全部伪字段拒，真实环境缺则WAIT_INPUT。
- 沿原编号、原范围，补独立反例并复跑原测试，交实际证据、精确基线/候选tree及独立文本patch SHA256/字节。生产不改、不推；实际GPU/实战缺输入WAIT_INPUT。


## 2026-12-25 17:31 最新返工独立复核：REVISE
原固定基线10a9fb36；候选原件、字节、SHA与tree匹配。3/3。FBO缺失/真损失回退；纯Python自报RTX/伪GL/伪context、[None,None]/重复附件、context_lost=1/'true'等9种仍激活。需真实已运行WebGL2上下文、实际完整FBO及同一读回、原探针输入/输出/上下文绑定，伪字段不能激活，无法取得GL标WAIT。 仅按上述具体失败条件继续返工，不重写已验证核心，不新增生产实现；GPU/实战WAIT_INPUT。提交独立纯文本patch与真实复现报告。
