import json,sys
src=open('orig.html').read()
DICT=json.load(open(sys.argv[1])) if len(sys.argv)>1 and sys.argv[1]!='-' else {}
out=sys.argv[2] if len(sys.argv)>2 else 'out.html'
test='--test' in sys.argv
def rep(a,b,cnt=1):
    global src
    n=src.count(a)
    assert n==cnt,(n,a[:80])
    src=src.replace(a,b)
# fonts + css
rep('family=Oswald:wght@500;600&family=Public+Sans:wght@400;600;700&display=swap','family=Oswald:wght@500;600&family=Public+Sans:wght@400;600;700&family=IBM+Plex+Sans+Arabic:wght@400;500;600;700&family=Noto+Sans+SC:wght@400;500;700&family=Noto+Sans+JP:wght@400;500;700&family=Noto+Sans+KR:wght@400;500;700&family=Noto+Sans+Devanagari:wght@400;500;700&family=Vazirmatn:wght@400;500;700&display=swap')
rep('white-space:nowrap}\n</style>',
'''white-space:nowrap}
:root{--text:'Public Sans',Arial,Helvetica,sans-serif;--lf:''}
html[lang=ar]{--lf:'IBM Plex Sans Arabic',}html[lang=fa]{--lf:'Vazirmatn',}html[lang=zh-CN]{--lf:'Noto Sans SC',}html[lang=ja]{--lf:'Noto Sans JP',}html[lang=ko]{--lf:'Noto Sans KR',}html[lang=hi]{--lf:'Noto Sans Devanagari',}
html:not([lang=en]):not([lang=es]):not([lang=fr]):not([lang=de]):not([lang=pt]):not([lang=it]):not([lang=id]):not([lang=tr]):not([lang=ru]){--text:'Public Sans',var(--lf) Arial,Helvetica,sans-serif;--display:var(--lf) 'Oswald',Arial,sans-serif}
html:not([lang=en]):not([lang=es]):not([lang=fr]):not([lang=de]):not([lang=pt]):not([lang=it]):not([lang=id]):not([lang=tr]):not([lang=ru]) h1{font-weight:700}
html:not([lang=en]) h1,html:not([lang=en]) header .course,html:not([lang=en]) .card h2{letter-spacing:0}
html[lang=ar] body,html[lang=fa] body,html[lang=hi] body{line-height:1.6}
.seg button{height:auto;min-height:40px;padding:4px 6px;line-height:1.2}
.sr-only{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
dd{text-align:end}#time{text-align:end;unicode-bidi:plaintext}
.ctl,.scrub,input[type=range]{direction:ltr}
header{position:relative}header .course{padding-inline-end:170px}
.lang{position:absolute;top:0;inset-inline-end:0}.lang select{font:700 15px var(--text);padding:8px 12px;border-radius:999px;border:2px solid var(--purple);background:var(--surface);color:var(--purple);cursor:pointer;min-height:42px}
.lang select:focus-visible{outline:3px solid var(--gold);outline-offset:2px}
</style>''')
rep('<header>\n','<header>\n    <label class="lang"><span class="sr-only" id="langLabel">Language</span><select id="lang" aria-labelledby="langLabel"><option value="en" lang="en">English</option><option value="ar" lang="ar">العربية</option><option value="zh" lang="zh-CN">中文（简体）</option><option value="es" lang="es">Español</option><option value="fr" lang="fr">Français</option><option value="de" lang="de">Deutsch</option><option value="ja" lang="ja">日本語</option><option value="ko" lang="ko">한국어</option><option value="it" lang="it">Italiano</option><option value="pt" lang="pt">Português</option><option value="hi" lang="hi">हिन्दी</option><option value="id" lang="id">Bahasa Indonesia</option><option value="tr" lang="tr">Türkçe</option><option value="ru" lang="ru">Русский</option><option value="fa" lang="fa" dir="rtl">فارسی</option></select></label>\n')
# i18n core
core='''let C={};
const LANGS={en:['en','English'],ar:['ar','العربية'],zh:['zh-CN','中文（简体）'],es:['es','Español'],fr:['fr','Français'],de:['de','Deutsch'],ja:['ja','日本語'],ko:['ko','한국어'],it:['it','Italiano'],pt:['pt','Português'],hi:['hi','हिन्दी'],id:['id','Bahasa Indonesia'],tr:['tr','Türkçe'],ru:['ru','Русский'],fa:['fa','فارسی']};
const LFONT={ar:'"IBM Plex Sans Arabic", ',fa:'"Vazirmatn", ',zh:'"Noto Sans SC", ',ja:'"Noto Sans JP", ',ko:'"Noto Sans KR", ',hi:'"Noto Sans Devanagari", '};
let LANG='en';try{const s=localStorage.getItem('rocketlab-lang');if(s&&LANGS[s])LANG=s;else{const n=(navigator.language||'en').slice(0,2).toLowerCase();if(LANGS[n])LANG=n;}}catch(e){}
const DICT=__DICT__;
const NUMRE=/[−-]?\\d[\\d,]*(?:\\.\\d+)?[⁰¹²³⁴⁵⁶⁷⁸⁹⁻]*/g,MISS=new Set();let OUT=new Set();
function tr(s){if(LANG==='en'||s==null)return s;s=String(s);if(OUT.has(s))return s;const D=DICT[LANG]||{};let r;if(D[s]!=null)r=D[s];else{const nums=[];const k=s.replace(NUMRE,m=>{nums.push(m);return '{'+(nums.length-1)+'}';});const t=D[k];if(t==null){MISS.add(k);r=s;}else r=t.replace(/\\{(\\d+)\\}/g,(_,i)=>nums[+i]);}
 if(OUT.size>4000)OUT=new Set();OUT.add(r);return r;}
'''
rep("let C={};\n",core.replace('__DICT__',json.dumps(DICT,ensure_ascii=False)))
rep("""const FF='"Public Sans", Arial, sans-serif';""","""let FF='"Public Sans", Arial, sans-serif';""")
rep("function txt(s,x,y,o){o=o||{};","function txt(s,x,y,o){o=o||{};s=tr(s);ctx.direction=(LANG==='ar'||LANG==='fa')?'rtl':'ltr';")
rep("const wrap=(s,x,y,mw,lh,o)=>{","const wrap=(s,x,y,mw,lh,o)=>{s=tr(s);const cj=LANG==='zh'||LANG==='ja',sp=cj?'':' ';")
rep("s.split(' ').forEach(w=>{const tt=ln?ln+' '+w:w;","(cj?Array.from(s):s.split(' ')).forEach(w=>{const tt=ln?ln+sp+w:w;")
rep("const lab=(px,py,s,col,off)=>{off=off||16;","const lab=(px,py,s,col,off)=>{off=off||16;s=tr(s);")
# UI
rep('const T_=x=>x;','const T_=x=>tr(x);')
rep("b.textContent=s.tab;b.setAttribute('role','tab');","b.textContent=tr(s.tab);b.setAttribute('role','tab');")
rep("lab.textContent=p.label;","lab.textContent=tr(p.label);")
rep("b.textContent=o;b.id=","b.textContent=tr(o);b.id=")
rep("""<label for="'+id+'">'+p.label+'</label>""","""<label for="'+id+'">'+tr(p.label)+'</label>""")
rep("if(o)o.textContent=p.f(P()[p.k]);","if(o)o.textContent=tr(p.f(P()[p.k]));")
rep("$('note').textContent=sim().note;","$('note').textContent=tr(sim().note);")
rep("ro.map(r=>'<dt>'+r[0]+'</dt><dd>'+r[1]+'</dd>')","ro.map(r=>'<dt>'+tr(r[0])+'</dt><dd>'+tr(r[1])+'</dd>')")
rep("cs.list[cs.idx].label:'Custom values';","tr(cs.list[cs.idx].label):tr('Custom values');")
rep("$('stepchip').textContent=cs.idx>=0?'Step '+(cs.idx+1)+' / '+cs.list.length:'Custom';","$('stepchip').textContent=tr(cs.idx>=0?'Step '+(cs.idx+1)+' / '+cs.list.length:'Custom');")
rep("cv.setAttribute('aria-label',s.tab+': '+lab);","cv.setAttribute('aria-label',tr(s.tab)+': '+lab);")
rep("$('bPlay').setAttribute('aria-label',st.play?'Pause':'Play');","$('bPlay').setAttribute('aria-label',tr(st.play?'Pause':'Play'));")
rep("$('time').textContent=s.tfmt(st.t,P());",'$(\'time\').textContent=tr(s.tfmt(st.t,P()));',2)
static='''const STATIC=[['#nojs','t'],['header .course','t'],['header h1','t'],['header p:not(.course):not(.course-by)','t'],['header .course-by','t'],['#licA','t'],['#licB','t'],['#tabs','aria'],['#cv','aria'],
 ['#bReset','aria'],['#bReset','title'],['#bPrev','aria'],['#bPrev','title'],['#bPrev','t'],['#bPlay','title'],['#bNext','aria'],['#bNext','title'],['#bNext','t'],['#scrub','aria'],['#speed','aria'],['#bFull','aria'],['#bFull','title'],
 ['#keyhint','t'],['#readouts','prev'],['#paramCard h2','t'],['#bDefaults','t'],['#note','prev'],['.keys','html']].map(([q,k])=>{const el=document.querySelector(q);if(!el)return null;
  const en=k==='t'?el.textContent:k==='aria'?el.getAttribute('aria-label'):k==='title'?el.getAttribute('title'):k==='html'?el.innerHTML:(k==='prev'?el.previousElementSibling.textContent:'');return{el:k==='prev'?el.previousElementSibling:el,k:k==='prev'?'t':k,en};}).filter(Boolean);
function applyLang(){const ar=LANG==='ar'||LANG==='fa',root=document.documentElement;root.lang=LANGS[LANG][0];root.dir=ar?'rtl':'ltr';FF='"Public Sans", '+(LFONT[LANG]||'')+'Arial, sans-serif';OUT=new Set();document.title=tr('Rocket Lab');
  STATIC.forEach(o=>{const v=tr(o.en);if(o.k==='t')o.el.textContent=v;else if(o.k==='html')o.el.innerHTML=v;else o.el.setAttribute(o.k==='aria'?'aria-label':'title',v);});
  SIMS.forEach(s=>{const b=$('tab-'+s.id);if(b)b.textContent=tr(s.tab);});
  const lb=$('lang');lb.value=LANG;$('langLabel').textContent=tr('Language');
  $('note').textContent=tr(sim().note);$('cvdesc').textContent=tr(DESC[sim().id]||'');buildParams();$('steplabel').textContent='';}
$('lang').addEventListener('change',e=>{LANG=e.target.value;try{localStorage.setItem('rocketlab-lang',LANG);}catch(e2){}applyLang();});
'''
rep("select(fromHash(),false);fit();requestAnimationFrame(frame);",static+"select(fromHash(),false);applyLang();fit();requestAnimationFrame(frame);"+("window.__T={SIMS,st,tr,MISS,setL:l=>{LANG=l;applyLang();}};" if test else ""))
open(out,'w').write(src)
print('built',out,len(src))
