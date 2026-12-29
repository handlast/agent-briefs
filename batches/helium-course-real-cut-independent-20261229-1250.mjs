import {pathToFileURL} from 'node:url';
import {resolve} from 'node:path';
const root=process.env.VW_CHECKOUT,patch=process.env.VW_RECEIPT;
const get=(base,p)=>import(pathToFileURL(resolve(base,p)));
const {ManualPartTransactionPort:P,validateManualPartState}=await get(root,'research/vw_636/manualPartTransaction.mjs');
const {bakePanelFamily}=await get(root,'tools/creative_corner/material_panel_family.mjs');
const {bakeSector}=await get(root,'web/tw-buildings/city/bake.mjs');
const {solveCourseLayout}=await get(patch,'courseRemainderSolver.mjs');
const T=await get(root,'web/vendor/three/build/three.module.min.js');
const samples=[{tag:'below-opening',x:1.5,y:.24},{tag:'inside-opening',x:1.5,y:.35},{tag:'above-opening',x:1.5,y:.60},{tag:'beside-opening',x:.8,y:.35},{tag:'top-remainder',x:1.5,y:2.35}];
let rows=[];
for(let yaw of [0,.37,Math.PI/2]){
 let p=new P('wall');p.create({id:'wall/a',role:'tile',widthM:4,height:2.4,depthM:.12,baseY:2,yawRad:yaw,origin:[3,4],construction:'runningBond'});
 let wall=p.get('wall/a').part;
 const cfg={wallLengthM:4,wallHeightM:2.4,wallThicknessM:.12,unitWidthM:.45,unitHeightM:.22,mortarGapM:.01,capHeightM:0,openings:[{id:'op',xStartM:1,xEndM:2,yStartM:.26,yEndM:.54}]};
 const candidate=solveCourseLayout(cfg);
 // Independent mapping from candidate's local coordinates to real wall. Actual source identity and pose are retained;
 // no claim that this candidate is integrated. Build the candidate's output using current canonical validator and baker.
 let children=candidate.units.map((u,i)=>{let x0=wall.poly[0][0]+u.xStartM,x1=wall.poly[0][0]+u.xEndM,y0=wall.poly[0][1]+u.yBottomM,y1=wall.poly[0][1]+u.yTopM;return validateManualPartState({...wall,id:wall.id+'/derived/probe/'+i,poly:[[x0,y0],[x1,y0],[x1,y1],[x0,y1]],meta:{...wall.meta,widthM:x1-x0,height:y1-y0,baseY:y0}},{owner:'independent_course_probe'})});
 let candidateGeom=bakeSector(children,{owner:'independent_course_probe'}).geometry;
 let correct=bakePanelFamily(wall,{unitWidthM:.45,unitHeightM:.22,gapXM:.01,gapYM:.01,staggerFraction:.5,opening:{x0:-1,x1:0,y0:2.26,y1:2.54}}).geometry;
 function hits(g){let mat=new T.MeshBasicMaterial({side:T.DoubleSide}),mesh=new T.Mesh(g,mat);mesh.updateMatrixWorld(true);const ys=samples.map(s=>{let u=s.x-2,z=wall.z[1]+1,o=new T.Vector3(3+Math.cos(yaw)*u+Math.sin(yaw)*z,2+s.y,4-Math.sin(yaw)*u+Math.cos(yaw)*z),d=new T.Vector3(-Math.sin(yaw),0,-Math.cos(yaw));return new T.Raycaster(o,d,0,3).intersectObject(mesh).length});mat.dispose();return ys}
 let a=hits(correct),b=hits(candidateGeom);
 rows.push({yaw,sourceId:wall.id,courseCount:candidate.courseCount,bodyTop:Math.max(...candidate.units.map(x=>x.yTopM)),candidateChildren:children.length,candidateTriangles:candidateGeom.index.count/3,referenceTriangles:correct.index.count/3,declaredExceedsHost:candidate.exceedsHost,declaredMicroSliver:candidate.hasMicroSliver,samples:samples.map((s,i)=>({...s,referenceHits:a[i],candidateHits:b[i]})),actualBoardStill:p.revision===1&&p.list().length===1});correct.dispose();candidateGeom.dispose();
}
console.log(JSON.stringify(rows,null,2));

