import json,sys
from pathlib import Path
from playwright.sync_api import sync_playwright
rows=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=sys.argv[2],headless=True,args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--disable-background-networking'])
 for w,h,mobile,target in [(1280,800,False,'柜台'),(1280,800,False,'背板'),(430,900,True,'柜台'),(360,740,True,'背板')]:
  p=b.new_page(viewport={'width':w,'height':h},device_scale_factor=.75,has_touch=mobile,is_mobile=mobile)
  err=[];net=[];p.on('pageerror',lambda e:err.append(str(e)));p.route('**/*',lambda r:r.continue_() if r.request.url.startswith(('file:','data:')) else r.abort());p.on('request',lambda r:net.append(r.url) if not r.url.startswith(('file:','data:')) else None)
  p.goto(Path(sys.argv[1]).resolve().as_uri());p.wait_for_function("document.querySelector('#parts').length===7")
  p.evaluate("""async()=>{window.m=await import('corner/tools/creative_corner/app.mjs');window.hash=async a=>Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256',a))).map(v=>v.toString(16).padStart(2,'0')).join('');window.geo=async g=>Promise.all(['position','normal','aCol','aUv','aSem','index'].map(k=>hash((k==='index'?g.index:g.attributes[k]).array)));window.state=async()=>({ids:m.board.list().map(r=>r.id),selected:m.selected,rev:m.board.revision,depth:m.board.historyDepth,source:await hash(new TextEncoder().encode(JSON.stringify(m.board.list()))),geo:await geo(m.baked.geometry),gl:m.renderer.getContext().getError(),audio:m.getAppearanceFeedback().audioPlays,buttons:[...document.querySelectorAll('button:not([hidden])')].filter(x=>x.offsetWidth&&x.offsetHeight).map(x=>[x.id,x.innerText.trim()])})}""")
  p.click('#advanced summary');p.select_option('#parts','corner/'+target);p.click('#advanced summary')
  stock=p.evaluate('state()')
  assert p.locator('#undo').is_disabled()
  (p.tap if mobile else p.click)('[data-role=tile]')
  before=p.evaluate('state()')
  assert before['rev']==stock['rev']+1 and before['ids']==stock['ids']
  p.keyboard.press('Delete');p.keyboard.press('Backspace');p.wait_for_timeout(100)
  after=p.evaluate('state()')
  assert before==after,(before,after)
  # UI undo affects last operation, not selected target.
  if mobile:p.tap('#undo')
  else:p.click('#undo')
  undo=p.evaluate('state()')
  assert before['selected'] in undo['ids'] and len(undo['ids'])==7 and undo['geo']==stock['geo'] and undo['rev']==before['rev']+1 and undo['depth']==before['depth']-1
  core=p.evaluate("""async(target)=>{const {ManualPartTransactionPort}=await import('corner/research/vw_636/manualPartTransaction.mjs'),{bakeCreativeParts}=await import('corner/tools/creative_corner/creative_material_consumer.mjs');const board=new ManualPartTransactionPort('corner'),source=m.board.list();for(const r of source){const t=r.part;board.create({id:t.id,role:t.role,color:t.color,origin:[...t.origin],widthM:t.meta.widthM,height:t.meta.height,depthM:t.meta.depthM,yawRad:t.yaw,baseY:t.meta.baseY,lod:t.lod,seedVal:t.seedVal});}const id='corner/'+target,old=board.get(id),base=board.list(),head=board.historyHead,rev=board.revision,original=bakeCreativeParts(base.map(r=>r.part));const same=JSON.stringify(base.map(r=>r.part))===JSON.stringify(source.map(r=>r.part));const rejected=[];for(let [name,opts] of [['stale-rev',{expectedRevision:rev-1,expectedVersion:old.version}],['stale-version',{expectedRevision:rev,expectedVersion:old.version+1}]]){try{board.remove(id,opts);rejected.push([name,false]);}catch(e){rejected.push([name,true,String(e)])}}const noWrite=board.revision===rev&&board.historyHead===head&&board.get(id)===old;const r=board.remove(id,{expectedRevision:rev,expectedVersion:old.version});const remaining=board.list(),removed=bakeCreativeParts(remaining.map(r=>r.part)),expected=bakeCreativeParts(base.filter(r=>r.id!==id).map(r=>r.part));const allNeighbors=remaining.every(r=>base.find(x=>x.id===r.id)===r);const eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b);const bEq=eq(await geo(removed.geometry),await geo(expected.geometry));const delRev=board.revision;board.undo({expectedRevision:delRev,expectedHead:board.historyHead});const result=board.list(),restored=bakeCreativeParts(result.map(r=>r.part));const res={same,rejected,noWrite,allNeighbors,bEq,oldIds:base.map(r=>r.id),remaining:remaining.map(r=>r.id),restoredIds:result.map(r=>r.id),restoredPart:board.get(id).part===old.part,exactOrder:base.every((r,i)=>r.id===result[i].id),sixBuffersExact:eq(await geo(original.geometry),await geo(restored.geometry)),rev:[rev,delRev,board.revision],depth:board.historyDepth,headExact:board.historyHead===head};for(const q of [original,removed,expected,restored])q.geometry.dispose();return res}""",target)
  post=p.evaluate('state()')
  rows.append(dict(size=[w,h],mobile=mobile,target=target,stock=stock,before=before,after=after,undo=undo,isolated=core,appUnchanged=post==undo,errors=err,external=net))
  p.close()
 b.close()
print(json.dumps(rows,ensure_ascii=False,indent=2))
