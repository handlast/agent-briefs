# 06:20｜真实触屏释放移出建造按钮，仍然建造并播放音效
这是普通虚构街角工坊实际玩家输入的可复现安全感/手感缺口；非模拟事务、非生产改动，不是对WCAG合规的结论。

## 三个新一手资料 #429–431
- #429 W3C WAI [Understanding Success Criterion 2.5.2 Pointer Cancellation](https://www.w3.org/WAI/WCAG22/Understanding/pointer-cancellation)，实际取消手势包括按下后移出目标再释放；也允许明确撤销路径。这里用作改善操作意图，而不声称现产品不符合无障碍标准（当前已有撤销）。
- #430 W3C WAI [G212 Using native controls to ensure functionality is triggered on the up-event](https://www.w3.org/WAI/WCAG22/Techniques/general/G212)，明确按下、移出、释放的人工可复跑检查。不要把捕获到的pointerup目标当作实际释放命中，不全局删原真touch入口。
- #431 Android Developers [MotionEvent API reference](https://developer.android.com/reference/android/view/MotionEvent)，原生输入将down/up/cancel及多指状态区别，取消不得继续执行预期操作；安卓系统机制与Web Pointer Events不相同，仅借鉴结束/取消合同。已有#188 W3C Pointer Events3 不重复计。3技术来源非三篇学术论文。

## 实际原HTML与真实设备模拟事件序列
CREATIVE-SOUND-1 tree e9d931ef2ff372e4e31962b8e93dd3af870d41ff，实际原HTML1488623B SHA256 6e85bc6623a4f79e8f0553c64d447147a09ad98178477c257dfe79dd1a19bc08。实际Chromium158软件WebGL2，430×900及360×740 CSS、DPR.75、hasTouch/移动视口。每场全新页面，真实触摸墙板工具、实际原canvas上真平台放置虚影，有效，rev=7/件7/历史7/音次0。使用真实CDP Input.dispatchTouchEvent，而非手工DOM派发pointer或调用commit函数；文档捕获只记录真实事件、`event.target`、`document.elementFromPoint`。原 app L1099–1101 的confirm-placement pointerup只查touch和isPrimary，且原native浏览器触控隐式捕获使事件仍发给旧button，即使真实释放点已不在其命中面积。截取实际board、音反馈计数和GL，不声称扬声器听感。
- 2/2 正常中心轻点各一次实际建造、rev/件数/历史7→8、音次0→1。大幅拖离（100+ CSS px）2/2浏览器给pointercancel，正确没有提交；主动touchCancel 2/2 同样保持rev7/7件/有效虚影。另2个从按钮外开始→按钮方向的测试未提交，但DOM事件起点为SUMMARY而视口elementFromPoint为CANVAS，不能冒称验证了真正canvas起点交叉的手势。
- **8/8真实短距离边缘移出错误建造**：两视口各左/右/上/下边，起点在button内2 CSS px、结束点在button外2 CSS px（4 px位移）。逐一先实际确认 elementFromPoint 在/不在按钮。实际pointerdown target=confirm-placement，隐式capture后 pointerup target=confirm-placement 但实际elementFromPoint=touch-actions 容器，未出现pointercancel；无额外click。每次仍真实 rev/件/历史7→8、音次0→1、有效虚影被清除、显示“已建造”。实际 tap 与拖离目标意图无法区分；不推断所有长拖、真实iOS或Android浏览器一定相同。原撤销可纠错但不解决意外操作手感。全16独立场景GL 0、页面/外联0不等于交互正确。
- [真实正常/长拖/取消脚本](research-20261229-0620-creative-touch-release-confirm.py)、[原8组事件JSON](research-20261229-0620-creative-touch-release-confirm.json)、[真实边缘复跑](research-20261229-0620-creative-touch-release-edge.py)、[8组边缘事件JSON](research-20261229-0620-creative-touch-release-edge.json)。命令 python 各脚本 /path/to/Vector-World-Corner.html /path/to/chromium。无实际真人/硬件触摸，不是生产修复。

## 6条现有P0/P1/P2精准验收补充（原C/D/G范围不重领）
1. P1 597/599：绑定同一真实动作的pointerdown、pointerId、preview revision/head、目标和释放区域；在pointerup重新核真正命中区域或明确用户可见的合理触控公差，移出按取消契约为0提交；真实已捕获的event.target不当坐标真值。保留真实点按与合成click去重、原键盘操作。
2. P1 613/636：点击确认、短边缘拖出、长拖、明确cancel、失焦/重绘/取消后迟到事件、多指交接、真实overlay阻挡、原输入/撤销；8独立边缘例不改原板/历史/选中/虚影、合法点按仍一次。不能仅修改事件计数器，真实geometry和source身份验证。
3. P1 598/656/637：旋转、尺寸、开关相机及智能建议的确认按钮也应有明确取消边界（此轮尚未实测其它按钮，不声称同一缺陷已复现）；相机手势和建造手势分开，取消不偷偷提交/改变历史。
4. P1 638及D音效：失败/取消的真实historyDepth/geometry及audioPlays、出现动效触发分别检查，实际提交才有一次合法声音；保持已验五材质声，勿重新造声引擎。模拟设备未验听感。
5. P2 600/601/604：真实可见控件边界、父子DOM命中/空隙、多个控件重叠、触点位置随手机横竖屏和DPR变化；不允许仅靠CSS扩大看不见的交叠区域造成新误点。当前360/430两尺寸都必须通过；真实手指仍WAIT。
6. P0 424/425/464/472/488/504/512：独立真实8正12代表反、联合6/8，原UI正例和历史失败全保留；必须真输入+真消费者读取、独立A/B/A2、确认前后历史与owner证据、实际动作次数而不是假布尔PASS；正逆树及复跑命令。无实际浏览器的工作只能交可复跑准备件，不能升验收。

累计431来源/674任务，17/157/299/201；沿既有编号与对应范围，已领不重复、不升优先级或状态、产品main不动。
