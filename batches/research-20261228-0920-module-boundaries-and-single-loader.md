# 09:20 三源：模块边界、统一入口与重复实例
当前26归档、652任务；用户要求降重与P0–P2真实任务。读一手原文/技术规范三项，均与既有研究URL和作者题名去重；不新增重复任务编号，不把文献结果当本项目性能。
## 研究证据
318. Neeraj Sangal, Ev Jordan, Vineet Sinha, Daniel Jackson (2005), Using Dependency Models to Manage Complex Software Architecture. OOPSLA 2005, pp.167–176. DOI 10.1145/1094811.1094824（文献元数据，DOI页面本次未返回；作者团队MIT公开PDF已读）[原文](https://groups.csail.mit.edu/sdg/pubs/2005/oopsla05-dsm.pdf)，pp.1–10。由静态依赖构建矩阵，再用层次与明确规则识别后续不允许的依赖。结合09:16审计，先区分真实 import / 调用边、补丁安装边、文档索引重合三类，不能因同目录就合并模块或误判为循环。把已证实跨域依赖与待判断环列在实际表格，而非新建同义测试器。
319. Node.js v24.20.0 官方 [Modules: Packages](https://nodejs.org/download/release/v24.20.0/docs/api/packages.html#package-entry-points)，`exports`可描述公共入口及子路径，明确兼容旧入口后再限制；绝对路径是不同约束，不能宣称安全沙箱。对现有研究目录先用一个薄入口显式导出真实可用API，不强设npm包或重复实现。仍保留内部按职责分离。
320. WHATWG HTML Living Standard（2026-12-21版本，§8.1.5.2–3及 module map）[规范](https://html.spec.whatwg.org/multipage/webappapis.html#import-maps)，浏览器通过映射将 import 名解析为URL；模块缓存按URL与类型区分，同文件的不同query或fragment可带来不同实例，后续映射不能任意覆盖已解析模块。Node loader与浏览器 importmap 应分别验证实际解析目标和类身份，不只比版本号。
## 本次实际材料核对（不是执行测试）
- 从前两包正向diff按新文件added正文逐行比对：EDITOR累计版与659独立增量 `manualMaterialThicknessConsumer.mjs` 189行、`test_vw659.mjs` 247行均完全相同。09:16显示原始diff section不同乃不能从相对补丁meta推断正文差异；这两文件不需要物理再合并。方向为删重复入口，不删旧档案。
- EDIT-INPUT-1 `tools/edit_input/index.mjs` 185行→EDITOR累计188行，旧正文行仍全部包含；新增两条非空行是说明和导出 `viewSignatures`、`editRay`，中间一个空行。原createEditInput保留，新增共享视图检查；这不是两套冲突实现。尚须实测旧/新消费者互调，不能据文本宣称行为完全等价。
- `web/tw-buildings/city/index.html` 精确main blob20b9cef64efdfd6b471edec1fd72d51119d677c2，第11行把three映射到仓内vendor build，addons另映射；`tools/vw138_three_loader.mjs` blob b3e01c286c52879896cf034484d39b27ac76449b，第7/10–11行将three裸名指向相同仓内vendor entry。现有两个入口各自有真实消费，保留边界；未运行浏览器或Node，不确认三方模块身份。真实 `member_bridge.mjs` 五阶段连续修改，不应并列安装。
## 行动：仅原号精确前置，不重复领
- P0 586/587：Helium可只读公开26归档做依赖矩阵与真实入口差异；原586私有11工具首阶段及587已确认三种回归不重领、没有原件不得冒用。把可共用的一次实际构件源/命令/资源与既有验收入口关联，跨域共同真实运行后才允许归并。真实必要API及依赖差异，而非额外平台。
- P1 613：已归档累积EDITOR覆盖旧5包，两处正文确认完全相同，仅共享视图导出差异；独立测试旧createEditInput与新手动手势实际同一视图参数、共同源权威与独立事务边界。实际5正8反含误复用旧token、跨源状态、错误viewport、取消后外部撤销；联合6正8反，真实多件/双楼隔离，不把两套事务简单合成一个。只补未验交叉范围。
- P1 570/573：复用真实loader与现有ESM入口，在真实浏览器和Node各检查同一环境中的解析目标、constructor identity、实际aCol和seven arrays同源，双URL或误加载异版本明确失败；跨环境只比来源/行为，不要求对象同一。缺浏览器/原生GPU标WAIT。不要新造fake loader。
21页邮件按cursor检查无新回件；日期截至09:20，未派重复任务。5h60%/周94%已核（09:16），未启新的高模，等待Helium真实前置。产品main不变。
