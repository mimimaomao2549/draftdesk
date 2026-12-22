from playwright.sync_api import sync_playwright
p=sync_playwright().start();b=p.chromium.launch(args=['--no-sandbox'])
errs=[];pg=b.new_page(viewport={'width':1440,'height':900});pg.on('pageerror',lambda e:errs.append(str(e)))
for pat in ['**/fonts.googleapis.com/**','**/ddragon.leagueoflegends.com/**']: pg.route(pat,lambda r:r.abort())
U=__import__('pathlib').Path(__file__).resolve().parent.parent.joinpath('index.html').as_uri()
pg.goto(U+'#live');pg.evaluate('localStorage.clear()');pg.reload();pg.wait_for_timeout(300)
E=pg.evaluate
print('1 ogBest Sion:',E("ogBest('Sion').r+' t'+ogBest('Sion').d.t"), '| Zed tiers:',E("JSON.stringify(Object.keys(OG['Zed']||{}).map(function(r){return r+OG['Zed'][r].t+'/'+OG['Zed'][r].pr}))"))
print('2 card on FLY turn:',E("cardData().lines.slice(0,2).join(' || ')"))
print('3 combo Azir+Syndra:',E("comboState(ctx(),{team:'C9',champs:'Azir, Syndra'}).state"), '| Corki+Nami:',E("comboState(ctx(),{team:'C9',champs:'Ahri, Nami'}).state"))
E("S.pool.push({id:999,team:'C9',role:'TOP',champ:'Fiora',g:0,w:0,tier:'auto',note:''})")
print('4 zero-game Fiora counted:',E("ctx().rem('C9','TOP',false).some(function(p){return p.champ==='Fiora'})"))
E("S.pool.pop()")
print('5 initials:',E("[pt('Maokai'),pt('Malphite'),pt('Vi'),pt('Viego'),pt('Rakan'),pt('Rammus')].map(function(h){return h.match(/>([A-Za-z]+)</)[1]}).join(' ')"))
print('6 dmg X+P+P:',E("(function(){var x=ctx();x.st.picks.C9={TOP:'Gnar',JGL:'Wukong',MID:null,BOT:'Corki',SUP:null};return dmgNeed(x,'C9')})()"))
# 7 game buttons after reopening G1
E("S.series[0].w=null;render()")
print('7 buttons:',E("[].map.call(document.querySelectorAll('#games button'),function(b){return b.textContent.trim()+(b.disabled?'(off)':'')}).join(', ')"))
pg.goto(U+'#live');E('localStorage.clear()');pg.reload();pg.wait_for_timeout(200)
# 8 safe mode on all C9 roles at G5 -> no unrecorded picks
E("ROLES.forEach(function(r){S.safe[r]=1});render()")
for i in range(20): pg.keyboard.press('1');pg.wait_for_timeout(10)
offs=E("(function(){var g=G();return g.a.filter(function(c,k){return ORDER[k].k==='pick'&&actor(g,k)==='C9'&&!S.pool.some(function(p){return p.team==='C9'&&p.champ===c})})})()")
print('8 safe: C9 off-pool picks =',offs,'| move text:',pg.inner_text('#move')[:160].replace('\n',' '))
# 9 redo keeps role
pg.goto(U+'#live');E('localStorage.clear()');pg.reload();pg.wait_for_timeout(200)
print('9 hover preview label:', 'base' in E("(function(){var el=document.querySelector('#grid [data-lock]');el.dispatchEvent(new MouseEvent('mouseover',{bubbles:true}));return document.getElementById('insp').innerText})()"))
print('ERR',errs);b.close();p.stop()
if errs:
    raise SystemExit(1)
