# VW-570｜真实仓内 Three.js Node 加载器

状态：READY（所有者指派），P1。

## 范围
固定产品 main `c24d267347167d932f0bc8b84139ff7ddfd53852`（tree `031f1e56c44b5c59385326641c1f3e8a7841e388`）。已有真实城市入口 `web/tw-buildings/city/index.html` importmap 指向 /vendor/three/build/three.module.min.js，并有实际 core module。前两批20份已静审，使用模拟Three而非真正库。青檐三层独立候选未入main，拿不到时不能冒用；本次优先当前真实城市预览。仅虚构游戏展示与非物理建造，原始生成数据只读，禁止改生产核心、实战、碰撞、真实世界结构或武器。

## 实际任务
仓内实际 vendor 已存在 web/vendor/three/build/three.module.min.js（blob 20d3c112761a519c7780a5ccc9f72a40937fa83b）及 three.core.min.js（70c40977daa0f6e1e312c6b58e9bfe49cb5a87a4）。只读现有模块，制作可在实际Node18/更高版本运行的独立加载入口，解决裸模块名与.js ESM识别；保持同一实际模块图，绝不修改vendor或用假BufferGeometry替代。用真实 planDistrict→generateBuilding→bakeSector 生成两栋，提供版本、源hash、实际七缓冲及运行命令。如环境不支持，保留具体错误和WAIT。

## 验收
确认实际 THREE.REVISION、模块路径、真实类实例、aCol itemSize、addUpdateRange实际存在；用同一来源重新生成两次逐字节对照，不说CPU是GPU。

## 交付
新增独立目录与必要文档/代码（可逆、无生产改动）；真实输入/运行命令、实际输出SHA/字节、独立patch与候选tree。明确能真实运行的部分与WAIT_INPUT。禁止代传凭据、自动邮件、push、远端分支/PR、自派代理、模拟器冒充真实结果；只由所有者人工确认回执。


## 2026-12-28 09:20 降重前置：三源与真实补丁
[三源和真实diff核对](../batches/research-20261228-0920-module-boundaries-and-single-loader.md)：318 Sangal2005依赖矩阵、319 Node24明确入口、320 WHATWG模块映射。EDITOR累计与659独立两个文件新增正文189/247行完全相同；EDIT-INPUT index仅185→188行，新增共享视图检查导出，旧行保留，仍须共同调用。直接复用现有入口，不因路径重合重写原工具。586/587既有11件首阶段与新26件区分，Helium仅公开前置、禁止认领私有保留或已验范围；613/570只补真实跨消费者和模块身份证据。无新任务编号，原P级和验收状态不变，缺实际输入WAIT；不改产品main或生产。
