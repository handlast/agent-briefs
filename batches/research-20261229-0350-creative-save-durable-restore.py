import sys, json
from pathlib import Path
from playwright.sync_api import sync_playwright
html=Path(sys.argv[1]).resolve()
chrome=sys.argv[2]
results={}
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=chrome,headless=True,args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--disable-background-networking'])
    context=browser.new_context(viewport={'width':1280,'height':800})
    page=context.new_page()
    errs=[]; external=[]
    page.on('pageerror',lambda e:errs.append(str(e)))
    page.on('request',lambda r:external.append(r.url) if not r.url.startswith(('file:','data:','blob:')) else None)
    page.route('**/*',lambda r:r.continue_() if r.request.url.startswith(('file:','data:','blob:')) else r.abort())
    def boot():
        page.goto(html.as_uri())
        page.wait_for_function("document.querySelector('#parts')?.length===7")
        page.evaluate("""async()=>{window.m=await import('corner/tools/creative_corner/app.mjs');window.T=await import('corner/web/vendor/three/build/three.module.min.js');window.topView=()=>{m.camera.position.set(0,7.5,.01);m.camera.lookAt(0,.18,0);m.camera.updateMatrixWorld();m.renderer.render(m.manual.parent,m.camera)};window.pt=(x,y,z)=>{let v=new T.Vector3(x,y,z).project(m.camera);return[(v.x+1)*innerWidth/2,(1-v.y)*innerHeight/2]};window.snap=()=>({n:m.board.list().length,ids:m.board.list().map(r=>r.id),seed:m.city.district.seed,seedInput:document.querySelector('#seed').value,cityAttached:!!m.city.group.parent,renderCanonical:m.manual.geometry===m.baked.geometry,matBound:m.manual.material===m.city.blockBatches[0].mesh.material,displayVerts:m.manual.geometry.attributes.position.count,bakedVerts:m.baked.geometry.attributes.position.count,footer:document.querySelector('footer').textContent,level:document.querySelector('footer').dataset.level,gl:m.renderer.getContext().getError()})}""")
    def menu(open=True):
        if page.locator('#menu').evaluate('(e)=>e.open')!=open:page.locator('#menu summary').click()
    def clear():
        menu();page.locator('#clear-empty').click();menu(False)
    def place(x,z):
        menu(False);page.locator('#add').click();page.evaluate('topView()')
        xy=page.evaluate('q=>pt(q[0],.18,q[1])',[x,z])
        assert page.evaluate("xy=>document.elementFromPoint(...xy)===document.querySelector('canvas')",xy)
        page.mouse.move(*xy);assert page.evaluate('m.getPlacementPreview()?.valid')
        n=page.evaluate('m.board.list().length');page.mouse.click(*xy)
        assert page.evaluate('m.board.list().length')==n+1
        page.locator('#select-mode').click()
    def save():
        menu();page.locator('#save-scene').click();return page.locator('#scene-json-box').input_value()
    def restore(raw=None):
        menu()
        if raw is not None:page.locator('#scene-json-box').fill(raw)
        page.locator('#restore-scene').click()
        return page.evaluate('snap()')
    def seed(n):
        menu();page.locator('#seed').fill(str(n));page.locator('#district button').click();menu(False)
        assert page.evaluate('m.city.district.seed')==n
    boot();clear();place(0,-.8)
    A=save();assert json.loads(A)['partCount']==1 and json.loads(A)['seed']==11
    assert page.evaluate("localStorage.getItem('vw_creative_scene_v1')")==A
    seed(17);place(0,.8)
    before=page.evaluate('snap()')
    # Real quota exhaustion, isolated ephemeral browser context only, with no user save data.
    fill=page.evaluate("""()=>{let l=0,h=8*1024*1024,last=null;while(l+1<h){const n=(l+h)>>1;try{localStorage.setItem('vw_probe_filler','x'.repeat(n));l=n}catch(e){h=n;last=e.name}}localStorage.setItem('vw_probe_filler','x'.repeat(l));window.storageErrors=[];const orig=Storage.prototype.setItem;Storage.prototype.setItem=function(k,v){try{return orig.call(this,k,v)}catch(e){if(k==='vw_creative_scene_v1')storageErrors.push(e.name);throw e}};return {fillerLength:l,realError:last}}""")
    B=save()
    assert json.loads(B)['partCount']==2 and json.loads(B)['seed']==17
    results['real_quota_failure']={'before':before,'fill':fill,'A_bytes':len(A.encode()),'B_bytes':len(B.encode()),'error':page.evaluate('storageErrors'),'saved_label':page.locator('footer').inner_text(),'durable_A_unchanged':page.evaluate("localStorage.getItem('vw_creative_scene_v1')")==A,'textarea_B':page.locator('#scene-json-box').input_value()==B}
    page.evaluate("localStorage.removeItem('vw_probe_filler')")
    boot();page.locator('#scene-json-box').fill('') if page.locator('#scene-json-box').is_visible() else None
    menu()
    page.locator('#scene-json-box').fill('')
    results['reopen_restore_from_durable']=restore()
    results['normal_cross_seed_restore']=restore(B)
    # Real old city dispose function fault injection; original candidate unmodified.
    page.evaluate("""()=>{const old=m.city;window.oldCity=old;const orig=old.dispose;let once=true;old.dispose=function(...args){if(once){once=false;throw Error('PROBE_CITY_DISPOSE')}return orig.apply(this,args)}}""")
    results['cross_seed_restore_disposal_failure']=restore(A)
    # Fresh page; fail actual manual geometry replacement after a normal cross-seed city switch.
    boot();clear();place(0,-.8)
    results['before_manual_refresh_failure']=page.evaluate('snap()')
    menu()
    page.evaluate("""()=>{const g=m.manual.geometry,orig=g.dispose;let once=true;g.dispose=function(...args){if(once){once=false;throw Error('PROBE_MANUAL_DISPOSE')}return orig.apply(this,args)}}""")
    # Restore B crosses seed normally, then fails in refresh (a distinct fault).
    results['manual_refresh_disposal_failure']=restore(B)
    results['page_errors']=errs;results['external_requests']=external
    print(json.dumps(results,ensure_ascii=False,indent=2))
    context.close();browser.close()
