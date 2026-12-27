# 北京12:10 六项P1 R2独立复验
7件原件字节准确；6/6 SHA256、独立树及逆向均匹配；真实Node24/Three r180仓内loader，6/6独立、6/6联合原测试，联合tree395cdee7ce4955e680c9b235ce8a60dd0d08eb69。真实再加588、590联合tree8289d178d3ae5ea7e738d6ad213e2ba14c9b556c，8/8原测试通过；实调seed11 nw_01的588 height groundH8，620输出floor0.y1=8.16，25 shell pieces。实际仍显示工具，非通行/碰撞/生产/GPU。
- 615 PREP_REVIEWED 限真实有效凸轮廓与明确拒绝/路由：历史五点共线直传已COLLINEAR_VERTEX拒；非法holes被拒，凸/凹分路保留。洞口泛形仍未支持。
- 616 PREP_REVIEWED 限真实合法棱柱：旧NaN origin回归过，真实U/L凹分输出，宿主ID和有限缓冲限定；不代表任意材质或有孔多边形支持。
- 617 PREP_REVIEWED 限真实合法矩形墙片/矩形洞口：旧NaN origin被拒，真实bake有限；原楼体core仍不自动通行。
- 619 REVISE 旧跨楼拒绝修复，但真实generateBuilding返回无seed/lotId/hostId字段（有id/spec/parts），同一lot nw_01；把generateBuilding(lot,17)传给seed11的extractApertureHostFrame实际返回成功sourceRev 8cfa45dc001ba5fb、memberId nw_01/gf/front/doorTransom。必须由真实生成/编辑版本绑定，不接受缺seed元数据的跨seed传入。只修当前接口，保留已证局部坐标。
- 620 REVISE 旧588改高失配已修（实调8.16）；但给真实seed11 building+显式spec={...building.spec,groundH:NaN}，fabs差比较绕过，floor0.y1=NaN，shellParts非有限。显式spec字段全有限与范围/内层几何、宿主版本绑定；不得用单测通过冒充联合。
- 621 PREP_REVIEWED 限显示材质层和共享内部面：旧NaN origin入口拒绝、明确zeroCoincidentFaces=false、sharedInterfaces有信息；不声称内层面已消除或生产渲染无闪烁。
4有限通过、2精准REVISE；保留未改旧8项状态。不是批准main。
