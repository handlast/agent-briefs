# VW-344 累加纹理精度与内存预算

状态：READY｜Helium 独立研究/草稿

## 工作目标
独立模拟实际候选格式的累加/背景透过率精度（FP16/FP32或UNORM可用时），包括多层高alpha、低alpha、HDR颜色与长序列的溢出、下溢、量化误差；计算像素数×格式实际字节及多缓冲。

## 验收合同
1/8/64/256/1024层与0.01/0.5/0.99 alpha等真实数组、独立高精度参考、量化极限/NaN拒绝；720p/1080p/1440p成本注明MSAA和分辨率，不可把仅颜色buffer估计当整引擎VRAM；先证明有效数值域再给推荐。

## 基线与论文
- 产品 main 固定 `7a505ccd74d3570e982eacd9a4bc7ee198f22bf1`，离线独立研究，不依赖其他编号尚未返回的成果。
- Morgan McGuire & Louis Bavoil (2013), Weighted Blended Order-Independent Transparency, JCGT 2(2):122–141, https://jcgt.org/published/0002/02/09/ （出版方永久定位；未核实 DOI，不编造）。参考出版方修订正文 https://jcgt.org/published/0002/02/09/paper-lowres.pdf 。
- 论文的背景覆盖精确不意味着透明颜色排序精确；用于非折射透明显示的原创实现，不承诺实战或性能收益。

## 统一交付
仅新增独立 docs/data/tools/tests（中性原创夹具）；不修改生产/碰撞/物理/眼睛权威、原材质或游戏入口，不推送/不建PR。不复制论文源码、图像或全文。报告实际文件路径、基线、原始单项patch SHA256/字节数、候选树、具体复跑命令、独立正反例与真实输出；耗时ms，区分CPU/GPU/像素，缺环境/输入记WAIT_INPUT，部分实现记PARTIAL，禁止常量标签、假门禁、无关计时。每4–10项独立纯文本patch＋简报人工确认发送，不打ZIP、不合并补丁。
