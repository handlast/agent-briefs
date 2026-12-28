import sys,json
from pathlib import Path
from playwright.sync_api import sync_playwright
html=Path(sys.argv[1]).resolve()
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=sys.argv[2],headless=True,args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--disable-background-networking'])
 p=b.new_page(viewport={'width':1280,'height':800},device_scale_factor=.5)
 errors=[];external=[]
 p.on('pageerror',lambda e:errors.append(str(e)))
 p.on('request',lambda r:external.append(r.url) if not r.url.startswith(('file:','data:')) else None)
 p.route('**/*',lambda r:r.continue_() if r.request.url.startswith(('file:','data:')) else r.abort())
 p.goto(html.as_uri());p.wait_for_function("document.querySelector('#parts').length===7")
 r=p.evaluate("""async()=>{
 const m=await import('corner/tools/creative_corner/app.mjs');
 const {ManualPartTransactionPort:P}=await import('corner/research/vw_636/manualPartTransaction.mjs');
 const {bakeCreativeParts:bake}=await import('corner/tools/creative_corner/creative_material_consumer.mjs');
 const original=m.board.revision, originalRecords=m.board.list();
 const bytes=g=>[...new Set(Object.values(g.attributes).map(a=>a.array.buffer).concat(g.index.array.buffer))].reduce((s,a)=>s+a.byteLength,0);
 const hash=g=>{let h=2166136261;for(const k of ['position','normal','aCol','aUv','aSem','index']){const a=k==='index'?g.index.array:g.attributes[k].array;for(const x of new Uint8Array(a.buffer,a.byteOffset,a.byteLength))h=Math.imul(h^x,16777619)}return(h>>>0).toString(16)};
 const make=(n,brick)=>{const p=new P('cost');for(let i=0;i<n;i++)p.create({id:'cost/'+i,role:brick?'tile':'wood',color:brick?0x995533:0xb08455,origin:[(i%16)*4,Math.floor(i/16)*4],widthM:2,height:2,depthM:.2,baseY:0,yawRad:0,construction:brick?'runningBond':'solid'});return p};
 const measurements=[],longTasks=[];let observer;
 if(PerformanceObserver.supportedEntryTypes.includes('longtask')){observer=new PerformanceObserver(l=>longTasks.push(...l.getEntries().map(x=>({start:x.startTime,duration:x.duration}))));observer.observe({type:'longtask'});}
 for(const [brick,n] of [[false,7],[false,28],[false,128],[true,4],[true,8],[true,12]]){
   const p=make(n,brick),old=p.list(),t0=performance.now(),A=bake(old.map(x=>x.part)),initialMs=performance.now()-t0;
   const id='cost/0', moveStart=performance.now();p.move(id,{dxM:.125},{expectedRevision:p.revision,expectedVersion:p.get(id).version});const editMs=performance.now()-moveStart;
   const current=p.list(),sameOthers=old.slice(1).every((x,i)=>x===current[i+1]);
   const sample=[],single=[];let B;
   for(let i=0;i<9;i++){await new Promise(r=>setTimeout(r,0));const t=performance.now();B=bake(current.map(x=>x.part));sample.push(performance.now()-t);if(i<8)B.geometry.dispose();
    const q=performance.now(),one=bake([p.get(id).part]);single.push(performance.now()-q);one.geometry.dispose();}
   const a2=bake(make(n,brick).list().map(x=>x.part));
   const one=bake([p.get(id).part]);const unique=g=>new Set(Object.values(g.attributes).map(a=>a.array.buffer).concat(g.index.array.buffer));
   const allNew=[...unique(B.geometry)].every(x=>!unique(A.geometry).has(x));
   const idxA=A.geometry.index.array,idxB=B.geometry.index.array;
   let changed=0;const ar=A.geometry.attributes.position.array,br=B.geometry.attributes.position.array;for(let i=0;i<ar.length;i++)if(ar[i]!==br[i])changed++;
   const eq=(a,b)=>a.length===b.length&&a.every((v,i)=>v===b[i]);
   measurements.push({brick,n,children:B.totalChildren,triangles:B.geometry.drawRange.count/3,initialMs,editMs,bakeMs:sample,singlePartMs:single,totalBytes:bytes(B.geometry),onePartBytes:bytes(one.geometry),sameOthers,allNew,positionScalarsChanged:changed,totalPositionScalars:ar.length,indexEqual:eq(idxA,idxB),normalEqual:eq(A.geometry.attributes.normal.array,B.geometry.attributes.normal.array),uvEqual:eq(A.geometry.attributes.aUv.array,B.geometry.attributes.aUv.array),aba:['position','normal','aCol','aUv','aSem'].every(k=>eq(A.geometry.attributes[k].array,a2.geometry.attributes[k].array))&&eq(idxA,a2.geometry.index.array),A:hash(A.geometry),B:hash(B.geometry),A2:hash(a2.geometry)});
   for(const v of [A,B,a2,one])v.geometry.dispose();
 }
 await new Promise(r=>setTimeout(r,0));if(observer)observer.disconnect();
 return{measurements,longTasks,sourceUnchanged:m.board.revision===original&&originalRecords.every(x=>m.board.get(x.id)===x),gl:m.renderer.getContext().getError(),userAgent:navigator.userAgent};
 }""")
 r.update(errors=errors,external=external)
 print(json.dumps(r,ensure_ascii=False,indent=2));b.close()
