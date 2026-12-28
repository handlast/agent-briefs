import {pathToFileURL} from 'node:url';
import {resolve} from 'node:path';
const root=pathToFileURL(resolve(process.argv[2]??'.')+'/');
const {ManualPartTransactionPort:Port}=await import(new URL('research/vw_636/manualPartTransaction.mjs',root));
const {extractWallWorldSegment}=await import(new URL('research/vw_174_contextual/relationEntry.mjs',root));
const {suggestConvexRoofFromWalls, verifyRoofGeometry}=await import(new URL('research/vw_473_roof_suggestion/convexRoofSuggestion.mjs',root));
const out=[];
for(const [w,d] of [[6,12],[6,6]]) for(const yaw of [0,.0001,.001,.37,Math.PI/4,Math.PI/2]) for(const overhang of [0,.4]){
 const board=new Port('manual'), c=Math.cos(yaw),s=Math.sin(yaw),origin=[7,4];
 const world=([x,z])=>[origin[0]+c*x+s*z, origin[1]-s*x+c*z];
 const local=([x,y,z])=>[c*(x-origin[0])-s*(z-origin[1]),y,s*(x-origin[0])+c*(z-origin[1])];
 for(const [id,o,width,angle] of [['n',[0,-d/2],w,0],['e',[w/2,0],d,Math.PI/2],['s',[0,d/2],w,0],['w',[-w/2,0],d,Math.PI/2]]) board.create({id:'manual/'+id,origin:world(o),widthM:width,depthM:.04,height:3,baseY:0,yawRad:angle+yaw,role:'concrete',color:0xaaaaaa});
 const before=board.list(),revision=board.revision;
 const segs=before.map(extractWallWorldSegment),jointGaps=[];
 for(let a=0;a<segs.length;a++){const b=(a+1)%segs.length;const A=segs[a],B=segs[b];jointGaps.push(Math.min(...[A.p0,A.p1].flatMap(p=>[B.p0,B.p1].map(q=>Math.hypot(p[0]-q[0],p[1]-q[1])))))}
 const roof=suggestConvexRoofFromWalls(board,before.map(r=>r.id),{slope:.5,overhangM:overhang});
 const verified=verifyRoofGeometry(roof);
 const vertices=roof.faces.flatMap(f=>f.vertices.map(local));
 const band=axis=>[Math.min(...vertices.map(v=>v[axis])),Math.max(...vertices.map(v=>v[axis]))];
 const slopes=roof.faces.map(f=>Math.hypot(f.normal[0],f.normal[2])/f.normal[1]);
 const ridge=roof.ridgePoints?.map(local)??[];
 const uniqueSlope=[...new Set(slopes.map(x=>+x.toFixed(6)))].sort((a,b)=>a-b);
 const expectedArea=(w+2*overhang)*(d+2*overhang);
 const independentArea=roof.faces.reduce((sum,f)=>{const [a,b,c]=f.vertices.map(local);return sum+Math.abs((b[0]-a[0])*(c[2]-a[2])-(c[0]-a[0])*(b[2]-a[2]))/2},0);
 const [u0,u1]=band(0),[v0,v1]=band(2);
 const actualOverhang=[-w/2-u0,u1-w/2,-d/2-v0,v1-d/2];
 out.push({w,d,yaw,overhang,closedMaxGap:Math.max(...jointGaps),status:roof.status,verified:verified.valid,kind:roof.ridgeKind,faces:roof.faces.length,ridge,reportedArea:roof.expectedFootprintArea,verifierArea:verified.sumAreaXZ,independentArea,expectedArea,slopes:uniqueSlope,actualOverhang,unchanged:board.revision===revision&&before.every(r=>board.get(r.id)===r)});
}
console.log(JSON.stringify(out,null,2));
