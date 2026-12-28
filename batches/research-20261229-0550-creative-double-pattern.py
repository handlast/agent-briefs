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
 const m=await import('corner/tools/creative_corner/app.mjs'),T=await import('corner/web/vendor/three/build/three.module.min.js');
 const {ManualPartTransactionPort:P}=await import('corner/research/vw_636/manualPartTransaction.mjs');
 const {bakeCreativeParts:bake}=await import('corner/tools/creative_corner/creative_material_consumer.mjs');
 const renderer=m.renderer,gl=renderer.getContext(),w=gl.drawingBufferWidth,h=gl.drawingBufferHeight;
 const oldShadow=renderer.shadowMap.enabled;renderer.shadowMap.enabled=false;
 const before=m.board.list(),rev=m.board.revision;
 const orig=m.city.blockBatches[0].mesh.material,control=orig.clone();
 let fs=control.fragmentShader;
 const changes=[['float joint=smoothstep(0.,lw,dj);','float joint=1.;'],['float rnd=h21(vec2(col,row)+9.1);','float rnd=.5;'],['float slat=smoothstep(0.,.14,fract(uv.x*8.));','float slat=1.;']];
 for(const [a,b] of changes){if(fs.split(a).length!==2)throw Error('source mismatch: '+a);fs=fs.replace(a,b);}
 control.fragmentShader=fs;control.needsUpdate=true;
 const scene=new T.Scene();scene.background=new T.Color(0xaaa6a0);
 const cam=new T.OrthographicCamera(-1.6,1.6,1,-1,.05,20);
 const range=(a,b)=>Math.max(a,b),digest=a=>{let h=2166136261;for(const x of a)h=Math.imul(h^x,16777619);return(h>>>0).toString(16)};
 const results=[],equal=(a,b)=>a.length===b.length&&a.every((v,i)=>v===b[i]);
 function make(role,construction,dx,dy){const p=new P('probe');p.create({id:'probe/part',role,color:role==='tile'?0xad674c:0xb08455,origin:[dx,0],widthM:2,height:1.6,depthM:.12,baseY:dy,yawRad:0,construction});return p}
 function pixels(mesh,mat){mesh.material=mat;renderer.render(scene,cam);const a=new Uint8Array(w*h*4);gl.readPixels(0,0,w,h,gl.RGBA,gl.UNSIGNED_BYTE,a);return a}
 function px(a,i){return [a[i],a[i+1],a[i+2]]}
 const fract=x=>x-Math.floor(x);
 for(const [role,cons] of [['tile','runningBond'],['tile','solid'],['wood','slats'],['wood','solid']])for(const [dx,dy] of [[0,0],[.13,.07]]){
   const p=make(role,cons,dx,dy),a=bake(p.list().map(r=>r.part)),p2=make(role,cons,dx,dy),a2=bake(p2.list().map(r=>r.part));
   const surf=a.geometry,mesh=new T.Mesh(surf,orig);scene.add(mesh);
   cam.position.set(dx+1,dy+.8,5);cam.lookAt(dx+1,dy+.8,0);cam.updateMatrixWorld();
   m.city.update(cam,0);
   // Clone the current real light/material state once; diagnostic shader differs only by pattern terms.
   for(const k of Object.keys(orig.uniforms))control.uniforms[k].value=orig.uniforms[k].value;
   const A=pixels(mesh,orig),B=pixels(mesh,control);scene.remove(mesh);
   const mesh2=new T.Mesh(a2.geometry,orig);scene.add(mesh2);const A2=pixels(mesh2,orig);scene.remove(mesh2);
   scene.add(mesh);mesh.material=orig;mesh.updateMatrixWorld();
   const ray=new T.Raycaster(),v=new T.Vector2(),xyz=new T.Vector3();
   let total=0,interior=0,pattern=0,patternDiff=0,gap=0,gapDiff=0,interiorDiff=0,maxDiff=0,patternMax=0,anyDiff=0;
   const hitChildren=new Set(),falsePatternChildren=new Set();
   for(let y=3;y<h;y+=4)for(let x=3;x<w;x+=4){
     v.set(2*(x+.5)/w-1,2*(y+.5)/h-1);ray.setFromCamera(v,cam);const hit=ray.intersectObject(mesh,false)[0],i=(y*w+x)*4,delta=Math.max(...px(A,i).map((v,j)=>Math.abs(v-B[i+j])));if(delta)anyDiff++;
     if(!hit){gap++;if(delta)gapDiff++;continue}
     const c=a.childAt({faceIndex:hit.faceIndex});if(!c||hit.face.normal.z<.99)continue;
     total++;hitChildren.add(c.childId);const q=hit.point,poly=c.part.poly;
     let l=q.x-dx,r=q.y,dist=Math.min(l-poly[0][0],poly[2][0]-l,r-poly[0][1],poly[2][1]-r);
     if(dist<.025)continue;
     interior++;if(delta)interiorDiff++;maxDiff=Math.max(maxDiff,delta);
     const g=surf,ix=g.index.array,uv=g.attributes.aUv,fi=hit.faceIndex*3,aa=ix[fi],bb=ix[fi+1],cc=ix[fi+2];
     const pos=g.attributes.position,A0=new T.Vector3().fromBufferAttribute(pos,aa),B0=new T.Vector3().fromBufferAttribute(pos,bb),C0=new T.Vector3().fromBufferAttribute(pos,cc),bary=T.Triangle.getBarycoord(hit.point,A0,B0,C0,xyz);
     const u=uv.getX(aa)*bary.x+uv.getX(bb)*bary.y+uv.getX(cc)*bary.z,z=uv.getY(aa)*bary.x+uv.getY(bb)*bary.y+uv.getY(cc)*bary.z;
     const row=Math.floor(z/.22),fy=fract(z/.22),fx=fract((u+((row%2+2)%2)*.24)/.48);
     const seam=role==='tile'?Math.min(fx*.48,(1-fx)*.48,fy*.22,(1-fy)*.22)<.014:fract(u*8)<.14;
     if(seam){pattern++;falsePatternChildren.add(c.childId);if(delta)patternDiff++;patternMax=Math.max(patternMax,delta);}
   }
   results.push({role,cons,dx,dy,children:a.totalChildren,triangles:surf.drawRange.count/3,actualIds:hitChildren.size,patternIds:falsePatternChildren.size,total,interior,pattern,patternDiff,patternMax,interiorDiff,maxDiff,gap,gapDiff,anyDiff,aba:equal(A,A2),sameBuffers:['position','normal','aCol','aUv','aSem'].every(k=>equal(surf.attributes[k].array,a2.geometry.attributes[k].array))&&equal(surf.index.array,a2.geometry.index.array),hashA:digest(A),hashB:digest(B),hashA2:digest(A2),gl:gl.getError()});
   scene.remove(mesh);surf.dispose();a2.geometry.dispose();
 }
 control.dispose();renderer.shadowMap.enabled=oldShadow;m.city.update(m.camera,0);renderer.render(m.manual.parent,m.camera);
 return {w,h,results,sourceUnchanged:m.board.revision===rev&&before.every(x=>m.board.get(x.id)===x)};
 }""")
 r.update(errors=errors,external=external)
 print(json.dumps(r,ensure_ascii=False,indent=2));b.close()
