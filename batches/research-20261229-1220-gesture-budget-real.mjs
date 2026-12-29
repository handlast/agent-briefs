import {pathToFileURL} from 'node:url';
import {resolve} from 'node:path';
const checkout=process.env.VW_CHECKOUT||process.cwd();
const {buildManualPartFromSpec,ManualPartTransactionPort}=await import(pathToFileURL(resolve(checkout,'research/vw_636/manualPartTransaction.mjs')));
const {bakeCreativeParts,validateCreativeCandidate,MAX_PARENT_CHILDREN,MAX_BOARD_CHILDREN}=await import(pathToFileURL(resolve(checkout,'tools/creative_corner/creative_material_consumer.mjs')));
const recipes=[['wood','slats'],['tile','runningBond'],['concrete','precast'],['metal','openFrame'],['glass','glazedFrame']];
function spec(id,role,construction,w,h,origin=[0,0],yawRad=0){return {id,role,construction,widthM:w,height:h,depthM:.16,origin,yawRad,color:0x9e988e,baseY:0};}
function output(g){return {children:g.totalChildren,tri:g.geometry.index.count/3,vertices:g.geometry.attributes.position.count,bytes:[...new Set([...Object.values(g.geometry.attributes),g.geometry.index].map(a=>a.array.buffer))].reduce((s,b)=>s+b.byteLength,0),colorAlias:g.geometry.attributes.color===g.geometry.attributes.aCol};}
const rows=[];
for(const [role,construction] of recipes)for(const width of [1.8,4,8,10,12,16,24])for(const h of [2.4,3.2]){
 let one={role,construction,width,height:h};try{
 let p=buildManualPartFromSpec(spec('w',role,construction,width,h));
 let b=bakeCreativeParts([p]);Object.assign(one,output(b));b.geometry.dispose();one.status='ok';
 }catch(e){one.status='rejected';one.error=e.message;}rows.push(one);
}
const loops=[];
for(const [role,construction] of recipes)for(const w of [4,8,10,12,16])for(const h of [2.4,3.2]){
 const row={role,construction,width:w,height:h};
 const specs=[spec('s0',role,construction,w,h,[w/2,0],0),spec('s1',role,construction,w,h,[w,w/2],-Math.PI/2),spec('s2',role,construction,w,h,[w/2,w],Math.PI),spec('s3',role,construction,w,h,[0,w/2],Math.PI/2)];
 const board=new ManualPartTransactionPort('probe'),pre=board.revision,empty=bakeCreativeParts([]);
 try{
 const parts=specs.map(buildManualPartFromSpec);
 row.individuallyValid=parts.map(p=>{try{return validateCreativeCandidate(p,empty)}catch(e){return e.message}});
 row.sumIfAllValid=row.individuallyValid.every(n=>typeof n==='number')?row.individuallyValid.reduce((a,b)=>a+b,0):null;
 try{let b=bakeCreativeParts(parts);row.joined={status:'ok',...output(b)};b.geometry.dispose()}catch(e){row.joined={status:'rejected',error:e.message}}
 }catch(e){row.error=e.message}
 row.boardUnchanged=board.revision===pre&&board.list().length===0;empty.geometry.dispose();loops.push(row);
}
const extra=[];
for(const [n,w,h,preW] of [[6,8,2.4,0],[5,8,3.2,0],[4,8,3.2,4],[4,8,2.4,4]]){
 const board=new ManualPartTransactionPort('probe');
 if(preW)board.create(spec('probe/existing','tile','runningBond',preW,2.4,[40,40],0));
 const before=board.list(),rev=board.revision,head=board.historyHead,base=bakeCreativeParts(before.map(x=>x.part));
 let R=w/(2*Math.sin(Math.PI/n)),pts=Array.from({length:n},(_,i)=>[R*Math.cos(2*Math.PI*i/n),R*Math.sin(2*Math.PI*i/n)]);
 let parts=pts.map((p,i)=>{let q=pts[(i+1)%n];return buildManualPartFromSpec(spec('probe/edge'+i,'tile','runningBond',Math.hypot(q[0]-p[0],q[1]-p[1]),h,[(p[0]+q[0])/2,(p[1]+q[1])/2],-Math.atan2(q[1]-p[1],q[0]-p[0])));});
 let row={n,w,h,baseChildren:base.totalChildren,individual:parts.map(p=>{try{return validateCreativeCandidate(p,base)}catch(e){return e.message}})};
 row.combinedChildrenIfNoLimit=base.totalChildren+row.individual.reduce((s,v)=>s+(typeof v==='number'?v:0),0);
 try{let b=bakeCreativeParts([...before.map(x=>x.part),...parts]);row.combined={status:'ok',...output(b)};b.geometry.dispose();}catch(e){row.combined={status:'rejected',error:e.message};}
 row.boardUnchanged=board.revision===rev&&board.historyHead===head&&before.length===board.list().length&&before.every(x=>board.get(x.id)===x);
 base.geometry.dispose();extra.push(row);
}
console.log(JSON.stringify({MAX_PARENT_CHILDREN,MAX_BOARD_CHILDREN,rows,loops,extra},null,2));

