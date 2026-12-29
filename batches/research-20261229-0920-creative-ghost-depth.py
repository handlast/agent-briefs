import sys,json
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=sys.argv[2],headless=True,args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--disable-background-networking'])
 p=b.new_page(viewport={'width':1280,'height':800},device_scale_factor=1)
 errors=[];net=[]
 p.on('pageerror',lambda e:errors.append(str(e)));p.on('request',lambda r:net.append(r.url) if not r.url.startswith(('file:','data:')) else None)
 p.route('**/*',lambda r:r.continue_() if r.request.url.startswith(('file:','data:')) else r.abort())
 p.goto(Path(sys.argv[1]).resolve().as_uri());p.wait_for_function("document.querySelector('#parts').length===7")
 p.evaluate("""async()=>{window.m=await import('corner/tools/creative_corner/app.mjs');window.T=await import('corner/web/vendor/three/build/three.module.min.js');window.project=(x,y,z)=>{const q=new T.Vector3(x,y,z).project(m.camera),r=document.querySelector('canvas').getBoundingClientRect();return [(q.x+1)*r.width/2+r.left,(1-q.y)*r.height/2+r.top]};window.rows=()=>JSON.stringify(m.board.list());window.geo=g=>['position','normal','aCol','aUv','aSem','index'].map(k=>Array.from((k==='index'?g.index:g.attributes[k]).array));window.measure=()=>{const v=m.getPlacementPreview(),g=m.placementGhost;if(!v||!g.visible)return null;const scene=g.parent,edge=scene.getObjectByName('placement_high_contrast_outline'),ray=new T.Raycaster(),pos=g.geometry.attributes.position;let visible=0,hidden=0,occluders={},rr=[],r=document.querySelector('canvas').getBoundingClientRect();const opaque=[m.manual,m.platform,...m.city.blockBatches.map(q=>q.mesh)];const material=g.material,oldTest=material.depthTest,oldWrite=material.depthWrite; const rend=m.renderer,gl=rend.getContext(),w=640,h=400,rt=new T.WebGLRenderTarget(w,h),oldTarget=rend.getRenderTarget();const capture=()=>{rend.setRenderTarget(rt);rend.render(scene,m.camera);let buf=new Uint8Array(w*h*4);rend.readRenderTargetPixels(rt,0,0,w,h,buf);return buf};const oldEdge=edge.visible;edge.visible=false;const A=capture();material.depthTest=true;const B=capture();material.depthTest=oldTest;g.visible=false;const C=capture();g.visible=true;const A2=capture();edge.visible=oldEdge;rend.setRenderTarget(oldTarget);rt.dispose();rend.render(scene,m.camera);let delta=(a,b,i)=>Math.max(...[0,1,2].map(k=>Math.abs(a[i+k]-b[i+k])));let hiddenColored=0,hiddenDepthEqual=0,visibleColored=0,visibleDepthSame=0,boxMin=new T.Vector3(1e9,1e9,1e9),boxMax=new T.Vector3(-1e9,-1e9,-1e9);for(let i=0;i<pos.count;i++){let q=new T.Vector3().fromBufferAttribute(pos,i).project(m.camera);boxMin.min(q);boxMax.max(q)}for(let y=Math.max(2,Math.floor((boxMin.y+1)*h/2));y<Math.min(h-2,Math.ceil((boxMax.y+1)*h/2));y+=3)for(let x=Math.max(2,Math.floor((boxMin.x+1)*w/2));x<Math.min(w-2,Math.ceil((boxMax.x+1)*w/2));x+=3){ray.setFromCamera({x:2*(x+.5)/w-1,y:2*(y+.5)/h-1},m.camera);const gh=ray.intersectObject(g,false)[0];if(!gh)continue;let oh=ray.intersectObjects(opaque,false)[0],i=(y*w+x)*4;if(oh&&oh.distance<gh.distance-.01){hidden++;let id=oh.object===m.manual?m.baked.memberAt(oh):oh.object===m.platform?'platform':'city';occluders[id]=(occluders[id]??0)+1;if(delta(A,C,i)>2)hiddenColored++;if(delta(B,C,i)<=2)hiddenDepthEqual++;}else if(!oh||oh.distance>gh.distance+.02){visible++;if(delta(A,C,i)>2)visibleColored++;if(delta(A,B,i)<=2)visibleDepthSame++;}}return {valid:v.valid,origin:v.rawSpec.origin,baseY:v.rawSpec.baseY,support:v.support,visible,hidden,occluders,hiddenColored,hiddenDepthEqual,visibleColored,visibleDepthSame,aba:A.every((q,i)=>q===A2[i]),depthTest:oldTest,depthWrite:oldWrite,gl:gl.getError()}}}""")
 initial=p.evaluate('rows()')
 rows=[]
 p.click('#add')
 for x,z in [(3.3,-1.4),(3.6,.6),(-2.5,-2.2),(-1.9,-2.5),(-2.7,0),(-1.9,1.5),(0,-2.5),(1.9,-1.65),(2.1,-2.5),(1.8,.0)]:
  xy=p.evaluate('([x,z])=>project(x,.18,z)',[x,z])
  if not p.evaluate('([x,y])=>document.elementFromPoint(x,y)?.tagName==="CANVAS"',xy):continue
  p.mouse.move(*xy);p.wait_for_timeout(100)
  rr=p.evaluate('measure()')
  if rr:rows.append({'requested':[x,z],**rr})
 p.keyboard.press('Escape');after=p.evaluate('rows()')
 # Reproduce actual UI commit/cancel on selected blocked and partly occluded anchors.
 action=[]
 for x,z,valid in [(-1.9,-2.5,False),(-2.7,0,True),(1.9,-1.65,True)]:
  p.click('#add');xy=p.evaluate('([x,z])=>project(x,.18,z)',[x,z]);p.mouse.move(*xy);p.wait_for_timeout(150)
  pre=p.evaluate("()=>({v:m.getPlacementPreview(),rev:m.board.revision,records:rows(),count:m.board.list().length})")
  p.mouse.click(*xy);p.wait_for_timeout(700)
  post=p.evaluate("()=>({rev:m.board.revision,records:rows(),count:m.board.list().length,part:m.board.list().at(-1).part})")
  item={'requested':[x,z],'expectedValid':valid,'actualValid':pre['v']['valid'],'revBefore':pre['rev'],'revAfter':post['rev'],'countBefore':pre['count'],'countAfter':post['count'],'exactPreviewPart':valid and pre['v']['part']==post['part'],'noWrite':pre['records']==post['records']}
  p.keyboard.press('Escape')
  if valid:
   p.click('#undo');p.wait_for_timeout(120);item['undoRecordsExact']=p.evaluate('rows()')==initial
  action.append(item)
 r={'rows':rows,'actions':action,'unchanged':initial==after,'errors':errors,'external':net}
 print(json.dumps(r,ensure_ascii=False,indent=2));b.close()
