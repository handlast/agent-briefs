import * as THREE from 'three';
import {pathToFileURL} from "node:url";
import {resolve} from "node:path";
const root=pathToFileURL(resolve(process.argv[2] ?? ".")+"/");
const {ManualPartTransactionPort: Port}=await import(new URL('research/vw_636/manualPartTransaction.mjs',root));
const {computePathWallOpeningIntervals}=await import(new URL('research/vw_177_path_opening/pathWallOpeningIntervals.mjs',root));
const {bakeManualWallWithOpenings, extractManualWallFrame}=await import(new URL('research/vw_657/manualWallOpeningAdapter.mjs',root));
const out=[];
for(const yaw of [0,.37,Math.PI/2]) for(const baseY of [0,2]) for(const x of [-1,0,1]){
 const b=new Port('manual'), rec=b.create({id:'manual/w',role:'concrete',color:0xaaaabb,widthM:4,depthM:.4,height:3,baseY,origin:[7,4],yawRad:yaw});
 const f=extractManualWallFrame(rec.part), c=Math.cos(yaw),s=Math.sin(yaw);
 const pt=(u,v,d)=>[f.panelOrigin[0]+c*u+s*d,baseY+v,f.panelOrigin[1]-s*u+c*d];
 const cross=[pt(x,0,-2),pt(x,0,2)].map(p=>[p[0],p[2]]);
 const rev=b.revision;
 const r=computePathWallOpeningIntervals(b,rec.id,{points:cross,widthM:.8,baseY:baseY+.4,heightM:1.4});
 const q=r.suggestions[0];
 const corrected={...q,u0:q.u0+f.width/2,u1:q.u1+f.width/2,v0:q.v0-baseY,v1:q.v1-baseY};
 const bake=opens=>bakeManualWallWithOpenings({board:b,hostId:rec.id,expectedVersion:rec.version,expectedRevision:rev,openings:opens,inner:{role:'wood',color:0x995533,thickness:.04},outer:{role:'tile',color:0x996633,thickness:.04},core:{role:'concrete',color:0xaaaaaa}});
 const ray=(ret,u,v)=>{const mesh=new THREE.Mesh(ret.sector.geometry,new THREE.MeshBasicMaterial({side:THREE.DoubleSide}));const h=new THREE.Raycaster(new THREE.Vector3(...pt(u,v,-2)),new THREE.Vector3(s,0,c),0,5).intersectObject(mesh,false).length;mesh.material.dispose();return h};
 const a=bake([]), baseline=ray(a,x,1);a.dispose();
 let wrong;try {const d=bake([q]);wrong={intended:ray(d,x,1),other:ray(d,x-2,1)};d.dispose()} catch(e){wrong={error:e.message}}
 const d=bake([corrected]);const correct={intended:ray(d,x,1),solid:ray(d,x===1?-1:1,1),lintel:ray(d,x,2.6)};d.dispose();
 out.push({yaw,baseY,x,raw:[q.u0,q.u1,q.v0,q.v1],corrected:[corrected.u0,corrected.u1,corrected.v0,corrected.v1],baseline,wrong,correct,unchanged:b.revision===rev&&b.get(rec.id)===rec});
}
console.log(JSON.stringify(out,null,2))
