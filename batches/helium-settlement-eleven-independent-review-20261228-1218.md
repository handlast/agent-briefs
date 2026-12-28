# 12:18 聚落两批11份补丁独立复核

两封11:51返回实际11个patch + 2 txt，共94300B，全部patch SHA/字节与回执报告一致。报告1 SHA6275c3fe0e48fa7a9f15eb956ec2fdbedeead58f43c46973405948007a6b26a7，报告2 SHAab2a48af26bdbbc0d4e12614be8306c06dc339cdec5e11dd218a643ccdd0e756；原件保存在授权回执，不公开邮件/原附件。固定 product main c24d267347167d932f0bc8b84139ff7ddfd53852/tree031f1e56c44b5c59385326641c1f3e8a7841e388。静审新增tools/tests、真实Node24.24.0逐份应用与逆回11/11，批1树0b894c7eeeb281200d72c001146a95d14620e379，批2树ea4a0fce6e30672c73564925bb91ef45be6c9d31，总树075895ef2c7417e3ad0407ac3c2b4a5da86dac4c；11份原20测均过，220/220，双批/全量精确回退，工作树clean。仅联合应用+原测试，不是真实跨模块体验。

| VW | 实际tree | 原测试 | 独验结论 |
|---|---|---|---|
| 223 | ec7156e68853019bde619ee5ea5f925fa767d4fd | 20/20 | REVISE |
| 224 | 0b35405b98f607e667d4852c7e02c7406e374088 | 20/20 | REVISE |
| 225 | ce24952b894799e977ff81de23154c8104bbe132 | 20/20 | PARTIAL |
| 227 | b4ec71168e943fbc928426d1a989132780b130cb | 20/20 | PARTIAL |
| 465 | 28f8cd82a66cc9bb338fd0ca3cc11b1ad8b282e8 | 20/20 | REVISE |
| 660 | 9f94f5cf0b804106b1de7c26460317d9dfb54bb2 | 20/20 | REVISE |
| 664 | 806150777218ee74047ec6bf2efc47882ed3fd9b | 20/20 | REVISE |
| 673 | 8671655dc3236285513d5a1321115747063a4aa7 | 20/20 | REVISE |
| 676 | e7a530dca7d396f6d135e5500d1ce75d0af3e9de | 20/20 | PARTIAL |
| 677 | c70c11b82be6de254263e8f389628b9af8d65c17 | 20/20 | REVISE |
| 678 | c20100522b5d1b240c16ea810c7ffc3801468551 | 20/20 | PARTIAL |

## 独立反例/真实消费者
- **VW-223 REVISE**：旧非有限采样/长度拒；两个不同真673源接于(2,0)，两段均ATTACHED，却端点高程-1.252017356与-1.836571102，约0.585m断层。新候选只是单线检查，缺真实共享sourceId/完整版本及连续路图；前版可保，停独立重写。
- **VW-224 REVISE**：真实交点参数修复可保；同层共线重叠(0,0)-(4,0)与(2,0)-(6,0)仍ok collinear，独立路对不等完整拓扑；前版也有岛顺序问题，统一图上解决。
- **VW-225 PARTIAL**：重复点/null拒，但不同顶点非零面积自交[[0,0],[5,4],[0,4],[2,0]]仍ok area6；此备选比11:53较完整轮廓内核退化，不替换旧PARTIAL，不重新封装。
- **VW-227 PARTIAL**：双向重复旧修，但合法不同边(a|b,c)与(a,b|c)同键，实际2边被算1边、重复1；此备选比旧JSON无歧义键退化，不替换旧PARTIAL。
- **VW-465 REVISE**：真实地块字段数值校验与基线取数保留；nw_99接受，真实nw_01平移1000m且expectedIds含旧ID仍ok；bindDistrictLots(NaN,100)输出ok/count30，真实输入参数被截断。上一版部分校验更强，后续一份真实记录/路网、同一版源索引。
- **VW-660 REVISE**：leading-zero、多种错 seed 元数据与未知类型修；真实mansion楼型被拒，未知styleVersion v999被接纳；options.a=[NaN,undefined]静默存成[null,null]，嵌套对象可修改冻结后配方，用户文字seed交673直接报错。仅保有用64位配方内核，实际生成器与六风格注册待统一。
- **VW-664 REVISE**：早餐摊恢复，但自报nw_99/gf/front/door7+sourceRef grammar.mjs、99m尺寸，仍匹配成功；现有真实shopfront的26个首层正立面构件未提供自报字段，实际匹配0。保目录候选而非真实宿主工具；需要665实际source记录/匹配，不用字符串黑名单冒充来源。
- **VW-673 REVISE**：新64位实际比旧好：11/4294967307及旧碰撞37868/45357四seed在(0,0)都不同。不同baseY0和5却同sourceId，两个flat跨world、同一对象、伪造NaN单点均被seam判ok；输入配方文字种子不兼容660。需要统一真实source/配方版本，包括高度参数和区块身份，不再造第三种高度。
- **VW-676 PARTIAL**：真实11/23/47×30用途数据可保，分别公共绿地2/4/2、市场3/1/2；但11与4294967307用途逐项相同，假地块/任意sourceRef可过；seed11标public_green的sw_01实际generateBuilding仍334件含core。仅离线用途数据PARTIAL；实地表/非建造地块和同源规划消费者待631。
- **VW-677 REVISE**：有共享构件候选清单，真实seed23 lot0菜园正位于已生成nw_01实心core中心(-19.6540779568,-17.2)，却ok；1000m宽深且y50的悬空样本也ok。须通过真实占用/地表/尺寸与跨源身份读现有构件，不能只验证中心点或信布尔标记。
- **VW-678 PARTIAL**：真实sources.json lakeside_cottage共143格、water24/foundation35/path_stone5，gable_inn_2f共143格无水；确切资料可保PARTIAL。桥不存在，仍收任意invented-bridge、imaginary-road且自报连接/版本，不能称桥梁校验通过；等待实际同源图/水陆边界，P2资料仅此。

## 收敛计划与保留范围
7项需定向处理；4项PARTIAL，其中225/227保留11:53原版的较完整有限内核，676/678保留实际资料与数据。当前最重要不是再拆单个验证器：已有数个同功能变体，应以真实seed recipe+统一terrainSource+路图数据+现有planDistrict/generateBuilding/buildStreetscape消费最小切片聚合。先让一条坡街相邻两个真实建筑使用共享地面，再让一个明确公共地块不产生实心core而产生可见合法地表；实际入口是门窗/地块边界关系，庭院通过真实几何占用避免塞进实体。依赖未接不冒充落地；631/674/675/679及完整双Demo仍WAIT。当前5h29%周89%、不启动高模。不同候选名称不是验收状态，不重复派旧编号或自动合并产品main。等待实际材料成熟后由用户调度高级模型，不能为凑测试数另起工具。
