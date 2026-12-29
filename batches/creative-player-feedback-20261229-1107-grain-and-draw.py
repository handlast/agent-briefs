import json,sys,pathlib
from playwright.sync_api import sync_playwright
base=pathlib.Path(sys.argv[1]).resolve()
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=sys.argv[2],headless=True,args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--disable-background-networking'])
 p=b.new_page(viewport={'width':1280,'height':800})
 errors=[];net=[];p.on('pageerror',lambda e:errors.append(str(e)))
 p.route('**/*',lambda r:r.continue_() if r.request.url.startswith(('file:','data:','blob:')) else (net.append(r.request.url),r.abort()))
 p.goto(base.as_uri());p.wait_for_function("document.querySelector('#parts').length===7")
 p.evaluate("""async()=>{window.m=await import('corner/tools/creative_corner/app.mjs');window.T=await import('corner/web/vendor/three/build/three.module.min.js');window.coords=()=>{let a=[];for(let x=-4;x<=4;x+=.5)for(let z=-4;z<=4;z+=.5){let q=new T.Vector3(x,.18,z).project(m.camera),px=(q.x+1)*innerWidth/2,py=(1-q.y)*innerHeight/2;if(document.elementFromPoint(px,py)!==m.renderer.domElement)continue;let ray=new T.Raycaster();ray.setFromCamera({x:q.x,y:q.y},m.camera);let h=ray.intersectObjects([m.manual,m.platform,...m.city.blockBatches.map(b=>b.mesh)],false)[0];if(h?.object===m.platform)a.push([x,z,px,py]);}a.sort((x,y)=>x[1]-y[1]);return a};window.details=()=>{let q=m.getPlacementPreview();return {rev:m.board.revision,n:m.board.list().length,visible:m.placementGhost.visible,preview:q?{valid:q.valid,origin:q.spec.origin,w:q.spec.widthM,h:q.spec.height,construction:q.spec.construction}:null}}}""")
 p.click('#add-post')
 coords=p.evaluate("coords()")
 assert coords
 # two widely separated valid points on same visible empty platform row.
 pairs=[(a,c) for a in coords for c in coords if a[1]==c[1] and abs(a[0]-c[0])>=2]
 a,c=max(pairs,key=lambda ac:abs(ac[0][0]-ac[1][0]))
 p.mouse.move(a[2],a[3]); s0=p.evaluate("details()")
 p.mouse.click(a[2],a[3]); s1=p.evaluate("details()")
 # read actual freshly placed column role/anchor/UV direction.
 axis=p.evaluate("""async()=>{const ml=await import('corner/web/tw-buildings/city/material_local.mjs');let rec=m.board.get(m.selected),p=rec.part;return {id:p.id,role:p.role,width:p.meta.widthM,height:p.meta.height,shape:p.meta.construction??'solid',explicit:p.meta.grainAxis??null,resolved:ml.defaultGrainAxis(p,false)}}""")
 p.keyboard.press('Escape')
 p.click('#add')
 coords=p.evaluate("coords()")
 pairs=[(a,c) for a in coords for c in coords if a[1]==c[1] and abs(a[0]-c[0])>=2]
 a,c=max(pairs,key=lambda ac:abs(ac[0][0]-ac[1][0]))
 p.mouse.move(a[2],a[3]); d0=p.evaluate("details()");p.mouse.down();d1=p.evaluate("details()")
 p.mouse.move(c[2],c[3],steps=12);d2=p.evaluate("details()");p.mouse.up();d3=p.evaluate("details()")
 p.keyboard.press('Escape')
 print(json.dumps({'postInitial':s0,'postPlaced':s1,'axis':axis,'dragStartWorld':a[:2],'dragEndWorld':c[:2],'ghostBefore':d0,'down':d1,'during':d2,'up':d3,'errors':errors,'network':net,'gl':p.evaluate('m.renderer.getContext().getError()')},indent=2));b.close()
