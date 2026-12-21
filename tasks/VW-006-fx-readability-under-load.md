# VW-006｜大招叠加时，先保轮廓和战斗信号

与 VW-005 贴面原型独立。这次只验收游戏特效峰值，不碰材质着色器或帧归属协议。以 handlast/vector-world 当前 origin/main 为基线，记录 commit/tree。先在隔离工作树测现有行为，不推送、不建远端分支或 PR。

1. 借 [Epic Niagara 的特效预算](https://dev.epicgames.com/documentation/unreal-engine/performance-budgeting-using-effect-types-in-niagara-for-unreal-engine) 的优先级思路，不移植组件。固定相机、地图初始状态、种子与输入；跑单招、两招重叠、两招重叠加街区破碎，至少一近一远。在实际 /playtest 核对预警、命中和主要破碎轮廓有没有被烟尘、碎粒吞掉，记录丢的是哪一帧、哪个反馈。
2. 按效果类型记录申请/实绘/丢弃数、池峰值与画面覆盖。CPU、浏览器帧间隔、原生 GPU 计时和 draw calls 拆开；至少 5 轮交错 A/B 或 5 轮基线。软件 WebGL 结果不当真机 FPS。画面证据不足就标未知，不把零差直接等同遮挡。
3. 不先写优化。若证实关键反馈丢失，只做一个可关的候选：保预警、主要轮廓和命中反馈，按屏幕占比和重要性先减装饰。不按技能名字特判，不改伤害、碰撞、技能节奏或破坏。没有可复现问题就只交证据。

邮件主题 [VW-006] 特效峰值可读性验收，发到派发方给出的 Dot 邮箱。交基线 SHA、命令、连续帧或视频、原始数据及 PASS/FAIL/UNTESTED；若做原型只交本地补丁，不推送。
