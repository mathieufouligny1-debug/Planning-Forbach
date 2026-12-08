"""Construit la page publique (lecture seule) a partir de la page de l'app.
Usage : python3 scripts/build.py APP_HTML CONGES_JSON index.html
APP_HTML    : le document complet de l'app (avec son <script id="data">)
CONGES_JSON : liste [{name,t,from,to,st}] (doc public/conges, champ items)
"""
import json,re,sys,datetime
src,conges,out=sys.argv[1:4]
PAGES='https://mathieufouligny1-debug.github.io/Planning-Forbach/'
s=open(src,encoding='utf-8').read()
m=re.search(r'<script type="application/json" id="data">(.*?)</script>',s,re.S)
d=json.loads(m.group(1));d.pop('showPlan',None)
c=json.load(open(conges,encoding='utf-8'))
if isinstance(c,dict):c=c.get('items',[])
c=[x for x in c if x.get('st')=='ok']
js=json.dumps(d,ensure_ascii=False).replace('<','\\u003c')
s=s[:m.start(1)]+js+s[m.end(1):]
def R(a,b):
    global s
    assert s.count(a)==1,a;s=s.replace(a,b)
R("let PUB=[],pubSent='';","let PUB="+json.dumps(c,ensure_ascii=False).replace('<','\\u003c')+",pubSent='';")
s=re.sub(r"const URL_APP='[^']*'","const URL_APP='"+PAGES+"'",s,count=1)
R("const CL=window.claude;","const CL=null;")
now=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=1))).strftime('%d/%m/%Y à %H:%M')
s=s.replace('<p class="hint" id="calHint"','<p class="hint" style="margin-top:6px">Mis à jour le '+now+'.</p>\n      <p class="hint" id="calHint"',1)
s=re.sub(r'<title>[^<]*</title>','<title>Planning & congés – Carrefour City Forbach</title>',s,count=1)
s=s.replace('<head>','<head>\n<meta name="robots" content="noindex,nofollow">',1)
open(out,'w',encoding='utf-8').write(s)
print('ok',len(c),'absences')
