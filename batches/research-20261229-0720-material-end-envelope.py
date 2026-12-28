from pathlib import Path
from playwright.sync_api import sync_playwright
import json,sys,math
html=Path(sys.argv[1]).resolve()
out=[]
# The logical extent changes within a terminal gap for four patterns. Solid is positive control.
cases=[('slats','widthM',1.64,1.79),('thinRibs','widthM',1.15,1.32),('runningBond','height',1.66,1.675),('precast','widthM',2.225,2.245),('solid','widthM',1.64,1.79)]
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=sys.argv[2],headless=True,args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--disable-background-networking'])
 for recipe,axis,a,bv in cases:
  p=b.new_page(viewport={'width':1280,'height':800},device_scale_factor=.75)
  err=[];net=[];p.on('pageerror',lambda e:err.append(str(e)));p.route('**/*',lambda r:r.continue_() if r.request.url.startswith(('file:','data:')) else r.abort());p.on('request',lambda r:net.append(r.url) if not r.url.startswith(('file:','data:')) else None)
  p.goto(html.as_uri());p.wait_for_function("document.querySelector('#parts').length===7")
  p.evaluate("""async()=>{window.m=await import('corner/tools/creative_corner/app.mjs');window.T=await import('corner/web/vendor/three/build/three.module.min.js');window.state=async()=>{const id=m.selected,r=m.board.get(id),part=r.part,g=m.baked.geometry,xyz=g.attributes.position,idx=g.index,co=Math.cos(part.yaw),si=Math.sin(part.yaw);let xs=[],ys=[],zs=[],ts=0,bytes=[];for(let i=0;i<g.drawRange.count;i+=3){if(m.baked.memberAt({faceIndex:i/3})!==id)continue;ts++;for(let j=i;j<i+3;j++){const v=idx.getX(j),x=xyz.getX(v)-part.origin[0],z=xyz.getZ(v)-part.origin[1];xs.push(co*x-si*z);ys.push(xyz.getY(v));zs.push(si*x+co*z)}}const bounds=a=>[Math.min(...a),Math.max(...a)],xb=bounds(xs),yb=bounds(ys),zb=bounds(zs),pbx=bounds(part.poly.map(v=>v[0])),pby=bounds(part.poly.map(v=>v[1])),children=m.baked.children.filter(c=>c.sourceId===id),hit=(x,y)=>{const front=part.z[1]+3,ray=new T.Raycaster(new T.Vector3(part.origin[0]+co*x+si*front,y,part.origin[1]-si*x+co*front),new T.Vector3(-si,0,-co));return ray.intersectObject(m.manual).filter(h=>m.baked.memberAt(h)===id).length};const child=children[0].part,cp=bounds(child.poly.map(v=>v[0])),cq=bounds(child.poly.map(v=>v[1]));const gaps=[pbx[1]-xb[1],pby[1]-yb[1]];let tail=null;if(gaps[0]>.001)tail={axis:'x',point:[(pbx[1]+xb[1])/2,(cq[0]+cq[1])/2],hits:hit((pbx[1]+xb[1])/2,(cq[0]+cq[1])/2)};else if(gaps[1]>.001)tail={axis:'y',point:[(cp[0]+cp[1])/2,(pby[1]+yb[1])/2],hits:hit((cp[0]+cp[1])/2,(pby[1]+yb[1])/2)};for(const k of ['position','normal','aCol','aUv','aSem','index']){let a=(k==='index'?g.index:g.attributes[k]).array;bytes.push(Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256',a))).map(v=>v.toString(16).padStart(2,'0')).join(''))};return {selected:id,source:part,revision:m.board.revision,depth:m.board.historyDepth,version:r.version,records:m.board.list().map(r=>r.part),bounds:{physicalX:xb,physicalY:yb,physicalZ:zb,logicalX:pbx,logicalY:pby,logicalZ:part.z},gaps,children:children.length,triangles:ts,positiveRay:hit((cp[0]+cp[1])/2,(cq[0]+cq[1])/2),tailRay:tail,bufferHashes:bytes,ui:document.querySelector('#selection').textContent,footer:document.querySelector('footer').textContent,gl:m.renderer.getContext().getError()}}}""")
  p.locator('#advanced summary').click()
  def dim(key,value):
   p.locator('#'+key).fill(str(value));p.locator('#'+key).press('Enter');p.wait_for_timeout(100)
  # Set baseline size while existing solid, then selected construction (actual user UI).
  dim('widthM',a if axis=='widthM' else 1.8);dim('height',a if axis=='height' else 1.2);dim('depthM',.18)
  p.locator('#advanced summary').click();p.locator('#construction-select').select_option(recipe);p.wait_for_timeout(100)
  s1=p.evaluate('state()')
  p.locator('#advanced summary').click();dim(axis,bv);p.locator('#advanced summary').click();s2=p.evaluate('state()')
  p.locator('#undo').click();p.wait_for_timeout(100);s3=p.evaluate('state()')
  out.append({'recipe':recipe,'axis':axis,'A':s1,'B':s2,'A2':s3,'err':err,'external':net})
  p.close()
 b.close()
for row in out:
 for key in ['A','B','A2']:
  d=row[key];import hashlib
  d['recordsHash']=hashlib.sha256(json.dumps(d.pop('records'),ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()).hexdigest()
print(json.dumps(out,ensure_ascii=False,indent=2))
