from playwright.sync_api import sync_playwright
import csv,io
p=sync_playwright().start();b=p.chromium.launch(args=['--no-sandbox'])
errs=[];bad=[];pg=b.new_page(viewport={'width':1440,'height':900});pg.on('pageerror',lambda e:errs.append(str(e)))
for pat in ['**/fonts.googleapis.com/**','**/ddragon.leagueoflegends.com/**']: pg.route(pat,lambda r:r.abort())
U=__import__('pathlib').Path(__file__).resolve().parent.parent.joinpath('index.html').as_uri()
def check(n,ok,info=''):
    print(('ok   ' if ok else 'FAIL ')+n,info)
    if not ok: bad.append(n)
pg.goto(U+'#sheet');pg.evaluate('localStorage.clear()');pg.reload();pg.wait_for_timeout(300)
with pg.expect_download() as d: pg.click('#saveCsv')
check('file name',d.value.suggested_filename=='draftdesk-series.csv',d.value.suggested_filename)
with open(d.value.path(),'rb') as f: raw=f.read()
head=b'\xef\xbb\xbf"Game","Step","Action","Team","Side","Champion","Role","Winner"\r\n'
check('BOM and quoted header',raw.startswith(head),raw[:80])
check('CRLF line endings only',raw.count(b'\n')==raw.count(b'\r\n')==81)
rows=list(csv.reader(io.StringIO(raw.decode('utf-8-sig'),newline='')))[1:]
check('80 data rows',len(rows)==80,len(rows))
check('first data row',rows[:1]==[['1','1','Ban','FLY','Blue','Orianna','','C9']],rows[:1])
check('draft order',[r[:2] for r in rows]==[[str(g),str(s)] for g in range(1,5) for s in range(1,21)])
check('every pick has a role, no ban has one',all(r[2] in ('Ban','Pick') and (r[6]!='')==(r[2]=='Pick') for r in rows))
side=pg.evaluate("(function(){S.series[0].c9='blue';return seriesCsv().split('\\r\\n')[1].split(',')[4]})()")
check('side follows the stored side, not first pick',side=='"Red"',side)
check('no JavaScript errors',not errs,errs)
print('ERR',errs);b.close();p.stop()
if errs or bad: raise SystemExit(1)
