# VW-620｜都市实心core与显示用空心楼层壳体的转换接口

状态：READY，优先级 P1。由已获所有者授权执行端按无重复认领状态领取。

实际grammar.mjs 249–269生成整楼core/main、core/setback以确保不可看穿，独立验证窗后仍能命中core。不直接删除原core/碰撞；给显式选择的真实楼和楼层生成可逆、独立显示壳体候选，以真实层高、轮廓、角和合法墙厚为输入，输出分层外墙及楼板、清晰内外轮廓，保留原源和默认模式，不做样板房或通行声明。实际seed11/17同楼，验证中心内空间为空、墙/板真实几何和米制体积、无负/重复/跨层、自定义厚度超界拒、回退精确原几何。真开口与617联合需另行验证，不能把空壳等同可玩室内。

## 来源
#192 Susan Hert，[CGAL 6.2.1 2D Polygon Partitioning](https://doc.cgal.org/latest/Partition_2/index.html)，简单CCW多边形的内部不交、并集等于原域，凸分片；有洞须另外处理，非新依赖。#193 Three r180 [ShapeUtils.js](https://raw.githubusercontent.com/mrdoob/three.js/r180/src/extras/ShapeUtils.js)，实际Earcut索引与孔序列、闭环去重复点会原地修改输入；只在真实仓库已有接口限定使用，三角化不自动保证源/合法性。#194 Angus Johnson [Clipper2 2.0.0 Overview](https://angusj.com/clipper2/Docs/Overview.htm)，2025-12-17，真实集合并/差、孔和外轮廓方向、整数范围与接触边界歧义，区别#153偏移文档；Vatti 1992 DOI10.1145/129902.129906为作者所引，原论文出版页未取得全文，不视为第4个研究。

## 共同约束与交付
固定 `c24d267347167d932f0bc8b84139ff7ddfd53852` / `031f1e56c44b5c59385326641c1f3e8a7841e388`。只做虚构游戏通用建筑编辑与静态预览，真实Three r180/district/grammar/bake的合法可调用源，不修改生产入口、权威实战/碰撞、现实工程/武器、不推main、不建远端分支、不自行派代理/外联。真实正例、至少3独立适用反例、历史失败复跑并尽可能实际联合，按[原合同](../HELIUM-SELF-CHECK.md)。交独立可应用纯文本patch、精确tree/SHA256/bytes、命令、实际输入输出、回退与限制。UI/显示像素/原生GPU等缺输入必须WAIT。所有者人工确认收件。
