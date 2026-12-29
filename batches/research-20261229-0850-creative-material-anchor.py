import sys,json
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=sys.argv[2],headless=True,args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--disable-background-networking'])
 p=b.new_page(viewport={'width':1280,'height':800})
 errors=[];external=[]
 p.on('pageerror',lambda e:errors.append(str(e)))
 p.on('request',lambda r:external.append(r.url) if not r.url.startswith(('file:','data:')) else None)
 p.route('**/*',lambda r:r.continue_() if r.request.url.startswith(('file:','data:')) else r.abort())
 p.goto(Path(sys.argv[1]).resolve().as_uri());p.wait_for_function("document.querySelector('#parts').length===7")
 r=p.evaluate("""async()=>{
 const m=await import('corner/tools/creative_corner/app.mjs'),T=await import('corner/web/vendor/three/build/three.module.min.js');
 const {ManualPartTransactionPort:P}=await import('corner/research/vw_636/manualPartTransaction.mjs');
 const {bakeCreativeParts:bake}=await import('corner/tools/creative_corner/creative_material_consumer.mjs');
 const renderer=m.renderer,gl=renderer.getContext(),before=m.board.list(),rev=m.board.revision;
 const orig=m.city.blockBatches[0].mesh.material,diag=orig.clone(),calibration=orig.clone();
 const needle='gl_FragColor=vec4(finishCol(col,wp),1.);';
 if(diag.fragmentShader.split(needle).length!==2)throw Error('wrong shader source');
 diag.fragmentShader=diag.fragmentShader.replace(needle,'gl_FragColor=vec4(s.alb,1.);');diag.needsUpdate=true;
 calibration.fragmentShader=calibration.fragmentShader.replace(needle,'gl_FragColor=vec4(vC,1.);');calibration.needsUpdate=true;
 const scene=new T.Scene();scene.background=new T.Color(0xaaa6a0);
 const cam=new T.OrthographicCamera(-1.6,1.6,1.2,-1.2,.05,20);
 const w=512,h=384,rt=new T.WebGLRenderTarget(w,h),originalTarget=renderer.getRenderTarget();
 const eq=(a,b)=>a.length===b.length&&a.every((v,i)=>v===b[i]),six=(a,b)=>['position','normal','aCol','aUv','aSem','index'].every(k=>eq((k==='index'?a.geometry.index:a.geometry.attributes[k]).array,(k==='index'?b.geometry.index:b.geometry.attributes[k]).array));
 const rows=[],axis=[];
 function build(role,c,width=2,height=1.6){let p=new P('probe');p.create({id:'probe/part',role,color:({wood:0xb08455,tile:0xad674c,metal:0x287c7a,concrete:0xe0ddd2})[role],origin:[0,0],widthM:width,height,depthM:.12,baseY:0,yawRad:0,construction:c});return p;}
 function capture(g,mat,dx=0,dz=0,cy=.8){const mesh=new T.Mesh(g.geometry,mat);scene.add(mesh);cam.position.set(dx+1,cy,5+dz);cam.lookAt(dx+1,cy,dz);cam.updateMatrixWorld();renderer.setRenderTarget(rt);renderer.render(scene,cam);const a=new Uint8Array(w*h*4);renderer.readRenderTargetPixels(rt,0,0,w,h,a);scene.remove(mesh);return a;}
 function diff(a,b){let n=0,max=0,sum=0;for(let y=70;y<310;y++)for(let x=105;x<407;x++){let i=(y*w+x)*4,d=Math.max(...[0,1,2].map(k=>Math.abs(a[i+k]-b[i+k])));if(d)n++;max=Math.max(max,d);sum+=d;}return {n,max,mean:sum/(240*302),samples:240*302};}
 for (let [role,c] of [['wood','solid'],['wood','slats'],['tile','runningBond'],['metal','solid'],['concrete','precast']]){
  let p=build(role,c),old=p.get('probe/part'),r=p.revision,head=p.historyHead,A=bake([old.part]);m.city.update(cam,0);for(let mat of [diag,calibration])for(let k of Object.keys(orig.uniforms))mat.uniforms[k].value=orig.uniforms[k].value;
  const d=p.previewMove(old.id,{dxM:.173,dzM:.237,dyM:0},{expectedRevision:r,expectedVersion:old.version}),pre=p.revision===r&&p.get(old.id)===old,B=bake([d.part]);
  d.commit();const BB=bake([p.get(old.id).part]);
  const originalA=capture(A,orig),originalB=capture(BB,orig,.173,.237),albedoA=capture(A,diag),albedoB=capture(BB,diag,.173,.237),calA=capture(A,calibration),calB=capture(BB,calibration,.173,.237);
  p.undo({expectedRevision:p.revision,expectedHead:p.historyHead});const A2=bake([p.get(old.id).part]),originalA2=capture(A2,orig),albedoA2=capture(A2,diag),g=A.geometry,hg=BB.geometry;
  const uvA=g.attributes.aUv.array,uvB=hg.attributes.aUv.array;let uvChanged=0,uvMax=0;
  for(let i=0;i<uvA.length;i++){let z=Math.abs(uvA[i]-uvB[i]);if(z>1e-6)uvChanged++;uvMax=Math.max(uvMax,z);}
  rows.push({role,c,pre,noMutationHead:head===p.historyHead,identityRestored:p.get(old.id).part===old.part,childIdsSame:JSON.stringify(A.children.map(x=>x.childId))===JSON.stringify(BB.children.map(x=>x.childId)),children:A.totalChildren,previewCommitSix:six(B,BB),abaSix:six(A,A2),actualABA:eq(originalA,originalA2),albedoABA:eq(albedoA,albedoA2),uvChanged,uvTotal:uvA.length,uvMax,constantColorControl:diff(calA,calB),actual:diff(originalA,originalB),albedo:diff(albedoA,albedoB),gl:gl.getError()});
  for(let item of [A,B,BB,A2])item.geometry.dispose();
 }
 for(let role of ['wood','metal','tile']){
  const seq=[2.09,2.11,2.09],res=[];
  for(let height of seq){const p=build(role,'solid',2,height),q=bake([p.get('probe/part').part]),g=q.geometry;const pos=g.attributes.position,uv=g.attributes.aUv,n=g.attributes.normal;let samples=[];for(let i=0;i<pos.count;i++)if(n.getZ(i)>.99){samples.push({x:pos.getX(i),y:pos.getY(i),u:uv.getX(i),v:uv.getY(i)});}
   let low=samples.find(x=>x.x===Math.min(...samples.map(z=>z.x))&&x.y===Math.min(...samples.map(z=>z.y))),right=samples.find(x=>x.x>low.x&&x.y===low.y),up=samples.find(x=>x.x===low.x&&x.y>low.y);
   res.push({height,duAlongX:(right.u-low.u)/(right.x-low.x),dvAlongX:(right.v-low.v)/(right.x-low.x),duAlongY:(up.u-low.u)/(up.y-low.y),dvAlongY:(up.v-low.v)/(up.y-low.y)});q.geometry.dispose();}
  axis.push({role,res});
 }
 renderer.setRenderTarget(originalTarget);rt.dispose();diag.dispose();calibration.dispose();m.city.update(m.camera,0);renderer.render(m.manual.parent,m.camera);
 return {w,h,rows,axis,appUnchanged:m.board.revision===rev&&before.every(x=>m.board.get(x.id)===x)};
 }""")
 r.update(errors=errors,external=external);print(json.dumps(r,ensure_ascii=False,indent=2));b.close()
