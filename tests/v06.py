from playwright.sync_api import sync_playwright
from pathlib import Path
import os
uri=(Path(__file__).resolve().parents[1]/'lab/Boyle.html').as_uri()
with sync_playwright() as p:
 for gl in [True,False]:
  b=p.chromium.launch(executable_path=os.getenv('CHROMIUM','/usr/bin/chromium'),args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'] if gl else ['--no-sandbox','--disable-webgl'])
  page=b.new_page(offline=True,viewport=dict(width=1180,height=820))
  page.on('pageerror',lambda e:print(str(e)[:160]))
  page.goto(uri)
  if gl:page.wait_for_selector('canvas[data-vol="60"]',timeout=5000)
  if gl:
   for btn in ["turn","zoom","home"]:page.click("#"+btn)
  else:assert page.is_visible('#flat')
  page.click('#buttons button');page.click('#next')
  page.focus('#v')
  for v in range(60,19,-5):
   assert page.input_value('#v')==str(v)
   assert abs(float(page.inner_text('#press').split()[0].replace(',','.'))-6000/v)<.06
   if gl:assert page.get_attribute('canvas','data-vol')==str(v)
   if v==30:
    page.click('#buttons button');assert '200 kPa' in page.inner_text('#msg')
    if gl and os.getenv('CAPTURE'):page.screenshot(path='/tmp/demo.png')
   page.press('#v','ArrowLeft')
  page.click('#next');page.click('#next');page.click('#buttons button');assert 'Correcto' in page.inner_text('#msg')
  page.set_viewport_size(dict(width=360,height=760))
  for i in range(4):
   assert page.evaluate('document.documentElement.scrollWidth<=360')
   if i!=3:page.click('#back')
  page.click('#reset');assert page.input_value('#v')=='60'
  print('OK',gl)
  b.close()
