import sys,json
from pathlib import Path
from playwright.sync_api import sync_playwright
html=Path(sys.argv[1]).resolve()
chrome=sys.argv[2]
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path=chrome,headless=True,args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--disable-background-networking'])
    p=b.new_page(viewport={'width':1280,'height':800},device_scale_factor=.5)
    errors=[];net=[]
    p.on('pageerror',lambda e:errors.append(str(e)))
    p.on('request',lambda r:net.append(r.url) if not r.url.startswith(('file:','data:')) else None)
    p.route('**/*',lambda r:r.continue_() if r.request.url.startswith(('file:','data:')) else r.abort())
    p.goto(html.as_uri());p.wait_for_function("document.querySelector('#parts').length===7")
    p.evaluate("""async()=>{
      window.m=await import('corner/tools/creative_corner/app.mjs');window.T=await import('corner/web/vendor/three/build/three.module.min.js');
      window.digest=a=>{let h=2166136261;for(const x of new Uint8Array(a.buffer,a.byteOffset,a.byteLength))h=Math.imul(h^x,16777619);return(h>>>0).toString(16).padStart(8,'0')};
      window.state=()=>({seed:m.city.district.seed,count:m.board.list().length,revision:m.board.revision,shadow:digest(m.city.uniforms.uShadow.value.image.data),ao:digest(m.city.uniforms.uAO.value.image.data),shadowTex:m.city.uniforms.uShadow.value.uuid,aoTex:m.city.uniforms.uAO.value.uuid,geo:digest(m.manual.geometry.attributes.position.array)});
      window.pt=(x,y,z)=>{let q=new T.Vector3(x,y,z).project(m.camera);return[(q.x+1)*innerWidth/2,(1-q.y)*innerHeight/2]};
      window.runProbe=(eye,control=false)=>{
        const scene=m.manual.parent, cam=m.camera, renderer=m.renderer,gl=renderer.getContext();
        const light=scene.children.find(o=>o.isDirectionalLight),originalMat=m.manual.material,prevShadow=light.castShadow;
        const was=scene.children.map(o=>[o,o.visible]);for(const o of scene.children)if(!o.isLight&&o!==m.manual&&o!==m.platform)o.visible=false;
        const pos=cam.position.clone(),quat=cam.quaternion.clone();
        cam.position.set(...eye);cam.lookAt(0,1.1,0);cam.updateMatrixWorld();m.city.update(cam,0);
        const srcMat=Array.isArray(originalMat)?originalMat[0]:originalMat;
        let controlMat=null;if(control){controlMat=new T.MeshStandardMaterial({color:0x997755,roughness:.8});m.manual.material=controlMat}
        const w=gl.drawingBufferWidth,h=gl.drawingBufferHeight,read=(enable)=>{light.castShadow=enable;renderer.shadowMap.needsUpdate=true;renderer.render(scene,cam);let a=new Uint8Array(w*h*4);gl.readPixels(0,0,w,h,gl.RGBA,gl.UNSIGNED_BYTE,a);return a};
        let A=read(true),B=read(false),A2=read(true);
        let groups={platform:{n:0,changed:0,max:0},manual:{n:0,changed:0,max:0},manualLitBlocked:{n:0,changed:0,max:0}};
        const rc=new T.Raycaster(),sr=new T.Raycaster(),sun=light.position.clone().sub(light.target.position).normalize();
        for(let y=3;y<h-3;y+=6)for(let x=3;x<w-3;x+=6){
          rc.setFromCamera(new T.Vector2(2*(x+.5)/w-1,2*(y+.5)/h-1),cam);
          const hit=rc.intersectObjects([m.manual,m.platform],false)[0];if(!hit)continue;
          // Reject points near a visible-object boundary: all four neighboring rays must see same object.
          let stable=true;for(const [dx,dy] of [[-2,0],[2,0],[0,-2],[0,2]]){rc.setFromCamera(new T.Vector2(2*(x+dx+.5)/w-1,2*(y+dy+.5)/h-1),cam);if(rc.intersectObjects([m.manual,m.platform],false)[0]?.object!==hit.object){stable=false;break}}if(!stable)continue;
          let i=(y*w+x)*4,dd=Math.max(Math.abs(A[i]-B[i]),Math.abs(A[i+1]-B[i+1]),Math.abs(A[i+2]-B[i+2]));
          const add=g=>{g.n++;if(dd>0)g.changed++;g.max=Math.max(dd,g.max)};
          if(hit.object===m.platform)add(groups.platform);else{
            add(groups.manual);
            const n=hit.face.normal.clone().transformDirection(m.manual.matrixWorld);
            if(n.dot(sun)>.12){sr.set(hit.point.clone().addScaledVector(n,.02),sun);sr.near=.025;sr.far=20;let occ=sr.intersectObject(m.manual,false).some(z=>z.distance>.025);if(occ)add(groups.manualLitBlocked)}
          }
        }
        let aba=A.every((v,i)=>v===A2[i]), pixelDiff=0;for(let i=0;i<A.length;i+=4)if(A[i]!==B[i]||A[i+1]!==B[i+1]||A[i+2]!==B[i+2])pixelDiff++;
        let out={eye,control,w,h,groups,pixelDiff,aba,hashA:digest(A),hashB:digest(B),hashA2:digest(A2),manualCast:m.manual.castShadow,manualReceive:m.manual.receiveShadow,shaderLights:srcMat.lights,usesCustomDepth:srcMat.fragmentShader?.includes('uShadow'),nativeShadowSampler:srcMat.fragmentShader?.includes('shadowmap_pars_fragment'),lightDir:sun.toArray(),citySun:m.city.uniforms.uSunDir.value.toArray(),shadowMapSize:light.shadow.mapSize.toArray(),gl:gl.getError()};
        light.castShadow=prevShadow;renderer.shadowMap.needsUpdate=true;m.manual.material=originalMat;if(controlMat)controlMat.dispose();
        for(const [o,v] of was)o.visible=v;cam.position.copy(pos);cam.quaternion.copy(quat);cam.updateMatrixWorld();m.city.update(cam,0);renderer.render(scene,cam);return out;
      };
    }""")
    arr=[]
    def menu(open):
        if p.locator('#menu').evaluate('(el)=>el.open')!=open:p.locator('#menu summary').click()
    def lighting(mode):
        menu(True);p.locator('#lighting').select_option(mode);menu(False)
    for mode in ['original','neutral_clear_day','warm_oblique_dusk']:
        lighting(mode)
        for eye in [[5.2,4.15,6.45],[2.6,1.68,5.5]]:
            arr.append({'mode':mode,**p.evaluate('([eye,ctl])=>runProbe(eye,ctl)',[eye,False])})
    lighting('neutral_clear_day')
    arr.append({'mode':'neutral_clear_day_positive_control',**p.evaluate('runProbe([2.6,1.68,5.5],true)')})
    before=p.evaluate('state()')
    p.locator('#add').click();xy=p.evaluate('pt(3.3,.18,-1.4)');p.mouse.move(*xy);assert p.evaluate('m.getPlacementPreview()?.valid');p.mouse.click(*xy)
    p.wait_for_function('!m.getAppearanceFeedback().active&&m.board.list().length===8')
    p.locator('#select-mode').click();after=p.evaluate('state()')
    arr.append({'mode':'neutral_clear_day_after_actual_wall',**p.evaluate('runProbe([5.2,4.15,6.45],false)')})
    p.locator('#undo').click();back=p.evaluate('state()')
    print(json.dumps({'samples':arr,'actualPlacement':{'before':before,'after':after,'undo':back},'errors':errors,'external':net},ensure_ascii=False,indent=2));b.close()
