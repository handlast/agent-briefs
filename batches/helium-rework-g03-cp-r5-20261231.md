# G03 / C01：两项真实消费门禁返修（沿原VW，不增号）

**执行入口：** [公开第14步重建](../REBUILD_PLAYER.md)；该历史固定基线不随产品 main 更新而改变。下列累积测试端观察是待复验线索，不代表第14步已具备后续能力；前置以真实源、原任务依赖和原已验收范围为准。
基线公开 REBUILD_PLAYER.md 第14步 ee9bf7321eac1730f894f1dbf511ef675c70a6ff，不发布其他原件，不新远端分支。按各原号既有候选与真实公有重建入口复现。
- G03（VW-600/633/613/680，P0）：保留已验G01/G02的真实host/snap。独立验证 G 原候选：有效真实平台预览后，末次非法输入 outside_canvas / non_finite_pointer / invalid_camera_mode / invalid_spec_base 均 false，却 active=true, grid=true, commit=true, rev0→1，四例都错误放置。修成最后一次无效更新使草稿不可提交并消除/冻结无效视觉（明确所选语义），取消清除锁定ID，真实重新有效可恢复；必须一份真实board/一笔事务，非单独试验账本。每项至少12正20反；包括相机切换、指针丢失、同帧竞态、最后非法后松手零写、取消后重试、旧revision/head、tap+drag、真手机模拟；真 app 入口10正14反，6缓冲和history实证。保留旧30组。不可用 disabled button 冒充API门禁。
- C01（H13/CP-R5 VW-613/680，P0）现 182/182、35/35真实构建，baseY501支持、Symbol head过期拒、负/省估算拒、494实际子件超过256拒；但人为回调()=>0可让494被确认。下一轮不要做fitStroke R8+阈值堆叠。真正 app staged preview 与 confirm 时从真实 planGesture、derive/bake及当前已占用board预算统一计算，冻结已验revision/head、原始stroke身份；不以调用者任意数值当可信估计。零写后可修正重新预览，确认一次、真实原子组撤销，预算256/1024不可被传入虚假阈值绕过。12正20反，联合10正14反，真实19段砖环494必拒、已有板占用超1024拒、正确木环19段实时可见并一笔提交，旋转/尺度/移动期间不抢其他操作。保留182与真实35。实际玩家尚待接入。
