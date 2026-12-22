from playwright.sync_api import sync_playwright
p=sync_playwright().start();b=p.chromium.launch(args=['--no-sandbox'])
errs=[];pg=b.new_page(viewport={'width':1440,'height':900});pg.on('pageerror',lambda e:errs.append(str(e)))
for pat in ['**/fonts.googleapis.com/**','**/ddragon.leagueoflegends.com/**']: pg.route(pat,lambda r:r.abort())
U=__import__('pathlib').Path(__file__).resolve().parent.parent.joinpath('index.html').as_uri()
pg.goto(U+'#live');pg.evaluate('localStorage.clear()');pg.reload();pg.wait_for_timeout(300)
print('header:',pg.inner_text('#matchup')[:80].replace('\n',' '))
print('note:',pg.inner_text('.note')[:90])
# fearless guard: Gnar? picked G5 real later; Corki picked G1 by C9 -> locked
pg.fill('#q','Corki');pg.keyboard.press('Enter');pg.wait_for_timeout(80)
g=pg.query_selector('#move .guard');print('guard:',g.inner_text()[:100] if g else None)
if not g or 'Corki' not in g.inner_text():
    raise AssertionError('Fearless guard message did not appear after typing Corki')
pg.fill('#q','');pg.keyboard.press('Escape')
for i in range(20): pg.keyboard.press('1');pg.wait_for_timeout(15)
pg.click('[data-win=C9]');pg.wait_for_timeout(80)
print('after G5:',pg.inner_text('#step')[:80].replace('\n',' '))
pg.goto(U+'#sheet');pg.wait_for_timeout(100);pg.fill('#paste',"C9\tTOP\tFake\t-1\t-2\nFLY\tMID\tAurora\t4\t3");pg.click('#doPaste');print('tsv:',pg.inner_text('#sheetMsg')[:120])
pg.goto(U+'#players');pg.wait_for_timeout(150);print('players:',pg.inner_text('#v-players') if pg.query_selector('#v-players') else pg.inner_text('main')[:160].replace('\n',' | '))
pg.goto(U+'#method');pg.wait_for_timeout(100);print('method has rep:', 'repeating' in pg.inner_text('#v-method'))
m=b.new_page(viewport={'width':390,'height':844})
m.on('pageerror',lambda e:errs.append(str(e)))
for pat in ['**/fonts.googleapis.com/**','**/ddragon.leagueoflegends.com/**']: m.route(pat,lambda r:r.abort())
for v in ['live','prep','players','card','sheet','method']:
    m.goto(U+'#'+v);m.wait_for_timeout(120)
    width=m.evaluate('document.documentElement.scrollWidth')
    print(v,width)
    if width>390:
        raise AssertionError(f'{v} view is wider than 390 px: {width}px')
print('ERR',errs);b.close();p.stop()
if errs:
    raise SystemExit(1)
