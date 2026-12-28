import sys,json
from pathlib import Path
from playwright.sync_api import sync_playwright
html=Path(sys.argv[1]).resolve(); chrome=sys.argv[2]
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path=chrome,headless=True,args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--disable-background-networking'])
    p=b.new_page(viewport={'width':1280,'height':800},device_scale_factor=.5)
    errors=[];net=[]
    p.on('pageerror',lambda e:errors.append(str(e)))
    p.on('request',lambda r:net.append(r.url) if not r.url.startswith(('file:','data:')) else None)
    p.route('**/*',lambda r:r.continue_() if r.request.url.startswith(('file:','data:')) else r.abort())
    p.goto(html.as_uri());p.wait_for_function("document.querySelector('#parts').length===7")
    result=p.evaluate("""async()=>{
      const m=await import('corner/tools/creative_corner/app.mjs'), T=await import('corner/web/vendor/three/build/three.module.min.js');
      const {ManualPartTransactionPort:Port}=await import('corner/research/vw_636/manualPartTransaction.mjs');
      const {bakeCreativeParts}=await import('corner/tools/creative_corner/creative_material_consumer.mjs');
      const renderer=m.renderer,gl=renderer.getContext(),w=gl.drawingBufferWidth,h=gl.drawingBufferHeight;
      const oldShadow=renderer.shadowMap.enabled;renderer.shadowMap.enabled=false;
      const state0=m.board.revision,records0=m.board.list();
      const results=[];
      const equal=(a,b)=>a.length===b.length&&a.every((v,i)=>v===b[i]);
      const digest=a=>{let h=2166136261;for(const x of a)h=Math.imul(h^x,16777619);return(h>>>0).toString(16).padStart(8,'0')};
      function comparison(a,b){let changed=0,max=0,total=0;for(let i=0;i<a.length;i+=4){const d=Math.max(Math.abs(a[i]-b[i]),Math.abs(a[i+1]-b[i+1]),Math.abs(a[i+2]-b[i+2]));if(d)changed++;max=Math.max(max,d);total+=d;}return{changed,max,mean:total/(w*h),equal:equal(a,b)}}
      const scene=new T.Scene();scene.background=new T.Color(0xaaa6a0);
      for(const o of m.manual.parent.children)if(o.isLight){const l=o.clone();l.castShadow=false;scene.add(l)}
      const cam=new T.PerspectiveCamera(40,w/h,.045,25),mat=m.city.blockBatches[0].mesh.material;
      const create=(variant,rev)=>{
        const board=new Port('probe');
        let near={id:'probe/near',role:'glass',color:0x496fcf,origin:[0,.8],widthM:2.4,height:2.2,depthM:.04,baseY:.4,yawRad:0,construction:variant==='framed_tints'?'glazedFrame':'solid'};
        let far={...near,id:'probe/far',color:0xcf9249,origin:[0,-.8]};
        if(variant==='same_blue_rotated'){near.color=far.color=0x7ca2bd;far.yawRad=.35}
        if(variant==='no_overlap'){near.origin=[-2,.8];far.origin=[2,-.8]}
        if(variant==='same_blue_parallel'){near.color=far.color=0x7ca2bd}
        for(const spec of (rev?[far,near]:[near,far]))board.create(spec);
        return board.list().map(r=>r.part)
      };
      function geometrySet(b){const g=b.geometry,i=g.index.array;let tr=[];for(let k=0;k<g.drawRange.count;k+=3){const a=[b.childAt({faceIndex:k/3})?.childId,b.memberAt({faceIndex:k/3})];for(let j=k;j<k+3;j++){const n=i[j];for(const key of ['position','normal','aCol','aUv','aSem']){const at=g.attributes[key];a.push(...at.array.slice(n*at.itemSize,(n+1)*at.itemSize))}}tr.push(JSON.stringify(a))}return tr.sort()}
      function bakeDraw(parts,split){const baked=(split?parts.map(x=>bakeCreativeParts([x],{owner:'probe'})):[bakeCreativeParts(parts,{owner:'probe'})]);
        const meshes=baked.map(r=>new T.Mesh(r.geometry,[mat,m.creativeGlass]));meshes.forEach(o=>scene.add(o));m.city.update(cam,0);renderer.render(scene,cam);
        let a=new Uint8Array(w*h*4);gl.readPixels(0,0,w,h,gl.RGBA,gl.UNSIGNED_BYTE,a);
        const out={a,calls:renderer.info.render.calls,triangles:renderer.info.render.triangles,groups:baked.flatMap(r=>r.geometry.groups.map(g=>[g.start,g.count,g.materialIndex])),geometrySet:baked.flatMap(geometrySet).sort(),colors:baked.flatMap(r=>r.children.filter(c=>c.part.role==='glass').map(c=>c.part.color)).sort((a,b)=>a-b)};
        meshes.forEach(o=>scene.remove(o));baked.forEach(r=>r.geometry.dispose());return out
      }
      for(const variant of ['solid_tints','framed_tints','same_blue_rotated','same_blue_parallel','no_overlap']){
        for(const side of [1,-1]){
          cam.position.set(0,1.5,side*6);cam.lookAt(0,1.5,0);cam.updateMatrixWorld();
          const A=bakeDraw(create(variant,false),false),B=bakeDraw(create(variant,true),false),A2=bakeDraw(create(variant,false),false);
          const splitA=bakeDraw(create(variant,false),true),splitB=bakeDraw(create(variant,true),true);
          const pix=a=>[...a.slice(((h>>1)*w+(w>>1))*4,((h>>1)*w+(w>>1))*4+4)];
          results.push({variant,side,batchOrder:comparison(A.a,B.a),aba:equal(A.a,A2.a),sameGeometry:equal(A.geometrySet,B.geometrySet)&&equal(A.geometrySet,A2.geometrySet)&&equal(A.geometrySet,splitA.geometrySet),splitOrder:comparison(splitA.a,splitB.a),A_vs_split:comparison(A.a,splitA.a),B_vs_split:comparison(B.a,splitA.a),batchCalls:A.calls,splitCalls:splitA.calls,triangles:A.triangles,splitTriangles:splitA.triangles,groups:A.groups,splitGroups:splitA.groups,colors:A.colors,pixelA:pix(A.a),pixelB:pix(B.a),pixelReference:pix(splitA.a),hashA:digest(A.a),hashB:digest(B.a),hashA2:digest(A2.a),gl:gl.getError()})
        }
      }
      renderer.shadowMap.enabled=oldShadow;m.city.update(m.camera,0);renderer.render(m.manual.parent,m.camera);
      return {w,h,sourceStateUnchanged:m.board.revision===state0&&records0.every(r=>m.board.get(r.id)===r),glass:{opacity:m.creativeGlass.opacity,transparent:m.creativeGlass.transparent,depthWrite:m.creativeGlass.depthWrite,side:m.creativeGlass.side},results}
    }""")
    result.update(errors=errors,external=net)
    print(json.dumps(result,ensure_ascii=False,indent=2));b.close()
