"""Optional dev validation: Chromium, real DOM, app/domain code. Storage is adapted because navigation is blocked in the test environment. No network."""
import pathlib, re, hashlib, json, os
from playwright.sync_api import sync_playwright
base=pathlib.Path(__file__).resolve().parent.parent
out=pathlib.Path(os.environ.get('SA_SHOTS',base/'docs'/'capturas'));out.mkdir(parents=True,exist_ok=True)
html=(base/'index.html').read_text(encoding='utf-8');css=(base/'styles.css').read_text(encoding='utf-8');html=html.replace('<link rel="stylesheet" href="styles.css">','<style>'+css+'</style>');html=re.sub(r'<script src="[^"]+" defer></script>','',html)
script='\n'.join((base/f).read_text(encoding='utf-8') for f in ['seed.js','storage.js','app.js'])
with sync_playwright() as pw:
 browser=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True)
 p=browser.new_page(viewport={'width':1440,'height':900},device_scale_factor=1,accept_downloads=True);p.set_default_timeout(5000)
 errors=[];p.on('pageerror',lambda e:errors.append(str(e)));p.on('dialog',lambda d:d.accept())
 p.set_content(html);p.evaluate('''()=>{const make=()=>{const m=new Map;return {getItem:k=>m.has(k)?m.get(k):null,setItem:(k,v)=>m.set(k,String(v)),removeItem:k=>m.delete(k)}};Object.defineProperty(window,'localStorage',{value:make()});Object.defineProperty(window,'sessionStorage',{value:make()});}''');p.add_script_tag(content=script);p.locator('#loginView').wait_for(state='visible');p.screenshot(path=str(out/'login.png'));checks=0
 def nav(target):
  global checks
  p.locator(f'#nav [data-nav={target}]').click();p.locator('#content').wait_for(state='visible');p.wait_for_timeout(70);checks+=1
 def login(name):
  global checks
  p.locator('#username').fill(name);p.locator('#password').fill('Demo@2026!');p.locator('.login-submit').click();p.locator('#appView').wait_for(state='visible');checks+=1
 def logout():
  p.locator('#logoutBtn').click();p.locator('#loginView').wait_for(state='visible')
 for role,user,targets in [('admin','admin',['dashboard','users','students','classes','subjects','offerings','enrollments','assessments','grades','lessons','attendance','alerts','materials','interventions','reports','audit','settings']),('coordinator','coord',['dashboard','students','classes','subjects','offerings','enrollments','assessments','grades','lessons','attendance','alerts','materials','interventions','reports']),('teacher','prof',['dashboard','schedule','students','offerings','enrollments','assessments','grades','lessons','attendance','alerts','materials','interventions','reports']),('student','manuel',['dashboard','schedule','assessments','grades','attendance','alerts','materials','interventions','reports'])]:
  login(user)
  for target in targets:
   nav(target)
   if target=='reports':p.locator('#reportResults table').wait_for(state='visible')
   if (role,target) in [('admin','dashboard'),('admin','offerings'),('admin','students'),('admin','settings'),('admin','reports'),('coordinator','dashboard'),('coordinator','interventions'),('teacher','grades'),('teacher','attendance'),('student','dashboard'),('student','alerts'),('student','schedule')]:p.screenshot(path=str(out/f'{role}_{target}.png'))
  if role=='admin':
   nav('reports')
   with p.expect_download() as d:p.locator('[data-action=csv]').click()
   assert d.value.suggested_filename=='sa_relatorio.csv';checks+=1
  if role=='teacher':
   nav('grades');p.locator('[data-action=edit]').first.click();p.locator('#dialog').wait_for(state='visible');p.screenshot(path=str(out/'teacher_grade_edit.png'));p.locator('#f_value').fill('9');p.locator('#saveBtn').click();p.locator('#dialog').wait_for(state='hidden');assert p.evaluate("JSON.parse(localStorage.getItem(SA_LOCAL.KEY)).grades.some(g=>g.id===1&&g.value===9)");checks+=1
  if role=='student':
   assert p.evaluate("S.metrics.some(m=>m.mean===6&&m.frequency===50)");checks+=1
  logout()
 assert not errors,errors
 print(f'{checks} verificações de interface concluídas. Nenhum erro JavaScript durante os fluxos. Capturas: {len(list(out.glob("*.png")))}.')
 print('Navegação de arquivo bloqueada no ambiente; DOM Chromium com storage simulado e PBKDF2 local implementado em JavaScript. Não representa homologação file://.')
 browser.close()
