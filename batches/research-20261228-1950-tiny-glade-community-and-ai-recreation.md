# 19:50研究｜Tiny Glade 社区推测与实际复现（#387–389）
用户19:48要求了解社区推测。区分传闻、第三方原型和开发者公开事实，限普通虚构建造。
- #387 [Reddit gamedev 讨论](https://www.reddit.com/r/gamedev/comments/1ggdijn/)：社区猜WFC、参数化建模和样条生成；[Stack Overflow](https://stackoverflow.com/questions/76808238/what-technology-is-used-to-implement-tiny-glade)猜WFC/Marching Cubes，没有源码证据。原作者[2023年4月公告](https://store.steampowered.com/news/posts/?enddate=1682596332&feed=steam_community_announcements)明确多种自制规则依次消费，路径和墙互相作用、窗合并适应、坡路生成台阶；[原作者访谈](https://80.lv/articles/exclusive-tiny-glade-developers-discuss-bevy-proceduralism-publishers-cozy-games)说明程序规则是人工设计。不能称WFC已确认。
- #388 [GavinDotJS 2025-06-06 Blender实作](https://www.patreon.com/GavinDotJS/posts/blog-37-building-130831132)：在公开教程中用路径/地表字段、曲线分段、真实壁面生成和开口参数化复现多个拱；[屋顶同系列](https://www.patreon.com/GavinDotJS/posts/blog-29-tiny-2-120140970)处理曲率和脊。独立复现不等于Tiny Glade实现，不照搬其具体节点或代码；真实开放域与闭合边界需我们自行验证。
- #389 [Orlando Almario OrlaBlocks开发日志](https://www.orla.games/en/posts/orlablocks-fast-level-design-with-ai-agents-support/)（2026-09-28），[实际开源仓库](https://github.com/orlax/orlablocks)（AGPL-3.0；只学习原理不复制代码）。作者明确先做玩家可玩的最小入口，与Claude/Gemini共用语义场景/撤销，实现体、房间、洞口、组、阵列、保存；尚未进行严谨模型成本比较。其原本Tiny Glade启发路线非常匹配我们的需求。补充Can It Code? [双引擎AI复现](https://www.youtube.com/watch?v=5cL5juHPd9g)，仅检索到作者公开视频描述，自述共享规则及50余次手感迭代，不当作已复验程序或完整作品。
## 任务拆解（复用既有编号）
1. VW-174/176/653 真实源构件及局部几何关联，开放形态的宿主、边、端点与曲率受编译器能力约束；不将简化平板假装曲拱。
2. VW-656/637/638 实际附近边、角、接续方向作为可选建议，临时提示和永久关系分开；当前两原生在途的虚影直接旋转+建议不重复派。
3. VW-617/657/618/658 路径真实交叉墙体的区间驱动洞口建议，开口取消恢复原源；窗、门和饰面共享残余几何，不填回洞，不用整墙级重建。已有19:00/19:37门窗工作待回。
4. VW-634/639/640 组合复制+边缘重复阵列、真实单一操作撤销；现有17编号8包已发，等实际依赖不重领。
5. VW-569/575 保存真实手建状态和用户操作证据；只拿真实玩家反馈推动下一轮，不造新验收平台。
累计389研究/674项任务，19:37原批保持不变；产品main不动。