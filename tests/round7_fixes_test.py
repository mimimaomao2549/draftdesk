from playwright.sync_api import sync_playwright
import re
p=sync_playwright().start();b=p.chromium.launch(args=['--no-sandbox'])
errs=[];bad=[];pg=b.new_page(viewport={'width':1440,'height':900});pg.on('pageerror',lambda e:errs.append(str(e)))
for pat in ['**/fonts.googleapis.com/**','**/ddragon.leagueoflegends.com/**']: pg.route(pat,lambda r:r.abort())
U=__import__('pathlib').Path(__file__).resolve().parent.parent.joinpath('index.html').as_uri()
E=pg.evaluate
def check(name,ok,info=''):
    print(('ok   ' if ok else 'FAIL ')+name,info)
    if not ok: bad.append(name)
def fresh():
    pg.goto(U+'#live');E('localStorage.clear()');pg.reload();pg.wait_for_timeout(120)
def enter(L):
    for k in L: pg.fill('#q',k);pg.keyboard.press('Enter');pg.wait_for_timeout(40);pg.fill('#q','')
REAL=['Ziggs','Nasus','Orianna','Anivia','Varus','Vayne']
fresh();check('shipped series is a valid backup',E('validSeries(fresh())'))
# card = Live
enter(REAL+['Pantheon']);d=E("(function(){var d=cardData();return{plan:d.plan.map(function(p){return p.c}),lines:d.lines}})()")
live=[]
for i in range(2): live.append(E("best(ctx(),'C9','pick',1)[0].c"));E("lock(best(ctx(),'C9','pick',1)[0].c)");pg.wait_for_timeout(40)
check('card picks equal Live picks',d['plan']==live,(d,live))
fresh();enter(REAL+['Pantheon','Gnar']);l=' / '.join(E('cardData().lines'));check('no "FLY picks first" on our turn','picks first' not in l,l)
fresh();enter(REAL);print('     if/then at FLY pick 1:',E("ifThen().rows.map(function(r){return r.their+' -> '+r.ours+' ('+r.why+')'})"))
# simulation leaves the board clean
fresh();s0=E('JSON.stringify(S.series)');E('cardData();sim("C9");sim("FLY");ifThen0()');check('look-ahead leaves the board unchanged',E('JSON.stringify(S.series)')==s0)
# blank row
n="ctx().rem('FLY','TOP',false).length"
n0=E(n);pg.goto(U+'#sheet');pg.wait_for_timeout(80);pg.click('#addIntel');check('blank intel row changes nothing',E(n)==n0 and E('S.intel[0].champ')=='')
pg.reload();pg.wait_for_timeout(100);check('blank row survives reload without losing data',E('S.series[0].a.length')==20)
# duplicates
E("S.intel=[{id:1,team:'FLY',role:'TOP',champ:'Vayne',tag:'pocket',note:''},{id:2,team:'FLY',role:'TOP',champ:'Vayne',tag:'scrim',note:''}];S.nextI=3;commit()")
check('same intel twice counts once',E(n)==n0+1,E(n))
E("S.intel=[{id:1,team:'FLY',role:'TOP',champ:'Vayne',tag:'pocket',note:''},{id:2,team:'FLY',role:'TOP',champ:'Teemo',tag:'pocket',note:''}];commit()")
pg.goto(U+'#sheet');pg.wait_for_timeout(80);i=pg.locator('#intelSheet input[data-f=champ]').nth(1);i.fill('Vayne');i.press('Tab');pg.wait_for_timeout(60)
check('duplicate refused with a message',E('S.intel[1].champ')=='Teemo' and 'already has' in pg.inner_text('#intelMsg'),pg.inner_text('#intelMsg'))
# safe mode
s="(function(tag){S.intel=[{id:1,team:'C9',role:'TOP',champ:'Teemo',tag:tag,note:''}];S.safe={TOP:1};commit();return ctx().rem('C9','TOP',false).some(function(p){return p.champ==='Teemo'})})"
check('safe: scrim yes, pocket no',E(s+"('scrim')") and not E(s+"('pocket')"))
# must-ban ends when the role is filled
fresh();E("S.intel=[{id:1,team:'FLY',role:'TOP',champ:'Vayne',tag:'mustban',note:''}];commit()")
check('must-ban first while TOP is open',E("best(ctx(),'C9','ban',1)[0].c")=='Vayne')
E("(function(){var g=G();g.a=['Ziggs','Nasus','Orianna','Anivia','Varus','Shen','Gwen','Gnar','Rakan','Aphelios','Azir','Kalista'];g.ro={Gwen:'TOP'};commit()})()")
check('must-ban off once their TOP is picked',E("mustBan(ctx(),'FLY','Vayne')")is None and E("best(ctx(),'C9','ban',3).map(function(m){return m.c})").count('Vayne')==0)
# card labels
fresh();E("S.intel=[{id:1,team:'FLY',role:'TOP',champ:'Vayne',tag:'pocket',note:''}];commit()");pg.goto(U+'#card');pg.wait_for_timeout(120)
check('card labels staff intel','Vayne (staff intel)' in pg.inner_text('#paper'))
# note follows the data
fresh();t1=pg.inner_text('.note');pg.goto(U+'#sheet');pg.click('#newSeries');pg.click('#newSeries');pg.wait_for_timeout(80);check('header note changes with a new series','23 May' in t1 and '23 May' not in pg.inner_text('.note'))
# one A4 page, busy states
multi=[]
for gi in (0,1,2,3,4):
  for steps in (0,3,6,7,9,12,16):
   for busy in (0,1):
    fresh()
    if gi!=4: E("(function(gi){for(var k=gi;k<5;k++)S.series[k]={first:k%%2?'FLY':'C9',c9:k%%2?'red':'blue',w:null,ro:{},redo:[],a:[]};S.cur=gi;commit()})(%d)"%gi)
    if busy: E("S.safe={TOP:1,JGL:1,MID:1,BOT:1,SUP:1};S.intel=[{id:1,team:'FLY',role:'TOP',champ:'Teemo',tag:'mustban',note:''},{id:2,team:'FLY',role:'MID',champ:'Zoe',tag:'pocket',note:''},{id:3,team:'C9',role:'SUP',champ:'Pyke',tag:'scrim',note:''}];commit()")
    for k in range(steps): pg.keyboard.press('1');pg.wait_for_timeout(5)
    pg.goto(U+'#card');pg.wait_for_timeout(100);pg.emulate_media(media='print');pdf=pg.pdf(format='A4',prefer_css_page_size=True);pg.emulate_media(media='screen')
    if len(re.findall(rb'/Type\s*/Page[^s]',pdf))>1: multi.append((gi+1,steps+1,busy))
check('coach card is one A4 page in 70 states',not multi,multi)
print('ERR',errs);b.close();p.stop()
if errs or bad: raise SystemExit(1)
