# 09:50 三源：精确模块身份与轮廓/签名反例
复用09:44真实四回件返工，三份新的一手规范/官方实现文档，均与既有源去重，非性能论文。没有新增任务编号。
321. Node.js v24.24.0 [ECMAScript modules: URLs](https://nodejs.org/download/release/v24.24.0/docs/api/esm.html#urls)。按URL加载和缓存，带查询/片段的URL可对应不同入口模块记录；包装层不同不代表同一核心依赖的构造器不同。根基于真实vendored Three r180，query namespace !== canonical，BufferGeometry、Vector3构造器===，570原测试失败；应把URL政策、包装对象、核心类身份分开验证，不为此改vendor或全局loader。
322. T. Bray, P. Hoffman (2025 Aug), IETF RFC9839 [Unicode Character Repertoire Subsets](https://www.rfc-editor.org/rfc/rfc9839.html#section-4.1)（§2.2.1、3、4.1）。给数据格式定义可接受字符集合；孤立代理码不是合法Unicode scalar。签名必须先决定可逆码元编码还是拒绝孤立代理码，不能经UTF8替换误认不同对象一致。根539实际 Date vs {} 同SHA、稀疏Array(1)成功、不同孤立代理码同SHA；既有字符串边界处理保留，明确普通记录和密实数组、有限数值、循环/深度工作预算。
323. GEOS [IsValidOp API文档](https://libgeos.org/doxygen/classgeos_1_1operation_1_1valid_1_1IsValidOp.html)（当前3.16.0dev 文档，非宣称已有依赖）。默认拒绝相关自触环，造成区域断开的情形不能靠宽松规则豁免。根540两断开三角形被判单环、非相邻触边被接受；拓扑全节点遍历唯一与真实几何简单性需分别验证。保留旧预算修复，不为此引入新库或新验收平台。
上述来源支持570/539/540原号精准返工，不另发布新工具；537继续用真实边端点及有限校验。09:50新信21页仅最新已处理同一消息ID，无新增；主线c24d267、briefsf4adb5a、已有Astra唯一在途。用户要求Demo，立即[双演示里程碑](./demo-two-lanes-milestone-20261228-0950.md)，后续研究服务真实消费。
