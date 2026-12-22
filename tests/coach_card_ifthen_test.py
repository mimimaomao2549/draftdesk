from playwright.sync_api import sync_playwright
import time
p=sync_playwright().start();b=p.chromium.launch(args=['--no-sandbox'])
errs=[];pg=b.new_page(viewport={'width':1440,'height':900});pg.on('pageerror',lambda e:errs.append(str(e)))
for pat in ['**/fonts.googleapis.com/**','**/ddragon.leagueoflegends.com/**']: pg.route(pat,lambda r:r.abort())
U=__import__('pathlib').Path(__file__).resolve().parent.parent.joinpath('index.html').as_uri()
pg.goto(U+'#live');pg.evaluate('localStorage.clear()');pg.reload();pg.wait_for_timeout(300)
before=pg.evaluate('JSON.stringify(G().a)')
for n in range(0,20,3):
    t=time.time();r=pg.evaluate("JSON.stringify(ifThen())");dt=time.time()-t
    print('step',n+1,'%.2fs'%dt,r[:260])
    for k in range(3): pg.keyboard.press('1');pg.wait_for_timeout(15)
pg.goto(U+'#live');pg.evaluate('localStorage.clear()');pg.reload();pg.wait_for_timeout(200)
pg.goto(U+'#card');pg.wait_for_timeout(300)
print('state unchanged:',pg.evaluate('JSON.stringify(G().a)')==before)
print(pg.inner_text('#paper')[:700])
pg.emulate_media(media='print');pg.pdf(path='card.pdf',format='A4') if False else None
print('ERR',errs);b.close();p.stop()
if errs:
    raise SystemExit(1)
