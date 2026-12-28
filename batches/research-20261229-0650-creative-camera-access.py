import json, sys, math, hashlib
from pathlib import Path
from playwright.sync_api import sync_playwright
html=Path(sys.argv[1]).resolve()
out=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=sys.argv[2],headless=True,args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--disable-background-networking'])
 for w,h,mobile in [(1280,800,False),(430,900,True),(360,740,True)]:
  p=b.new_page(viewport={'width':w,'height':h},device_scale_factor=.75,has_touch=mobile,is_mobile=mobile)
  errs=[];ex=[];p.on('pageerror',lambda e:errs.append(str(e)));p.on('request',lambda r:ex.append(r.url) if not r.url.startswith(('file:','data:')) else None)
  p.route('**/*',lambda r:r.continue_() if r.request.url.startswith(('file:','data:')) else r.abort())
  p.goto(html.as_uri());p.wait_for_function("document.querySelector('#parts').length===7")
  p.evaluate("""async()=>{window.m=await import('corner/tools/creative_corner/app.mjs');window.T=await import('corner/web/vendor/three/build/three.module.min.js');window.capture=()=>{const c=m.camera,r=document.querySelector('canvas').getBoundingClientRect(),proj=v=>{const q=v.clone().project(c);return [(q.x+1)*r.width/2,(1-q.y)*r.height/2,q.z]},g=m.manual.geometry;let sum=2166136261;for(const a of [...Object.values(g.attributes),g.index].filter(Boolean)){const bytes=new Uint8Array(a.array.buffer,a.array.byteOffset,a.array.byteLength);for(const v of bytes)sum=Math.imul(sum^v,16777619)>>>0}return {position:c.position.toArray(),quat:c.quaternion.toArray(),pivot:proj(new T.Vector3(0,1.25,0)),distance:c.position.distanceTo(new T.Vector3(0,1.25,0)),rev:m.board.revision,history:m.board.historyDepth,records:m.board.list(),selected:m.selected,geo:sum,gl:m.renderer.getContext().getError()};};window.project=v=>{const r=document.querySelector('canvas').getBoundingClientRect(),q=new T.Vector3(...v).project(m.camera);return [(q.x+1)*r.width/2,(1-q.y)*r.height/2,q.z]};window.hitPlatform=xy=>{const r=document.querySelector('canvas').getBoundingClientRect(),ray=new T.Raycaster();ray.setFromCamera(new T.Vector2(2*xy[0]/r.width-1,1-2*xy[1]/r.height),m.camera);return ray.intersectObject(m.platform,true)[0]?.point.toArray()??null};}""")
  def state():return p.evaluate('capture()')
  def home():
   p.locator('#menu summary').click();p.locator('#home').click();p.locator('#menu summary').click();p.wait_for_timeout(100)
  home();a=state()
  # choose empty canvas rectangle in upper half, make sure both ends are real canvas
  xy=p.evaluate("""()=>{for(let y=120;y<innerHeight*.52;y+=20)for(let x=35;x<innerWidth-125;x+=20)if([[x,y],[x+85,y+30],[x+40,y],[x+125,y+30]].every(([u,v])=>document.elementFromPoint(u,v)?.tagName==='CANVAS'))return [x,y]}""")
  assert xy, (w,h)
  x,y=xy
  cdp=p.context.new_cdp_session(p)
  def touch(kind,pts):cdp.send('Input.dispatchTouchEvent',{'type':kind,'touchPoints':[{'x':a,'y':b,'id':i+1,'radiusX':2,'radiusY':2} for i,(a,b) in enumerate(pts)]})
  if mobile:
   touch('touchStart',[(x,y),(x+40,y)]);touch('touchMove',[(x+85,y+30),(x+125,y+30)]);touch('touchEnd',[])
  else:
   p.mouse.move(x,y);p.mouse.down(button='right');p.mouse.move(x+85,y+30,steps=6);p.mouse.up(button='right')
  p.wait_for_timeout(100);pan=state()
  home();a_orbit=state()
  if mobile:
   touch('touchStart',[(x,y)]);touch('touchMove',[(x+85,y+30)]);touch('touchEnd',[])
  else:
   p.mouse.move(x,y);p.mouse.down();p.mouse.move(x+85,y+30,steps=6);p.mouse.up()
  p.wait_for_timeout(100);orbit=state()
  home();a_zoom=state()
  # zoom near actual visible off-center platform, with enough unobstructed space
  q=p.evaluate("""()=>{for(let z of [2.9,2.4,1.8,0,-1.8])for(let x of [-3.1,-2.6,2.6,3.1]){const xy=project([x,.18,z]).slice(0,2);if(xy[0]<35||xy[0]>innerWidth-35||xy[1]<130||xy[1]>innerHeight*.72||document.elementFromPoint(...xy)?.tagName!=='CANVAS')continue;const pt=hitPlatform(xy);if(pt&&Math.hypot(xy[0]-innerWidth/2,xy[1]-innerHeight/2)>65)return {xy,pt}}}""")
  if q:
   u,v=q['xy']
   # scroll works in Chromium even for emulated mobile, but test genuine pinch for touch
   if mobile:
    if p.evaluate("([x,y])=>[x-24,x+24,x-48,x+48].every(a=>document.elementFromPoint(a,y)?.tagName==='CANVAS')",[u,v]):
     touch('touchStart',[(u-24,v),(u+24,v)]);touch('touchMove',[(u-48,v),(u+48,v)]);touch('touchEnd',[])
    else:q=None
   else:
    p.mouse.move(u,v);p.mouse.wheel(0,-600)
  p.wait_for_timeout(200);zoom=state()
  if q:q['after_xy']=p.evaluate('v=>project(v)',q['pt'])
  home();a2=state()
  # selecting actual other existing component through supported dropdown, no source edits
  p.locator('#advanced summary').click();opts=p.locator('#parts option').evaluate_all('(a)=>a.map(x=>x.value)');p.locator('#parts').select_option(next(v for v in opts if v!=a2['selected']));p.locator('#advanced summary').click();sel=state()
  out.append(dict(viewport=[w,h],mobile=mobile,pan_input=xy,base=a,pan=pan,orbit_base=a_orbit,orbit=orbit,zoom_base=a_zoom,zoom=zoom,zoom_anchor=q,reset=a2,selection=sel,errors=errs,external=ex));p.close()
 b.close()
for row in out:
 for key in ['base','pan','orbit_base','orbit','zoom_base','zoom','reset','selection']:
  records=row[key].pop('records')
  row[key]['records_sha256']=hashlib.sha256(json.dumps(records,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()).hexdigest()
print(json.dumps(out,ensure_ascii=False,indent=2))
