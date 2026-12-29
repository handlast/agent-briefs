import sys,json,math
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=sys.argv[2],headless=True,args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--disable-background-networking'])
 out=[]
 for x,z,mobile in [(3.3,-1.4,False),(3.3,-1.4,True)]:
  p=b.new_page(viewport={'width':430 if mobile else 1280,'height':900 if mobile else 800},device_scale_factor=1,has_touch=mobile,is_mobile=mobile)
  err=[];net=[]
  p.on('pageerror',lambda e:err.append(str(e)));p.on('request',lambda r:net.append(r.url) if not r.url.startswith(('file:','data:')) else None)
  p.route('**/*',lambda r:r.continue_() if r.request.url.startswith(('file:','data:')) else r.abort())
  p.goto(Path(sys.argv[1]).resolve().as_uri());p.wait_for_function("document.querySelector('#parts').length===7")
  p.evaluate("""async()=>{window.m=await import('corner/tools/creative_corner/app.mjs');window.T=await import('corner/web/vendor/three/build/three.module.min.js');window.pt=(x,y,z)=>{let q=new T.Vector3(x,y,z).project(m.camera),r=document.querySelector('canvas').getBoundingClientRect();return [(q.x+1)*r.width/2+r.left,(1-q.y)*r.height/2+r.top]};window.state=()=>({revision:m.board.revision,records:JSON.stringify(m.board.list()),selected:m.selected,gl:m.renderer.getContext().getError()});window.findMove=(id)=>{const g=m.baked.geometry,idx=g.index,a=g.attributes.position,r=document.querySelector('canvas').getBoundingClientRect(),ray=new T.Raycaster(),rec=m.board.get(id).part;for(let i=0;i<g.drawRange.count;i+=3){if(m.baked.memberAt({faceIndex:i/3})!==id)continue;let v=new T.Vector3();for(let j=i;j<i+3;j++)v.add(new T.Vector3().fromBufferAttribute(a,idx.getX(j)));v.multiplyScalar(1/3);let xy=pt(...v.toArray());for(let dz of [-3,-2.5,3,2.5]){let dest=pt(v.x,v.y,v.z+dz);if([xy,dest].some(([x,y])=>document.elementFromPoint(x,y)?.tagName!=='CANVAS'))continue;ray.setFromCamera(new T.Vector2(2*(xy[0]-r.left)/r.width-1,1-2*(xy[1]-r.top)/r.height),m.camera);let h=ray.intersectObjects([m.manual,m.platform,...m.city.blockBatches.map(b=>b.mesh)],false)[0];if(h?.object===m.manual&&m.baked.memberAt(h)===id)return{xy,dest,dz};}}return null};window.distSupport=(hostId,childId)=>{const h=m.board.get(hostId).part,c=m.board.get(childId).part;let dx=c.origin[0]-h.origin[0],dz=c.origin[1]-h.origin[1],cs=Math.cos(h.yaw),sn=Math.sin(h.yaw),u=dx*cs-dz*sn,v=dx*sn+dz*cs;return {hostOrigin:h.origin,childOrigin:c.origin,hostTop:Math.max(...h.poly.map(p=>p[1])),childBottom:Math.min(...c.poly.map(p=>p[1])),hostWidth:h.meta.widthM,hostDepth:h.meta.depthM,childWidth:c.meta.widthM,childDepth:c.meta.depthM,footprintSeparation:Math.max(0,Math.abs(u)-h.meta.widthM/2-c.meta.widthM/2,Math.abs(v)-h.meta.depthM/2-c.meta.depthM/2),childRecord:m.board.get(childId),hostRecord:m.board.get(hostId)}}}""")
  def click(selector):
   (p.locator(selector).tap() if mobile else p.locator(selector).click())
  def clickworld(xyz):
   xy=p.evaluate('v=>pt(...v)',xyz)
   if mobile:p.touchscreen.tap(*xy)
   else:p.mouse.move(*xy);p.mouse.click(*xy)
  click('#add-slab')
  if mobile:
   for loc in [[x,.18,z],[3,.18,1.1],[2.7,.18,1.9],[-3,.18,1.7],[0,.18,3]]:
    xy=p.evaluate('v=>pt(...v)',loc)
    if 0<xy[0]<430 and 150<xy[1]<650:
     p.touchscreen.tap(*xy);q=p.evaluate('m.getPlacementPreview()')
     if q and q['valid']:break
   click('#confirm-placement')
  else:clickworld([x,.18,z])
  p.wait_for_function('m.board.revision===8 && !m.getAppearanceFeedback().active')
  slab=p.evaluate('m.board.get(m.selected).part');hid=slab['id'];top=max(q[1] for q in slab['poly'])
  click('#add-post');xyz=[slab['origin'][0],top,slab['origin'][1]];xy=p.evaluate('v=>pt(...v)',xyz)
  if mobile:p.touchscreen.tap(*xy)
  else:p.mouse.move(*xy)
  prev=p.evaluate('m.getPlacementPreview()')
  assert prev['valid'] and prev['support']['id']==hid
  if mobile:click('#confirm-placement')
  else:p.mouse.click(*xy)
  p.wait_for_function('m.board.revision===9 && !m.getAppearanceFeedback().active')
  cid=p.evaluate('m.selected');initial=p.evaluate('state()');contact=p.evaluate('([h,c])=>distSupport(h,c)',[hid,cid])
  p.keyboard.press('Escape')
  click('#advanced summary');p.locator('#parts').select_option(hid);click('#advanced summary')
  move=p.evaluate('findMove',hid)
  if not move:
   out.append({'mobile':mobile,'error':'no accessible unobstructed drag endpoints','contact':contact});p.close();continue
  click('#move-selected')
  sx,sy=move['xy'];tx,ty=move['dest']
  if mobile:
   sess=p.context.new_cdp_session(p)
   def touch(typ,point=None):sess.send('Input.dispatchTouchEvent',{'type':typ,'touchPoints':[] if point is None else [{'x':point[0],'y':point[1],'id':1,'radiusX':2,'radiusY':2}]})
   touch('touchStart',(sx,sy));touch('touchMove',((sx+tx)/2,(sy+ty)/2));touch('touchMove',(tx,ty));touch('touchEnd')
  else:
   p.mouse.move(sx,sy);p.mouse.down();p.mouse.move(tx,ty,steps=8);p.mouse.up()
  p.wait_for_timeout(350)
  after=p.evaluate('state()');new=p.evaluate('([h,c])=>distSupport(h,c)',[hid,cid]);click('#undo');p.wait_for_timeout(200)
  undo=p.evaluate('state()');out.append({'mobile':mobile,'placementSupport':prev['support'],'exactChildPreview':prev['part']==contact['childRecord']['part'],'before':contact,'after':new,'move':move,'rev':[initial['revision'],after['revision'],undo['revision']],'childExact':contact['childRecord']==new['childRecord'],'undoExact':initial['records']==undo['records'],'gl':[initial['gl'],after['gl'],undo['gl']],'errors':err,'external':net});p.close()
 b.close()
 print(json.dumps(out,ensure_ascii=False,indent=2))
