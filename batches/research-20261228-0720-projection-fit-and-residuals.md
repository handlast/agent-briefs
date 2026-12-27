# 07:20 三源：真实锁点、饰件拟合与残差
#306 Karl Pearson (1901), On lines and planes of closest fit to systems of points in space, Philosophical Magazine 2:559–572. DOI 10.1080/14786440109462720. https://www.tandfonline.com/doi/full/10.1080/14786440109462720 ; 原文 https://www.stats.org.uk/pca/Pearson1901.pdf#page=3 。正交最小二乘：自由点拟合平面以垂距平方和作为目标，质心与协方差方向；这不是带锁点约束的求解结果。不要对全部点拟合后才检查锁定点。

#307 CGAL 5.5.1 Principal Component Analysis, linear_least_squares_fitting_3 官方固定版本文档 https://doc.cgal.org/5.5.1/Principal_component_analysis/group__PkgPrincipalComponentAnalysisDLLSF3.html 。协方差特征值区分近退化与方向唯一性，点/线段/面不同维度权重；不把各类采样、重合点、共线或不唯一法向默认为真实平面。与先前 #292 DGELSY 秩判定互补，不要求引入CGAL。

#308 David Eberly, Least Squares Fitting of Data by Linear or Quadratic Structures, 1999初稿、2024-02-25修订，§5.2.2 https://www.geometrictools.com/Documentation/LeastSquaresFitting.pdf#page=21 。圆拟合的一种代数最小二乘参考；中心方程需要非奇异，输出中心/半径须复核真实径向残差。不是保证全局最优的几何目标，也不是自动纠正玩家输入的理由。

## 实际旧原件证据及后续安排
旧E共同树 a52c3dfa1a7163814270286746a5d35be5eabc16，根运行实际原接口三例，不是新候选通过。
- [VW-578](../tasks/VW-578-shape-projection-planar-decoration.md)：先按锁点确定可行维数及其真实平面，再对自由点做候选投影。三非共线锁点 z=0、第四自由点(1,1,1) 的实际旧测试仍误拒（maxResidual .333333），新测试须以前三点不动、第四点投影到z=0为正例；四锁点不共面为反。平面几何残差与移动位移分列，不把自由点最小二乘强套硬锁；近退化/全重合、不唯一法向应明确状态。仅虚拟建筑饰件平面，不改源。
- [VW-579](../tasks/VW-579-shape-projection-regular-ornament.md)：正例为真实当前饰件轮廓，独立测径向误差与闭合/拓扑、保留原源；反例三共线(0,0),(1,0),(2,0) 旧矩形返回ok但高度0，零面积与重复/顺序/内点退化必须拒。圆心/半径求解非奇异及误差单列，极小近共线、中心点、非均匀采样、不可拟合保留原轮廓。不宣称贴合硬约束。
- [VW-581](../tasks/VW-581-shape-projection-visible-residual-overlay.md)：实际旧输入四点位移1e-8、tol1e-9，返回4个超限却maxResidual=0与全零residuals（四舍五入掩盖）。原始双精度比较、报告有效数字足够；分别记录约束几何残差和移动量，同步source/plan版本/真实成员，未取屏幕像素只作数据层；非法/超限/预算拒绝不能当可显示通过。

本轮只为现存578/579/581补证，不新增任务编号、不强制派发；VW580既有接缝约束待后续同源校核。当前652唯一任务，308研究来源；真实收件21页无新增，cursor保持。夜间最后LAYOUT已独验归档，8%周30%；下一正常刷新约10:48北京，白天30%保留，不强行启高模。仅虚拟游戏静态装修/编辑，不改产品main。