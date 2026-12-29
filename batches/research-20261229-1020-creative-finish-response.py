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
 const orig=m.city.blockBatches[0].mesh.material,diag=orig.clone(),property=orig.clone();
 const needle='vec3 col=shadeUrban(s,Ng,N,wp);';
 if(diag.fragmentShader.split(needle).length!==2)throw Error('wrong original shader');
 diag.fragmentShader=diag.fragmentShader.replace(needle,'s.alb=vec3(.30); s.h=0.; N=Ng; '+needle);diag.needsUpdate=true;
 const output='gl_FragColor=vec4(finishCol(col,wp),1.);';
 property.fragmentShader=property.fragmentShader.replace(output,'gl_FragColor=vec4(s.rough,s.spec,s.metal,1.);');property.needsUpdate=true;
 for(let mat of [diag,property])for(let k of Object.keys(orig.uniforms))mat.uniforms[k].value=orig.uniforms[k].value;
 const scene=new T.Scene();scene.background=new T.Color(0x808080);scene.add(new T.AmbientLight(0xffffff,.65));
 const sun=new T.DirectionalLight(0xffffff,2);sun.position.set(0,2,6);scene.add(sun);
 const cam=new T.OrthographicCamera(-1.5,1.5,1.2,-1.2,.05,20);
 cam.position.set(0,.8,5);cam.lookAt(0,.8,0);cam.updateMatrixWorld();
 const w=384,h=308,rt=new T.WebGLRenderTarget(w,h),prev=renderer.getRenderTarget();
 const same=(a,b)=>a.length===b.length&&a.every((v,i)=>v===b[i]);
 const eqGeometry=(a,b)=>['position','normal','index'].every(k=>same((k==='index'?a.geometry.index:a.geometry.attributes[k]).array,(k==='index'?b.geometry.index:b.geometry.attributes[k]).array));
 const stats=(a,b)=>{let n=0,sum=0;const s=[0,0,0],t=[0,0,0];let c=0;for(let y=85;y<225;y++)for(let x=90;x<290;x++){let i=(y*w+x)*4,d=Math.max(...[0,1,2].map(k=>Math.abs(a[i+k]-b[i+k])));if(d>2)n++;sum+=d;c++;for(let k=0;k<3;k++){s[k]+=a[i+k];t[k]+=b[i+k];}}return {samples:c,changedGt2:n,meanMaxDelta:sum/c,aRGB:s.map(v=>v/c),bRGB:t.map(v=>v/c)};};
 function capture(g,mat){const mesh=new T.Mesh(g.geometry,mat);scene.add(mesh);renderer.setRenderTarget(rt);renderer.render(scene,cam);const a=new Uint8Array(w*h*4);renderer.readRenderTargetPixels(rt,0,0,w,h,a);scene.remove(mesh);return a;}
 const roles=['wood','tile','concrete','metal','paint','glass'],rows=[],sameColor={};
 let spec={id:'probe/part',color:0x888888,origin:[0,0],widthM:2,height:1.6,depthM:.12,baseY:0,yawRad:0,construction:'solid'};
 let anchor;
 m.city.update(cam,0);for(let mat of [diag,property])for(let k of Object.keys(orig.uniforms))mat.uniforms[k].value=orig.uniforms[k].value;
 // Fix sun settings for controlled direct/reflection-angle change. Uniform clones are
 // rebound after state update; restore values at end. No edit to original source.
 const sunDir=orig.uniforms.uSunDir.value,sunA=sunDir.clone();const controlled=[new T.Vector3(0,0,1),new T.Vector3(.8660254,0,.5),new T.Vector3(0,0,1)];
 for(let role of roles){
  const q=new P('probe');q.create({...spec,role});const a=bake([q.get(spec.id).part]);
  if(!anchor)anchor=a; const sem=a.geometry.attributes.aSem.getX(0),c=a.geometry.attributes.aCol;
  const captures=[],d=[],prop=[];
  for(let light of controlled){
   sunDir.copy(light);sun.position.copy(light).multiplyScalar(6);sun.updateMatrixWorld();
   captures.push(capture(a,a.hasGlass?[orig,m.creativeGlass]:orig));
   d.push(capture(a,diag));prop.push(capture(a,property));
  }
  rows.push({role,sem,baseRGB:[c.getX(0),c.getY(0),c.getZ(0)],sameGeometry:eqGeometry(anchor,a),
   actualLighting:stats(captures[0],captures[1]),actualABA:same(captures[0],captures[2]),
   equalAlbedoOpaqueDiagnostic:stats(d[0],d[1]),diagnosticABA:same(d[0],d[2]),
   shaderParamRGB:stats(prop[0],prop[1]).aRGB,propertyABA:same(prop[0],prop[2]),actualGlassUsesSeparateMaterial:a.hasGlass,gl:gl.getError()});
  sameColor[role]=d[0];if(a!==anchor)a.geometry.dispose();
 }
 const p1=new P('probe');p1.create({...spec,role:'metal'});let rev0=p1.revision,head=p1.historyHead,rec=p1.get(spec.id);
 const fields={};
 for(let [field,val] of [['finishId','painted'],['roughness',.2],['metalness',0],['coat',{color:0x888888,roughness:.7}]]){
  try{p1.create({...spec,id:'probe/'+field,role:'metal',[field]:val});fields[field]='unexpected accepted'}catch(e){fields[field]=e.message;}
 }
 const noMutation=p1.revision===rev0&&p1.historyHead===head&&p1.get(spec.id)===rec;
 const different=[]; for(let i=0;i<roles.length-1;i++)for(let j=i+1;j<roles.length-1;j++)different.push({roles:[roles[i],roles[j]],...stats(sameColor[roles[i]],sameColor[roles[j]])});
 sunDir.copy(sunA);renderer.setRenderTarget(prev);rt.dispose();anchor.geometry.dispose();diag.dispose();property.dispose();m.city.update(m.camera,0);
 return {uFa:orig.uniforms.uFa.value.toArray(),uFb:orig.uniforms.uFb.value.toArray(),rows,different,fields,noMutation,appUnchanged:m.board.revision===rev&&before.every(x=>m.board.get(x.id)===x),materialButtons:[...document.querySelectorAll('[data-role]')].map(x=>x.dataset.role)};
 }""")
 r.update(errors=errors,external=external);print(json.dumps(r,ensure_ascii=False,indent=2));b.close()
