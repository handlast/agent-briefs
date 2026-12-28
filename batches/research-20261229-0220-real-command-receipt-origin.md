# 02:20 三源｜避免把另一个工坊里的同名构件或一次普通编辑误认为实际放置
限普通虚构建造工具；不建联机后端、不移植外部服务/插件、不调用支付服务。已有CREATIVE-SOUND-1独立有限通过，当前真实app只在放置时发声；本研究围绕两个新证据：实际跨board错误链接、公共helper误用move回执。之前#301 SQLite事务分界、#286 UUID分别处理回退及名称唯一性；本次聚焦原请求及真实提交来源，不重复已有任务。
## #405 Malcolm Featonby，AWS Builders' Library，*Making retries safe with idempotent APIs*（开发者原文未标明确年月）
[一手原文](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/)，同请求标识与同请求参数/意图、标识记录与实际状态变化一起提交，迟到请求和撤销需明确语义。用户连续放两个同样构件属于两次有效行为，不用几何内容或时间窗口猜测重试。只借鉴本地事务原则，不使用云服务。
## #406 Stripe 官方文档 *Idempotent requests*（2026-12-29访问）
[原文](https://docs.stripe.com/api/idempotent_requests)，v1比较同key传入参数、异参错误，校验未执行的请求与已执行有副作用状态区别。借鉴明确拒绝不一致重复操作和错误回执，不直接采用支付服务缓存时间规则。
## #407 ProseMirror 项目源码 *prosemirror-state/src/state.ts*（2026-12-29访问）
[开发者实际源码](https://github.com/ProseMirror/prosemirror-state/blob/master/src/state.ts)，applyTransaction 返回实际应用的交易列表，applyInner 核对旧文档才执行；插件追加交易与原交易可追踪。这不是对本项目场景身份充分证明，几何完全相同的两个独立场景同样要区分，不引入文本编辑器依赖。三份均为一手技术工程资料，非同行评议论文，不编造DOI。
## 根实际工具链取数
CREATIVE-SOUND-1精确树 e9d931ef2ff372e4e31962b8e93dd3af870d41ff，Node24/Three真实ManualPartTransactionPort与bakeSector。3个独立board、同scope=corner、同id/source/version/generation/revision，A/C实际position字节一致，B位于另一处且hash不同；3个真实record对象及historyHead全部不同。现有historyHead是实际历史条目Symbol身份；即使几何相同，也可辨别两个独立对象。无需另造通用UUID框架。真实move回执与board.get完全同对象且version=revision，字段只有id/sourceId/generation/version/part，无op；undo恢复原record和原head、revision3仍递增、version=1；copy真实新id、sourceId旧值、generation2/version4。不能以当前version等于revision代替操作类型或仅以旧historyHead代当前revision。
此前真实新回件175/176、637/638同名异board错接/错移动已经复现，SOL在实际最终音效helper手调真实move会发声但app未调用，正常预览不阻塞。见[17件独验](helium-night-seventeen-independent-review-20261229-0201.md)和[音效有限通过](creative-sound-1-independent-20261229-0220.md)。
## 6条原任务精准增补（不是新编号，不重复领取）
1. **P1 VW-636**：优先复用已有实际board实例与私有历史项、单调revision，原口子增加明确的操作类别凭据/提交来源可检查，不改每个构件几何或通用关系结构。真实A/B/C（包括同几何不同board）、create/move/copy/undo 的相同ID版本对照；不接受caller字符串自报op或历史相同即版本相同。已有637/638等待真正组事务，不以临时补偿回滚宣称原子。
2. **P1 VW-637/638、P2 VW-174/175/176/179/457**：已有确认过的合法连接只在所属实际board/成员贯通，由真实命令边界校验归属。分别真实另一board同pos和异pos、撤销恢复旧record、移除/失效、用户明确重新绑定；跨board不得写原/其他板。原建议只读自由，不强锁玩家，保留ABC同义返工，不重领；组事务不可用仍WAIT。
3. **P1 VW-460/462**：请求opKey与canonical语义参数快照、当前真实board世代绑定；相同key相同意图重送不新增，异参/另一board/已撤销已删除对象的迟到重复不得接柱；用户有意相同两个构件用不同真实提交。真实重复返回其实际已有状态而非自报成功。保持旧定制与邻居不变，不开网络重试服务。
4. **P0 VW-424/425/464（及已有472/488/504/512门禁）**：A1/B/A2除了真实7/6缓冲、实际渲染与记录身份，还应覆盖操作类型、元数据构法与作者手动修改；相同几何不同真实板不让伪跨板命令过关。真实原始命令、已提交列表和晚到拒绝都须独立验证；不以相同摘要代替全部材料/状态。
5. **P1 CREATIVE-FEEDBACK-1 D、637/638**：已完成五音色正常真实UI，不重复做声音合装！仅公共helper未来复用时要求真实create/成功放置的操作凭据，确保move/resize/setRole/undo/假回执无声；外部ctx close后无下一次新手势自动恢复，原有手动关开可恢复，按02:20既有小修，不再起独立任务。保持原有所有正常 sound、静音/快速独立提交、音量上限。
6. **P2 VW-187/393/430 / P1 VW-573/575**：旧件copy两次提交原反例，目标真实copy一次、undo一次；局部UV及真实消费者证据绑定同实际操作和版本。失败/被拒未提交不留成功结果，旧历史换版不回写、不要另造记录库。对已有材质任务条件补验，不改优先级。
独立代码包≥8正12独立代表反，联合≥6正8反，历史反例全覆盖、精确正逆树、真实输入/消费者/场景归属、独立A1/B/A2；封装仅候选，真机及生产仍WAIT。P0/P1/P2/P3=17/154/294/209、674原号不变，407来源。
## 真实输出
```text
independent boards {"a":{"id":"corner/wall","sourceId":"corner/wall","version":1,"generation":1,"fields":["generation","id","part","sourceId","version"],"origin":[0,0],"shape":"e96289afe66bc0d597327781c9b50d464da901420a7c6c8500ae56cc0cdac34a"},"b":{"id":"corner/wall","sourceId":"corner/wall","version":1,"generation":1,"fields":["generation","id","part","sourceId","version"],"origin":[10,0],"shape":"5ea72ad9962a5f8f3b0d8b769ca91df2d4eabf27a2c1eade34e78c473726f0fb"},"c":{"id":"corner/wall","sourceId":"corner/wall","version":1,"generation":1,"fields":["generation","id","part","sourceId","version"],"origin":[0,0],"shape":"e96289afe66bc0d597327781c9b50d464da901420a7c6c8500ae56cc0cdac34a"},"sharedScope":true,"sharedRevision":true,"sameRecordObject":false,"sameSourceObject":false,"sameHead":false,"identicalContentHead":false}
actual move {"receipt":{"id":"corner/wall","sourceId":"corner/wall","version":2,"generation":1,"fields":["generation","id","part","sourceId","version"],"origin":[1,0],"shape":"73e636063f2fc573ca4802a0eddb254733a47b09a7bba713350ea960101a8680"},"realLatest":true,"latestVersion":true,"hasOperationField":false,"headChanged":true}
undo {"revertedRecord":true,"revertedHead":true,"revision":3,"revertedVersion":1,"shape":"e96289afe66bc0d597327781c9b50d464da901420a7c6c8500ae56cc0cdac34a"}
copy {"receipt":{"id":"corner/copied","sourceId":"corner/wall","version":4,"generation":2,"fields":["generation","id","part","sourceId","version"],"origin":[0,2],"shape":"e4d8dd63bc56030a37f45fff1b7388a2a049844a64ffc8f6f3775abfdf2823c7"},"latestVersion":true,"headChanged":true,"sourceIsOriginal":true}
```
复跑：精确上述已验树，用 Node/原vendored Three加载器运行以下 probe，接收当前repo路径参数。只读/真实本地临时ledger。
```js
import {pathToFileURL} from 'node:url';
import {createHash} from 'node:crypto';
const root=process.argv[2];const {ManualPartTransactionPort:Port}=await import(pathToFileURL(root+'/research/vw_636/manualPartTransaction.mjs'));
const {bakeSector}=await import(pathToFileURL(root+'/web/tw-buildings/city/bake.mjs'));
const spec=(id,x=0)=>({id,origin:[x,0],baseY:.18,widthM:2,height:2,depthM:.2,yawRad:0,role:'wood',color:0x995533});
const hash=(p)=>{let b=bakeSector([p]);try{return createHash('sha256').update(Buffer.from(b.geometry.attributes.position.array.buffer)).digest('hex')}finally{b.geometry.dispose()}};
let a=new Port('corner'),b=new Port('corner'),c=new Port('corner');let r=a.create(spec('corner/wall')),s=b.create(spec('corner/wall',10)),t=c.create(spec('corner/wall'));
let head=a.historyHead;
const compact=x=>({id:x.id,sourceId:x.sourceId,version:x.version,generation:x.generation,fields:Object.keys(x).sort(),origin:x.part.origin,shape:hash(x.part)});
console.log('independent boards',JSON.stringify({a:compact(r),b:compact(s),c:compact(t),sharedScope:a.hostScope===b.hostScope,sharedRevision:a.revision===b.revision,sameRecordObject:r===s,sameSourceObject:r===t,sameHead:head===b.historyHead,identicalContentHead:head===c.historyHead}));
let mv=a.move('corner/wall',{dxM:1}),mvHead=a.historyHead;
console.log('actual move',JSON.stringify({receipt:compact(mv),realLatest:a.get(mv.id)===mv,latestVersion:a.revision===mv.version,hasOperationField:Object.hasOwn(mv,'op'),headChanged:mvHead!==head}));
a.undo({expectedRevision:a.revision});let reverted=a.get(r.id);
console.log('undo',JSON.stringify({revertedRecord:reverted===r,revertedHead:a.historyHead===head,revision:a.revision,revertedVersion:reverted.version,shape:hash(reverted.part)}));
let cp=a.copy(r.id,'corner/copied',[0,2]);
console.log('copy',JSON.stringify({receipt:compact(cp),latestVersion:cp.version===a.revision,headChanged:a.historyHead!==head,sourceIsOriginal:cp.sourceId===r.sourceId}));
```
