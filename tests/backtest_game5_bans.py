from playwright.sync_api import sync_playwright
p=sync_playwright().start();b=p.chromium.launch(args=['--no-sandbox'])
errs=[];pg=b.new_page(viewport={'width':1440,'height':900});pg.on('pageerror',lambda e:errs.append(str(e)))
pg.route('**/fonts.googleapis.com/**',lambda r:r.abort());pg.route('**/ddragon.leagueoflegends.com/**',lambda r:r.abort())
U=__import__('pathlib').Path(__file__).resolve().parent.parent.joinpath('index.html').as_uri()
pg.goto(U+'#live');pg.evaluate('localStorage.clear()');pg.reload();pg.wait_for_timeout(300)
real=['Ziggs','Nasus','Orianna','Anivia','Varus','Vayne']
for i,r in enumerate(real):
    st=pg.inner_text('#step .now b')
    top=[c.get_attribute('data-lock') for c in pg.query_selector_all('#move .card')]
    # full ranking position via app internals if exposed
    print(f"{st:12} real={r:8} top3={top} hit={'#%d'%(top.index(r)+1) if r in top else '-'}")
    pg.fill('#q',r);pg.keyboard.press('Enter');pg.wait_for_timeout(60);pg.fill('#q','')
    pg.wait_for_timeout(40)
print('step now',pg.inner_text('#step .now b'),'ERR',errs)
b.close();p.stop()
if errs:
    raise SystemExit(1)
