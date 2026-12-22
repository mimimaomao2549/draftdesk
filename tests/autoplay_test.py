from playwright.sync_api import sync_playwright
p=sync_playwright().start();b=p.chromium.launch(args=['--no-sandbox'])
errs=[];pg=b.new_page(viewport={'width':1440,'height':900});pg.on('pageerror',lambda e:errs.append(str(e)))
pg.route('**/fonts.googleapis.com/**',lambda r:r.abort());pg.route('**/ddragon.leagueoflegends.com/**',lambda r:r.abort())
U=__import__('pathlib').Path(__file__).resolve().parent.parent.joinpath('index.html').as_uri()
pg.goto(U+'#live');pg.evaluate('localStorage.clear()');pg.reload();pg.wait_for_timeout(300)
for i in range(20):
    st=pg.inner_text('#step .now b') if pg.query_selector('#step .now b') else '?'
    c=pg.query_selector('#move .card')
    if not c: print('no card',i);break
    chips=pg.inner_text('#move .card .chips').replace('\n',' | ')
    print(f"{i+1:2} {st:14} {c.get_attribute('data-lock'):12} {pg.inner_text('#move .card .k').splitlines()[-1]:>5}  {chips}")
    pg.keyboard.press('1');pg.wait_for_timeout(30)
pg.goto(U+'#card');pg.wait_for_timeout(200);print(pg.inner_text('#paper')[:500])
print('ERR',errs)
b.close();p.stop()
if errs:
    raise SystemExit(1)
