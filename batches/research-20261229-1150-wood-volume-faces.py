import sys,json
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=sys.argv[2],headless=True,args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--disable-background-networking'])
 p=b.new_page(viewport={'width':1120,'height':740});errors=[];net=[]
 p.on('pageerror',lambda e:errors.append(str(e)));p.on('console',lambda e:errors.append(e.text[:300]) if e.type=='error' else None)
 p.route('**/*',lambda r:r.continue_() if r.request.url.startswith(('file:','data:','blob:')) else (net.append(r.request.url),r.abort()))
 p.goto(Path(sys.argv[1]).resolve().as_uri());p.wait_for_function("document.querySelector('#parts').length===7")
 r=p.evaluate("""async()=>{
 const m=await import('corner/tools/creative_corner/app.mjs'),T=await import('corner/web/vendor/three/build/three.module.min.js');
 const {ManualPartTransactionPort:P}=await import('corner/research/vw_636/manualPartTransaction.mjs');
 const {bakeCreativeParts:bake}=await import('corner/tools/creative_corner/creative_material_consumer.mjs');
 const {defaultGrainAxis,decodeSurfaceMode}=await import('corner/web/tw-buildings/city/material_local.mjs');
 const renderer=m.renderer,gl=renderer.getContext(),before=m.board.list(),rev=m.board.revision,orig=m.city.blockBatches[0].mesh.material;
 const material=orig.clone();let src=material.fragmentShader;
 // Disable decorative glued-board seam only, for diagnostic separation.
 let a=src.indexOf('void creativeWoodMat('),z=src.indexOf('void creativeTileMat(',a);
 if(a<0||z<0)throw Error('shader mismatch');
 let wood=src.slice(a,z),rew=wood.replaceAll('solidPattern&&!isSubpart','false').replaceAll('solidPattern&&!isSubpart','false');
 material.fragmentShader=src.slice(0,a)+rew+src.slice(z);material.needsUpdate=true;
 const raw=orig.clone(),rawNo=material.clone();
 for(let mat of [raw,rawNo]){mat.fragmentShader=mat.fragmentShader.replace('gl_FragColor=vec4(finishCol(col,wp),1.);','gl_FragColor=vec4(s.alb,1.);');mat.needsUpdate=true;}
 const scene=new T.Scene();scene.background=new T.Color(0x808080);const w=384,h=384,rt=new T.WebGLRenderTarget(w,h),old=renderer.getRenderTarget();
 function create(axis){let q=new P('probe');q.create({id:'probe/pillar',role:'wood',color:0x9a6b42,origin:[0,0],baseY:0,widthM:.28,height:2.4,depthM:.28,construction:'solid',surfaceFinish:'natural_grain',...(axis?{grainAxis:axis}:{})});return q.get('probe/pillar').part;}
 const p0=create(),p1=create('y'),g0=bake([p0]),g1=bake([p1]);
 function faceInfo(g){let pos=g.geometry.attributes.position,uv=g.geometry.attributes.aUv,norm=g.geometry.attributes.normal,sem=g.geometry.attributes.aSem;let buckets={};for(let i=0;i<pos.count;i++){let n=[norm.getX(i),norm.getY(i),norm.getZ(i)].map(x=>Math.round(x)).join(',');(buckets[n]??=[]).push({xyz:[pos.getX(i),pos.getY(i),pos.getZ(i)],uv:[uv.getX(i),uv.getY(i)],mode:decodeSurfaceMode(sem.getW(i))});}return buckets;}
 let all=[];
 for(let face of ['front','side','top']){
  const top=face==='top',span=top?.36:2.8,center=new T.Vector3(0,top?2.4:1.2,0);
  const cam=new T.OrthographicCamera(-span/2,span/2,span/2,-span/2,.05,20);
  if(top){cam.position.set(0,6,0);cam.up.set(0,0,-1);}else if(face==='front')cam.position.set(0,1.2,5);else cam.position.set(5,1.2,0);
  cam.lookAt(center);cam.updateMatrixWorld();m.city.update(cam,0);
  for(let mat of [material,raw,rawNo])for(let k of Object.keys(orig.uniforms))mat.uniforms[k].value=orig.uniforms[k].value;
  function cap(g,mat){let mesh=new T.Mesh(g.geometry,mat);scene.add(mesh);renderer.setRenderTarget(rt);renderer.render(scene,cam);let px=new Uint8Array(w*h*4);renderer.readRenderTargetPixels(rt,0,0,w,h,px);scene.remove(mesh);return px;}
  const a=cap(g0,raw),bb=cap(g1,raw),c=cap(g1,rawNo),a2=cap(g0,raw);
  let dx=Math.floor(.09*w/span),dy=top?dx:Math.floor(1.0*h/span),xl=w/2-dx,xr=w/2+dx,yl=h/2-dy,yr=h/2+dy;
  function stat(px){let n=0,s=0,hs=0,vs=0,mi=255,ma=0,levels=new Set();for(let y=yl;y<yr-1;y++)for(let x=xl;x<xr-1;x++){let i=(y*w+x)*4;for(let k=0;k<3;k++){let v=px[i+k];n++;s+=v;mi=Math.min(mi,v);ma=Math.max(ma,v);hs+=Math.abs(v-px[i+k+4]);vs+=Math.abs(v-px[i+k+w*4]);levels.add(v);}}return{n,mean:s/n,horizontal:hs/n,vertical:vs/n,min:mi,max:ma,levels:levels.size};}
  all.push({face,defaultAxis:stat(a),explicitY:stat(bb),explicitYNoSeam:stat(c),A2Exact:a.every((x,i)=>x===a2[i]),gl:gl.getError()});
 }
 renderer.setRenderTarget(old);rt.dispose();let unchanged={};for(let n of ['position','normal','aCol','aSem'])unchanged[n]=g0.geometry.attributes[n].array.every((v,i)=>v===g1.geometry.attributes[n].array[i]);
 let result={rows:all,defaultAxis:defaultGrainAxis(p0),explicitAxis:defaultGrainAxis(p1),sameAttributes:unchanged,defaultFaces:faceInfo(g0),explicitFaces:faceInfo(g1),boardUnchanged:m.board.revision===rev&&before.every(x=>m.board.get(x.id)===x)};
 g0.geometry.dispose();g1.geometry.dispose();for(let mat of [material,raw,rawNo])mat.dispose();m.city.update(m.camera,0);return result;
 }""")
 r.update(errors=errors,network=net);print(json.dumps(r,indent=2));b.close()

