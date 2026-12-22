from playwright.sync_api import sync_playwright
p=sync_playwright().start();b=p.chromium.launch(args=['--no-sandbox'])
errs=[];bad=[];pg=b.new_page(viewport={'width':1440,'height':900});pg.on('pageerror',lambda e:errs.append(str(e)))
for pat in ['**/fonts.googleapis.com/**','**/ddragon.leagueoflegends.com/**']: pg.route(pat,lambda r:r.abort())
U=__import__('pathlib').Path(__file__).resolve().parent.parent.joinpath('index.html').as_uri()
E=pg.evaluate
def check(n,ok,info=''):
    print(('ok   ' if ok else 'FAIL ')+n,info)
    if not ok: bad.append(n)
def fresh(): pg.goto(U+'#live');E('localStorage.clear()');pg.reload();pg.wait_for_timeout(120)
fresh()
# 1 reopen G3, try to pick a champion banned in G4
E("S.cur=2;S.series[2].w=null;S.series[2].a.pop();commit()")
b4=E("S.series[3].a.filter(function(c,i){return ORDER[i].k==='ban'})")
msg=E("legal(ctx(),%r)"%b4[0]);check('pick banned in a later game is refused','later game' in msg,msg)
E("lock(%r)"%b4[0]);check('series stays valid',E('validSeries(S)'))
# 2 no ban targets once bans are over / during pick phase
fresh();E("(function(){var g=G();for(var i=0;i<17;i++){var t=actor(g,g.a.length),m=best(ctx(),t,ORDER[g.a.length].k,1)[0];lock(m.c)}})()")
d=E("cardData().bans.length");check('no ban targets after the last ban',d==0,d)
fresh();E("G().a=['Ziggs','Nasus','Orianna','Anivia','Varus','Vayne'];commit()")
check('no ban targets in pick phase 1',E("cardData().bans.length")==0)
check('at most 3 top lines',E("cardData().lines.length")<=3)
# 3 print renders the card
fresh();E("G().a=['Ziggs'];commit()");pg.goto(U+'#live');pg.wait_for_timeout(80);E("G().a.push('Nasus');commit()")
pg.emulate_media(media='print');E("window.dispatchEvent(new Event('beforeprint'))");txt=pg.inner_text('#paper');pg.emulate_media(media='screen')
check('print from Live shows the current card','step 3/20' in txt,txt[:120])
# 4 validation
check('cur 99 rejected',not E("(function(){var s=JSON.parse(JSON.stringify(S));s.cur=99;return validSeries(s)})()"))
check('bad intel team rejected',not E("(function(){var s=JSON.parse(JSON.stringify(S));s.intel=[{team:'X',role:'TOP',champ:'Vayne',tag:'pocket'}];return validSeries(s)})()"))
check('shipped data valid',E('validSeries(fresh())'))
# chip for intel on existing champ
fresh();E("S.intel=[{id:1,team:'FLY',role:'JGL',champ:'Nasus',tag:'scrim',note:''}];commit()")
c=E("(function(){var m=score(ctx(),'C9','Nasus','ban');return chips(ctx(),'C9',m)})()");check('existing champ intel is visible','staff scrim' in c)
print('ERR',errs);b.close();p.stop()
if errs or bad: raise SystemExit(1)
