from playwright.sync_api import sync_playwright
p=sync_playwright().start();b=p.chromium.launch(args=['--no-sandbox'])
errs=[];pg=b.new_page(viewport={'width':1440,'height':900});pg.on('pageerror',lambda e:errs.append(str(e)))
for pat in ['**/fonts.googleapis.com/**','**/ddragon.leagueoflegends.com/**']: pg.route(pat,lambda r:r.abort())
U=__import__('pathlib').Path(__file__).resolve().parent.parent.joinpath('index.html').as_uri()
pg.goto(U+'#live');pg.evaluate('localStorage.clear()');pg.reload();pg.wait_for_timeout(200)
E=pg.evaluate
for k in range(5): pg.keyboard.press('1');pg.wait_for_timeout(15)
print('C9 ban3 before intel:',E("best(ctx(),'C9','ban',3).map(function(m){return m.c}).join(',')"))
# add via UI
pg.goto(U+'#sheet');pg.wait_for_timeout(150);pg.click('#addIntel');pg.wait_for_timeout(100)
print('row:',pg.inner_text('#intelSheet tbody tr')[:80].replace('\n',' '))
pg.goto(U+'#live');pg.wait_for_timeout(150)
print('C9 ban3 with FLY pocket Vayne (TOP):',E("best(ctx(),'C9','ban',3).map(function(m){return m.c+' '+(m.v2||m.v).toFixed(2)}).join(', ')"))
print('card chips:',pg.inner_text('#move .card')[:200].replace('\n',' | '))
E("S.intel[0].tag='mustban';commit()")
print('must-ban:',E("best(ctx(),'C9','ban',3).map(function(m){return m.c+' '+(m.v2||m.v).toFixed(2)}).join(', ')"))
pg.goto(U+'#players');pg.wait_for_timeout(150)
E("S.intel[0].tag='pocket';commit()")
print('players intel strip:', 'Staff intel' in pg.inner_text('#v-players'))
# bad champion name rejected
pg.goto(U+'#sheet');pg.wait_for_timeout(150);pg.fill('#intelSheet input[data-f=champ]','Fakechamp');pg.press('#intelSheet input[data-f=champ]','Tab');pg.wait_for_timeout(80)
print('bad name kept old:',E("S.intel[0].champ"))
# backup roundtrip
d=E("JSON.stringify(S)");E("localStorage.clear()");print('valid backup:',E("validSeries(JSON.parse(%r))"%d))
print('ERR',errs);b.close();p.stop()
if errs:
    raise SystemExit(1)
