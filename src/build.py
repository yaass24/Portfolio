import re
import os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT=os.path.join(ROOT,'index.html')
src=open(OUT,encoding='utf-8').read()
head_meta=re.search(r'(<meta property="og:type".*?<meta name="theme-color" content="[^"]*">)',src,re.S).group(1)
# doodle theme: cream favicon + theme color
head_meta=re.sub(r'<link rel="icon"[^\n]*>',"""<link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'><rect x='3' y='3' width='58' height='58' rx='18' fill='%23ffc933' stroke='%231d1d1b' stroke-width='5'/><text x='50%' y='56%' dominant-baseline='middle' text-anchor='middle' font-family='Arial' font-weight='800' font-size='36' fill='%231d1d1b'>Y</text></svg>">""",head_meta)
head_meta=re.sub(r'<meta name="theme-color" content="[^"]*">','<meta name="theme-color" content="#fbf6e9">',head_meta)
head_meta=head_meta.replace('assets/og.png','assets/og-v2.png')
quote_motto=re.search(r'<p class="motto">(.*?)</p>',src,re.S).group(1)
def T(a,e): return f'<span class="ar">{a}</span><span class="en">{e}</span>'
LI='https://www.linkedin.com/in/yasmin-almomen-9a45a13a5'
GM='mailto:yasssssmin38@gmail.com'

INK='currentColor'
def sq(x,y,f='#fffdf6'): return f'<rect x="{x-7}" y="{y-7}" width="14" height="14" fill="{f}" stroke="currentColor" stroke-width="3"/>'
def pen(x,y): return f'<g transform="translate({x} {y})" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round"><path d="M0 80 C80 0 160 160 240 80"/><path d="M0 80 L80 0 M240 80 L160 160" stroke-dasharray="2 7"/>{sq(0,80)}{sq(240,80)}{sq(80,0,"#ffe11f")}{sq(160,160,"#ffe11f")}</g>'
def cross(x,y,c='#ee5a52'): return f'<path d="M{x-12} {y}h24M{x} {y-12}v24" stroke="{c}" stroke-width="6" stroke-linecap="round"/>'
def dots(x,y,n=4): return '<g fill="currentColor" opacity=".55">'+''.join(f'<circle cx="{x+i*16}" cy="{y+j*16}" r="2.6"/>' for i in range(n) for j in range(3))+'</g>'
AV_SYM="""<svg width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false"><defs><clipPath id="avc"><circle cx="100" cy="100" r="94"/></clipPath></defs><symbol id="av" viewBox="0 0 200 200">
<circle cx="100" cy="100" r="94" fill="#fbf1e6"/>
<g clip-path="url(#avc)"><g transform="translate(22 30) scale(.78)" stroke="#1d1d1b" stroke-width="4.5" stroke-linejoin="round" stroke-linecap="round">
<path d="M-6 240 C-2 192 26 174 62 166 L138 166 C174 174 202 192 206 240 Z" fill="#1a1a1a"/>
<path d="M100 188 V240" fill="none" stroke="#555" stroke-width="3"/>
<path d="M100 38 C130 38 146 60 146 88 C146 108 141 122 143 134 C145 148 154 158 172 166 C184 172 190 180 192 190 C164 182 132 190 104 190 C78 190 50 184 26 192 L8 196 C14 178 30 168 50 160 C60 148 59 136 57 122 C55 106 53 94 55 82 C58 58 72 38 100 38 Z" fill="#2a2a2a"/>
<path d="M100 60 C117 60 129 78 129 101 C129 124 117 140 100 140 C83 140 71 124 71 101 C71 78 83 60 100 60 Z" fill="#f8dfbf"/>
<path d="M129 112 C128 136 114 150 94 156 C78 160 62 164 46 172 C62 180 92 180 116 172 C138 164 150 152 150 140 C144 134 136 124 129 112 Z" fill="#333"/>
<g fill="none" stroke="#5a5a5a" stroke-width="2.6">
<path d="M64 100 C62 122 64 140 72 152"/><path d="M136 100 C138 116 138 130 134 142"/>
<path d="M72 166 C92 168 120 160 140 150"/><path d="M30 186 C46 180 62 178 80 180"/><path d="M152 170 C164 172 176 176 186 182"/>
</g>
</g></g>
<circle cx="100" cy="100" r="94" fill="none" stroke="#1d1d1b" stroke-width="5"/>
</symbol></svg>"""
HERO_ART=('<svg class="dd" viewBox="0 0 420 420" aria-hidden="true">'
 '<rect x="14" y="40" width="74" height="74" fill="#5fbf4a" stroke="currentColor" stroke-width="3"/>'+sq(14,40)+sq(88,40)+sq(14,114)+sq(88,114)+
 '<polygon points="336,22 406,128 300,118" fill="#5a7bea" stroke="currentColor" stroke-width="3" stroke-linejoin="round"/>'
 '<path d="M330 400 a62 62 0 0 1 84 -84 z" fill="#ee5a52" stroke="currentColor" stroke-width="3"/>'
 '<rect x="30" y="330" width="44" height="44" fill="#ffe11f" stroke="currentColor" stroke-width="3" transform="rotate(-8 52 352)"/>'
 +cross(380,210)+cross(150,22,'#74c7e3')+dots(250,20,3)+dots(20,236,3)+'</svg>'
)
INTRO_DD_M=('<svg viewBox="0 0 400 860" preserveAspectRatio="xMidYMid slice" aria-hidden="true">'
 '<g stroke="currentColor" stroke-width="3" fill="#ffe11f"><rect x="150" y="70" width="120" height="50"/><path d="M180 70V120M210 70V120M240 70V120M150 95H270" fill="none"/></g>'
 '<rect x="26" y="110" width="80" height="80" fill="#5fbf4a" stroke="currentColor" stroke-width="3"/>'+sq(26,110)+sq(106,110)+sq(26,190)+sq(106,190)+
 '<polygon points="320,150 392,260 282,250" fill="#5a7bea" stroke="currentColor" stroke-width="3" stroke-linejoin="round"/>'
 '<rect x="360" y="300" width="30" height="190" fill="#ee5a52" stroke="currentColor" stroke-width="3"/>'
 '<path d="M-10 520 a70 70 0 0 1 100 -100 z" fill="#ee5a52" stroke="currentColor" stroke-width="3"/>'
 '<rect x="250" y="740" width="170" height="80" fill="#74c7e3" stroke="currentColor" stroke-width="3"/>'
 '<polygon points="300,630 360,730 240,730" fill="none" stroke="currentColor" stroke-width="4" stroke-linejoin="round"/>'
 '<rect x="40" y="700" width="56" height="56" fill="#ffe11f" stroke="currentColor" stroke-width="3" transform="rotate(-10 68 728)"/>'
 '<circle cx="40" cy="300" r="20" fill="#74c7e3" stroke="currentColor" stroke-width="3"/>'
 +cross(330,90)+cross(60,620,'#74c7e3')+cross(200,800,'#ee5a52')+dots(120,640,4)+dots(300,560,3)+'</svg>')
INTRO_DD=('<svg viewBox="0 0 1600 900" preserveAspectRatio="xMidYMid slice" aria-hidden="true">'
 '<rect x="150" y="120" width="120" height="120" fill="#5fbf4a" stroke="currentColor" stroke-width="3"/>'+sq(150,120)+sq(270,120)+sq(150,240)+sq(270,240)+
 '<polygon points="1300,110 1420,280 1240,262" fill="#5a7bea" stroke="currentColor" stroke-width="3" stroke-linejoin="round"/>'
 '<path d="M1300 820 a110 110 0 0 1 150 -150 z" fill="#ee5a52" stroke="currentColor" stroke-width="3"/>'
 '<rect x="200" y="640" width="70" height="70" fill="#ffe11f" stroke="currentColor" stroke-width="3" transform="rotate(-10 235 675)"/>'
 '<circle cx="1180" cy="520" r="34" fill="#74c7e3" stroke="currentColor" stroke-width="3"/>'
 +'<rect x="1440" y="60" width="44" height="300" fill="#ee5a52" stroke="currentColor" stroke-width="3"/>'
 '<path d="M1380 330 H1600 M1400 300 V420" stroke="currentColor" stroke-width="3"/>'
 '<g stroke="currentColor" stroke-width="3" fill="#ffe11f"><rect x="300" y="60" width="160" height="70"/><path d="M340 60V130M380 60V130M420 60V130M300 95H460" fill="none"/></g>'
 '<rect x="1060" y="760" width="230" height="110" fill="#74c7e3" stroke="currentColor" stroke-width="3"/>'
 '<polygon points="1110,590 1200,740 1020,740" fill="none" stroke="currentColor" stroke-width="5" stroke-linejoin="round"/>'
 '<path d="M1010 330 l52 18 -22 8 14 22 -10 6 -14 -22 -16 14 z" fill="currentColor"/>'
 +pen(80,400)+cross(470,180)+cross(1120,180,'#74c7e3')+cross(1460,480,'#ffe11f')+dots(380,760,5)+dots(1080,700,4)+'</svg>')

def frame(fid,path,x,y,w,h,inner,cls=''):
    return f'''
  <section class="fr {cls}" id="{fid}" data-x="{x}" data-y="{y}" data-w="{w}" data-h="{h}" style="left:{x}px;top:{y}px;width:{w}px;min-height:{h}px">
    <div class="fr-bar"><i></i><i></i><i></i><span>{path}</span><button class="fr-zoom" aria-label="zoom">⤢</button></div>
    <div class="fr-body">{inner}</div>
  </section>'''

hero=frame('hero','yasmin@portfolio — zsh',1250,480,1000,560,f'''
      <div class="hero-g"><div class="hero-t">
      <h1><span class="hl">{T('ياسمين المؤمن','Yasmin Almomen')}</span><em>{T('Yasmin Almomen','ياسمين المؤمن')}</em></h1>
      <p class="tag1">{T('أبني حلولًا رقمية <mark>لمشاكل حقيقية</mark>','I build digital solutions for <mark>real problems</mark>')}</p>
      <p class="sub">{T('طالبة نظم معلومات حاسوبية في السنة الأخيرة · جامعة الإمام عبدالرحمن بن فيصل','Final-year Computer Information Systems student · Imam Abdulrahman Bin Faisal University')}</p>
      <div class="row"><button class="btn acc" data-go="projects">{T('استكشف أعمالي ←','explore my work →')}</button><button class="btn" data-go="contact">{T('تواصل معي','Contact me')}</button><a class="btn cv-btn" href="assets/cv.pdf" download hidden>{T('السيرة الذاتية ↓','Résumé ↓')}</a></div></div><div class="hero-art" aria-hidden="true">{HERO_ART}</div></div>''','f-hero')

quote=frame('quote','~/quote.txt',1250,160,1000,260,f'''
      <blockquote>{T('«إن العالم يعيش في زمن الابتكارات العلمية والتقنية غير المسبوقة، وآفاق النمو غير المحدودة»','“The world is living in an era of unprecedented scientific and technological innovation, and limitless horizons for growth.”')}</blockquote>
      <cite>{T('صاحب السمو الملكي الأمير محمد بن سلمان بن عبدالعزيز آل سعود','HRH Prince Mohammed bin Salman bin Abdulaziz Al Saud')}</cite>''','f-quote')

def proj(fid,x,img,ar,en,hook,desc,typ,tools,st,urls,cls='',extra='',y=1440):
    stc,sa,se=st
    labels=[('جرّب','Try it',1),('Figma','Figma',0),('GitHub','GitHub',0)]
    if not img: labels=[('تابعني لتعرفه أولًا','Follow to see it first',1)]
    lk=''.join(f'<a href="{u}" target="_blank" rel="noopener" class="btn{" acc" if p else ""} sm">{T(a,e)} ↗&#xFE0E;</a>' for u,(a,e,p) in zip(urls,labels) if u)
    SZ={'hajar': ['assets/hajar-logo-dark-v5.png', 226, 106], 'mueen': ['assets/mueen-logo-trim.png', 242, 99], 'wadeh': ['assets/wadeh-logo-v2-trim.png', 241, 100], 'rawiyyah': ['assets/rawiyyah-logo-dark-trim.png', 204, 118], 'dhad': ['assets/dhad-logo-trim.png', 168, 152], 'khalaf': ['assets/khalaf-logo-dark-v2.png', 300, 148], 'joud': ['assets/joud-logo-dark.png', 290, 98]}
    sz=SZ.get(fid)
    if sz: img=sz[0]
    LIGHT={'wadeh':'assets/wadeh-logo-light-trim.png','rawiyyah':'assets/rawiyyah-logo-light-trim.png','hajar':'assets/hajar-logo-light-v5.png','khalaf':'assets/khalaf-logo-light-v2.png','joud':'assets/joud-logo.png'}
    dl=f' data-dark="{img}" data-light="{LIGHT[fid]}"' if fid in LIGHT else ''
    media=(f'<img loading="lazy" decoding="async" src="{img}"{dl} alt="{en}" style="width:{sz[1]}px!important;height:{sz[2]}px!important;max-width:none!important;max-height:none!important;transform:none">' if sz else f'<img loading="lazy" decoding="async" src="{img}" alt="{en}">') if img else '<span class="nx-q">+2</span>'
    facts=f'<div class="facts"><div class="fact"><span>{T("النوع","Type")}</span><b>{typ}</b></div><div class="fact"><span>{T("الأدوات","Tools")}</span><b class="mono-b">{tools}</b></div><div class="fact"><span>{T("الحالة","Status")}</span><b>{T(sa,se)}</b></div></div>'
    title=T(ar+' <bdi>· '+en+'</bdi>', en+' <bdi class="bd-ar"><span class="dt">·</span> '+ar+'</bdi>') if en else T(ar,extra)
    return frame(fid,f'~/projects/{fid}',x,y,620,780,f"""
      <div class="pj">
        <div class="pj-media">{f'<span class="ptag">{typ}</span>' if img else ''}<div class="logo-card {cls}">{media}</div><span class="status {stc}"><i></i>{T(sa,se)}</span></div>
        <div class="pj-info">
          <h3>{title}</h3>
          <p class="hook">{hook}</p>
          {f'<p class="line">{desc}</p>' if desc else ''}
          {facts if img else ''}
          <div class="row">{lk}</div>
        </div>
      </div>""",'f-proj'+(' f-next' if not img else ''))

hajar=proj('hajar',100,'assets/hajar-logo-t.png','هَجَر','HAJAR',
 T('الأحساء في لعبة ثلاثية الأبعاد','Al-Ahsa as a 3D adventure'),
 T('رحلة من ١٠ مراحل بين معالم الأحساء، تُلعب من المتصفح على أي جهاز.','A 10-stage journey through Al-Ahsa’s landmarks, playable in any browser.'),
 T('لعبة','Game'),'Web · 3D',('live','الإصدار 2','Version 2'),
 ['https://hajar-3d-adventure.platformy.workers.dev/','https://www.figma.com/design/ATX26Fxhx2PWwExfgdswzQ','https://github.com/yaass24/Hajar'])
mueen=proj('mueen',770,'assets/mueen-logo.png','مُعين',"MU'EEN",
 T('دعم صحي استباقي داخل الحرم','Proactive campus health support'),
 T('يربط الاحتياجات الصحية المعتمدة بالجداول وحالة المرافق ليكشف عوائق الوصول مبكرًا، ويتيح بلاغًا صحيًا فوريًا بمسح QR.','Links approved health needs to schedules and facility status to flag accessibility barriers early, with instant health alerts via QR.'),
 T('نظام','System'),'Web · Figma',('dev','نموذج أولي','Prototype'),
 ['https://yaass24.github.io/Mu-een/','https://www.figma.com/design/sXCsdqLnoGpQ19vTEYezXS/mu-een?node-id=78-2','https://github.com/yaass24/Mu-een'])
wadeh=proj('wadeh',1440,'assets/wadeh-logo-v2.png','واضح','WADEH',
 T('تجربة بنكية أوضح وأسهل','A clearer, simpler banking experience'),
 T('مشروع UX لبنك رقمي، يقدّم تحويلًا موجّهًا في 3 خطوات مع اعتماد بـ Face ID، وتذكيرًا بالالتزامات عبر تقويم الآيفون.','A digital-banking UX project with a guided 3-step transfer confirmed by Face ID, plus commitment reminders in iPhone Calendar.'),
 T('تطبيق','App'),'Node.js · Figma',('live','الإصدار 2','Version 2'),
 ['https://wadeh-lly2.onrender.com','https://www.figma.com/design/qJjKAEzTGd5scJkjaGuV9N/WADEH-%E2%80%93-Digital-Banking-App?node-id=49-2','https://github.com/yaass24/Wadeh-v2'],'lc-wide')
raw=proj('rawiyyah',2110,'assets/rawiyyah-logo-dark.png','رَويَّة','RAWIYYAH',
 T('تخطيط ملاعب دامجة ومراجعتها واعتمادها','Plan, review and approve inclusive playgrounds'),
 T('مسار عمل رقمي لتخطيط ملاعب الأطفال الدامجة، ومراجعة إمكانية الوصول فيها، واعتماد التصميم قبل التنفيذ.','A digital workflow to plan inclusive playgrounds, review their accessibility, and approve designs before construction.'),
 T('أداة','Tool'),'PHP · MySQL',('dev','نموذج أولي','Prototype'),
 ['https://rawiyyah.free.je/','https://www.figma.com/design/2GawzgM1IP3HQyRKrVWjN1/RAWIYYAH?node-id=101-2','https://github.com/yaass24/Rawiyyah'])
dhad=proj('dhad',2780,'assets/dhad-logo-trim.png','ضاد','DHAD',
 T('تعلّم العربية... وعِش الحكاية','Learn Arabic by living the story'),
 T('لعبة لتعليم العربية الفصحى: حكايات مصوّرة للصغار، وتدريب على الإعراب للكبار مع شرح لكل إجابة خاطئة.','An Arabic learning game: illustrated stories for children, and إعراب drills for adults where every wrong answer gets its own explanation.'),
 T('لعبة','Game'),'React · TypeScript · Vite',('live','متاح','Live'),
 ['https://yaass24.github.io/DHAD/',None,'https://github.com/yaass24/DHAD'])
khalaf=proj('khalaf',290,'assets/khalaf-logo-dark.png','خَلَف','KHALAF',
 T('حفظ اللهجات العربية بالذكاء الاصطناعي','Preserving Arabic dialects through AI'),
 T('نموذج لغوي عربي يفهم اللهجات المحلية ويحفظها، يبدأ بلهجة المبرز في الأحساء، ويصل بين الإرث اللغوي والذكاء الاصطناعي.','An Arabic language model designed to understand and preserve local dialects, starting with the Al-Mubarraz dialect of Al-Ahsa, bridging linguistic heritage and artificial intelligence.'),
 T('نموذج لغوي','AI Language Model'),'Python · NLP · LLM',('dev','نموذج بحثي','Research Prototype'),
 [None,None,None],y=2440)
joud=proj('joud',290,'assets/joud-logo-dark.png','جُود','JOUD',
 T('رفيقك الذكي لاكتشاف منتجات تمور الحسا','A smart companion for discovering Al-Ahsa date products'),
 T('في مهرجان تمور الأحساء المصنّعة أكثر من 180 منتجًا، والزائر يعرف غرضه لكن ما يعرف أي منتج يناسبه ولا عند أي عارض. يكتب طلبه بكلامه ولهجته، مثل «أبي هدية حساوية، بس ما أبي معمول»، فيفهم جُود الغرض والاستثناء ويقترح حتى 3 منتجات، مع سبب الاقتراح واسم العارض ورقم الركن. صُمّم ضمن هاكاثون نُمكّن للذكاء الاصطناعي 2026.','The Al-Ahsa Processed Dates Festival has 180+ products, and visitors know what they want but not which product fits or where to find it. They describe it in their own words and dialect, like “a gift from Al-Ahsa, but no maamoul”, and Joud understands the purpose and the exception, then suggests up to 3 products with the reason, the exhibitor and the booth number. Built at the Nmkkn AI Hackathon 2026.'),
 T('تطبيق ويب (PWA)','Web app (PWA)'),'React · Claude · PWA',('live','نموذج أولي','Prototype'),
 ['https://yaass24.github.io/Joud/',None,'https://github.com/yaass24/Joud'],y=3320)
sikka=proj('sikka77',2400,'assets/sikka77-cover.jpg','سِكّة 77','SIKKA77',
 T('منصة ألعاب سعودية مستقلة: افتح الباب والعب من متصفحك','An independent Saudi games platform: open a door and play in your browser'),
 T('منصة لاستوديو ألعاب مستقل: يختار اللاعب بابًا وتفتح اللعبة مباشرة في المتصفح على الجوال أو الكمبيوتر بدون تحميل. فيها هَجَر، مغامرة في قلب الأحساء، وضاد، لعبة لتعلّم العربية. كل لعبة تشتغل في إطار مستقل، ومعها استوديو لإضافة الألعاب وإدارتها بدون نشر جديد.','A platform for an independent game studio: players pick a door and the game opens right in the browser, on phone or computer, with no download. It hosts Hajar, an adventure in the heart of Al-Ahsa, and DHAD, a game for learning Arabic. Each game runs in its own frame, and a studio page adds and manages games without a new deploy.'),
 T('منصة ألعاب','Games platform'),'Preact · Vite · Cloudflare',('live','متاح','Live'),
 ['https://sikka77.com/',None,None],y=4440)
nextp=proj('next',2590,'','مشاريع قادمة','',
 T('مشروعان جديدان قيد العمل','2 new projects in progress'),
 '',
 '—','—',('dev','قيد العمل','In progress'),
 [LI,None,None],'lc-next','Upcoming projects',y=2440)

M=[('Greno ♻️',T('صوّر النفاية، واعرف أين ترميها','Snap the waste, learn where it goes'),'Python · YOLOv8 · Flask',''),
('EduTrack',T('مهامك الدراسية في مكان واحد','All your coursework in one place'),'Microsoft Project',''),
('<bdi>FitPass+</bdi>',T('حصص رياضية ووجبات صحية بلمسة','Classes and healthy meals in one tap'),'Figma',''),
("<bdi>Domino’s</bdi> <a class=\"mini-lk\" href=\"https://www.figma.com/design/Eu11AtmI4iOw1coeZ8orG0/google-maps?node-id=95-702\" target=\"_blank\" rel=\"noopener\">Figma ↗&#xFE0E;</a>",T('إعادة تصميم رحلة الطلب في التطبيق · مشروع شخصي غير رسمي','Ordering-journey redesign · unofficial personal project'),'Figma · HCI',''),
]
DASH=f'''<div class="dash-card">
        <div class="dash-head"><h4>{T('لوحات تحليل البيانات','Data dashboards')}</h4><span>Power BI · SQL Server</span></div>
        <p>{T('تحويل البيانات إلى لوحات تفاعلية تدعم اتخاذ القرار.','Turning data into interactive dashboards that support decisions.')}</p>
        <div class="dash-grid">
          <figure><div class="dw-bar"><i></i><i></i><i></i><span>~/dashboards/sales.pbix</span></div><img data-dark="assets/dash-sales-v2.jpg" data-light="assets/dash-sales-light.jpg" src="assets/dash-sales-v2.jpg" alt="Customer Sales Performance Dashboard" loading="lazy"><figcaption>{T('أداء مبيعات العملاء','Customer Sales Performance')}<small>Power BI</small></figcaption></figure>
          <figure><div class="dw-bar"><i></i><i></i><i></i><span>~/dashboards/airport.pbix</span></div><img data-dark="assets/dash-airport-v2.jpg" data-light="assets/dash-airport-light.jpg" src="assets/dash-airport-v2.jpg" alt="Airline Passengers Analysis Dashboard" loading="lazy"><figcaption>{T('تنظيف وتحليل بيانات مطار','Airport Data Cleaning &amp; Visualization')}<small>SQL Server · Power BI</small></figcaption></figure>
        </div>
      </div>'''

minis=frame('more','~/projects/more',2400,640,1000,400,f'''
      <div class="lbl">{T('تجارب أخرى','More experiments')}</div>
      <div class="minis">'''+''.join(f'<div class="mini {c}"><h4>{n}</h4><p>{l}</p><span>{t}</span></div>' for n,l,t,c in M)+'</div>'+DASH,'f-more')

EX=[('تحليل البيانات','Data Analytics'),('ذكاء الأعمال','Business Intelligence'),('تحليل النظم','Systems Analysis'),('إدارة المشاريع','Project Management'),('UX/UI','UX/UI'),('ERP','ERP')]
TL=['Python','SQL Server','Power BI','Figma','Microsoft Project','Excel','Odoo','YOLOv8','Flask','Git']
about=frame('about','~/about.md',100,160,1000,880,f'''
      <div class="lbl">{T('عنّي','about')}</div>
      <h2>{T('مرحبًا، أنا ياسمين','Hi, I’m Yasmin')}</h2>
      <p class="lead">{T('طالبة في السنة الأخيرة بتخصص نظم المعلومات الحاسوبية، أهتم بالربط بين البيانات والتقنية وإدارة المشاريع، لتقديم حلول عملية تصنع قيمة حقيقية للأعمال وتدعم رؤية المملكة 2030؛ أبدأ بفهم المشكلة بعمق، وأنتهي بحلٍّ عامل قابل للاختبار.','Final-year Computer Information Systems student interested in bridging data, technology, and project management to deliver practical solutions that drive business value and support Saudi Vision 2030. I start by deeply understanding the problem and finish with a working, testable solution.')}</p>
      <p class="motto">{quote_motto}</p>
      <div class="chips x">{''.join(f'<span>{T(a,b)}</span>' for a,b in EX)}</div>
      <div class="chips">{''.join(f'<span>{t}</span>' for t in TL)}</div>''','f-about')

V=[('01','مجتمع حيوي','A Vibrant Society','جودة حياة · ثقافة · تمكين','Quality of life · Culture · Inclusion'),('02','اقتصاد مزدهر','A Thriving Economy','ابتكار · تحول رقمي · فرص','Innovation · Digital · Opportunity'),('03','وطن طموح','An Ambitious Nation','كفاءة · شفافية · مسؤولية','Efficiency · Transparency · Responsibility')]
vision=frame('vision','~/vision-2030.md',2400,160,1000,460,f'''
      <div class="lbl">{T('رؤية 2030','Vision 2030')}</div>
      <h2>{T('رؤية وطن، وطموح جيل','A nation’s vision, a generation’s ambition')}</h2>
      <p class="vsub">{T('أؤمن برؤية المملكة 2030، وأعمل لأكون جزءًا من تحقيقها.','I believe in Saudi Vision 2030, and I work to be part of achieving it.')}</p>
      <div class="vps">'''+''.join(f'<div class="vp"><span class="vn">{n}</span><b>{T(a,b)}</b><span class="vk">{T(x,y)}</span></div>' for n,a,b,x,y in V)+'''</div>''','f-vision')

learning=frame('learning','~/learning.md',1250,2320,1000,560,f'''
      <div class="lbl">{T('التعلّم والشهادات','Learning &amp; Certificates')}</div>
      <div class="vs-l">{T('مكتملة','Completed')}</div>
      <ul class="certs2"><li><span class="lc-ic" aria-hidden="true">✦</span><div><b>KAUST Academy · Bioinformatics Specialization 2026–2027</b><small>{T('أكاديمية كاوست · المعلوماتية الحيوية','King Abdullah University of Science and Technology')}</small><p class="sub-l">{T('أنهيت المرحلة الأونلاين · Coursera','Online stage completed · Coursera')}</p><ul class="subc"><li><span aria-hidden="true">✓</span><b>Fundamental Skills in Bioinformatics</b><em>KAUST</em></li><li><span aria-hidden="true">✓</span><b>Python Programming Essentials</b><em>Rice University</em></li><li><span aria-hidden="true">✓</span><b>Linux Commands &amp; Shell Scripting</b><em>IBM</em></li><li><span aria-hidden="true">✓</span><b>{T('اختبار تحديد المستوى','Placement exam')}</b><em>{T('ديسمبر 2026 · جامعة الملك فهد للبترول والمعادن','Dec 2026 · KFUPM')}</em></li></ul></div></li><li><span class="lc-ic" aria-hidden="true">✦</span><div><b>AWS Solutions Architect – Associate (SAA-C03)</b><small>{T('دورة · Amazon Web Services','Course · Amazon Web Services')}</small></div></li><li><span class="lc-ic" aria-hidden="true">✦</span><div><b>AI Foundations</b><small>OpenAI Academy</small></div></li><li><span class="lc-ic" aria-hidden="true">✦</span><div><b>Introduction to UI/UX Design</b><small>{T('جمعية ترميز لتقنية المعلومات','Tarmiz Association for IT')}</small></div></li><li><span class="lc-ic" aria-hidden="true">✦</span><div><b>Introduction to AI &amp; ML on Google Cloud</b><small>{T('وزارة الاتصالات وتقنية المعلومات','Ministry of Communications and IT')}</small></div></li></ul>''','f-learning')

VR=[(T('قائدة وحدة الإعلام والتصوير','Leader of Media &amp; Photography Unit'),'GDG at IAU'),
    (T('منسقة الشهادات','Certification Coordinator'),T('نادي CCSIT','CCSIT Club')),
    (T('مسؤولة الساعات التطوعية ومتابعة الأعضاء','Volunteer Hours &amp; Member Follow-up Officer'),T('نادي AI &amp; Robot','AI &amp; Robot Club'))]
VM=[T('عضو أساسي · فريق التصوير · CCSIT','Core Member · Photography Team · CCSIT'),T('نادي الأمن السيبراني','Cyber Security Club'),T('نادي ريادة الأعمال التقنية','Tech Entrepreneurship Club')]
volunteer=frame('volunteer','~/volunteering.log',1250,2960,1000,480,f'''
      <div class="lbl">{T('التطوع والأنشطة','Volunteering &amp; Activities')}</div>
      <div class="vol">
        <div class="vol-cert"><div class="vc-num"><span class="vn2"><i>1</i><i>8</i><i>1</i></span><span class="vu">{T('ساعة تطوعية<br>العام الدراسي <bdi>2025–2026</bdi>','volunteer hours<br>academic year <bdi>2025–2026</bdi>')}</span></div><div><b>{T('شهادة ساعات تطوعية','Volunteer Hours Certificate')}</b><small>{T('أندية كلية علوم الحاسب وتقنية المعلومات · جامعة الإمام عبدالرحمن بن فيصل','CCSIT Clubs · Imam Abdulrahman Bin Faisal University')}</small></div></div>
        <div class="vol-side"><div class="vs-l">'''+T('الأندية','Clubs')+'''</div><ul class="vol-list"><li><span class="vd on"></span><div class="vt"><b>'''+T('نادي CCSIT','CCSIT Club')+'''</b></div></li><li><span class="vd on"></span><div class="vt"><b>'''+T('GDG at IAU','GDG at IAU')+'''</b></div></li><li><span class="vd on"></span><div class="vt"><b>'''+T('نادي AI &amp; Robot','AI &amp; Robot Club')+'''</b></div></li><li><span class="vd on"></span><div class="vt"><b>'''+T('نادي الأمن السيبراني','Cyber Security Club')+'''</b></div></li><li><span class="vd on"></span><div class="vt"><b>'''+T('نادي ريادة الأعمال التقنية','Tech Entrepreneurship Club')+'''</b></div></li></ul></div>
      </div>''','f-volunteer')

HK=[(T('هاكاثون فرق','Farq Hackathon'),T('جامعة اليمامة','Al Yamamah University'),''),
    (T('هاكاثون الطفولة','Childhood Hackathon'),T('جمعية إنماء لرعاية الطفولة','Enmaa Association'),''),
    ('AgentX Hackathon',T('الرياض','Riyadh'),''),
    (T('بطولة الاستشارات','Consulting Championship'),T('أرامكو','Aramco'),''),
    (T('هاكاثون الابتكار للتحول الرقمي الصحي العسكري','Military Health Digital Transformation Hackathon'),T('كلية الأمير سلطان العسكرية للعلوم الصحية','Prince Sultan Military College of Health Sciences'),''),
    (T('هاكاثون نمكّن للذكاء الاصطناعي 2026','Nmkkn AI Hackathon 2026'),T('نمكّن','Nmkkn'),'')]
pod=frame('podcast','~/podcast',2400,3520,1000,460,f'''
      <div class="pod">
        <img class="pod-cover" loading="lazy" decoding="async" src="assets/podcast-satr-jadeed.jpg" alt="سطر جديد · Satr Jadeed podcast cover">
        <div class="pod-tx">
          <div class="lbl">{T('بودكاست','Podcast')}</div>
          <h3>{T('سطر جديد','Satr Jadeed · New Line')}</h3>
          <p class="pod-l">{T('مساحة لمشاركة الأفكار والتجارب التعليمية والتقنية من زوايا مختلفة.','A space for sharing educational and tech ideas and experiences from different angles.')}</p>
          <p class="pod-q">{T('«لأن بعض الأفكار ما تحتاج نهاية، قد ما تحتاج سطر جديد»','“Some ideas don’t need an ending, just a new line.”')}</p>
          <div class="row pod-row"><a class="btn acc sm" href="https://podcasts.apple.com/sa/podcast/%D8%B3%D8%B7%D8%B1-%D8%AC%D8%AF%D9%8A%D8%AF/id6837998070?l=ar" target="_blank" rel="noopener">{T('استمع على Apple Podcasts','Listen on Apple Podcasts')} ↗&#xFE0E;</a><span class="pod-new">{T('إطلاق جديد','Just launched')}</span></div>
        </div>
      </div>''','f-podcast')
yt=frame('youtube','~/youtube',2400,4060,1000,340,f'''
      <div class="pod yt">
        <img class="pod-cover yt-cover" loading="lazy" decoding="async" src="assets/cis-experiences-cover.jpg" alt="تجارب نظم · CIS Experiences">
        <div class="pod-tx">
          <div class="lbl">{T('قناة يوتيوب','YouTube channel')}</div>
          <h3>{T('تجارب نظم','CIS Experiences')}</h3>
          <p class="pod-l">{T('سلسلة مرسومة أشارك فيها تجارب ووجهات نظر من طالبة نظم معلومات حاسوبية.','An illustrated series sharing experiences and perspectives from Computer Information Systems.')}</p>
          <ol class="yt-eps"><li>{T('ما وراء البرومبت','Beyond the Prompt')}</li><li>{T('حقيقة نظم المعلومات الحاسوبية (جزءين)','The Truth About CIS (2 parts)')}</li><li>{T('تعلّم أولًا، وخطّط بشكل أفضل','Learn First, Plan Better')}</li></ol>
          <div class="row pod-row"><a class="btn acc sm" href="https://lnkd.in/egF8B3wR" target="_blank" rel="noopener">{T('شاهد على يوتيوب','Watch on YouTube')} ↗&#xFE0E;</a></div>
        </div>
      </div>''','f-youtube')
hacks=frame('hackathons','~/hackathons.log',1250,3520,1000,460,f'''
      <div class="lbl">{T('الهاكاثونات والمسابقات','Hackathons &amp; Competitions')}</div>
      <div class="hk-head"><span class="hk-n"><i>6</i></span><span class="hk-u">{T('مشاركات','participations')}</span></div>
      <ul class="hk-list">'''+''.join(f'<li><div class="vt"><b>{a}</b><small>{o}</small></div>{"<span class=hk-now><i></i>"+T("جارٍ","ongoing")+"</span>" if n else ""}</li>' for a,o,n in HK)+'''</ul>''','f-hackathons')

contact=frame('contact','~/contact',1250,4060,1000,300,f'''
      <h2>{T('لنصنع أثرًا معًا','Let’s build impact together')}</h2>
      <p class="sub">{T('يسعدني التواصل لمناقشة الفرص والأفكار والمشاريع.','Let’s connect to discuss opportunities, ideas, and projects.')}</p>
      <div class="row center"><a href="{LI}" target="_blank" rel="noopener" class="btn acc">LinkedIn ↗&#xFE0E;</a><a class="btn cv-btn" href="assets/cv.pdf" download hidden>{T('السيرة الذاتية ↓','Résumé ↓')}</a><a href="https://github.com/yaass24" target="_blank" rel="noopener" class="btn">GitHub ↗&#xFE0E;</a><a href="{GM}" target="_blank" rel="noopener" class="btn">Email ↗&#xFE0E;</a></div>''','f-contact')

# sticky labels on board
notes=f'''
  <div class="note-lbl big" style="left:100px;top:40px">{T('بورد ياسمين','yasmin’s board')}</div>
  <div class="note-lbl" style="left:100px;top:1370px">{T('// المشاريع','// projects')}</div>
  '''
lines=''
secs=''.join(f'<div class="sec-h" id="sec-{k}" style="order:{o}"><span class="sn" aria-hidden="true">{n}</span><h2>{T(a,b)}</h2><i></i></div>' for k,o,n,a,b in [('about',3,'01','عنّي','About'),('projects',5,'02','المشاريع','Projects'),('experience',11,'03','الشهادات والخبرات','Experience'),('contact',14,'04','تواصل','Contact')])

STOPS=[('overview',T('البورد','board'),'~/'),('hero',T('البداية','start'),'~/whoami'),('quote',T('الرؤية الملهمة','inspiration'),'~/quote.txt'),('about',T('عنّي','about'),'~/about.md'),('vision',T('رؤية 2030','vision 2030'),'~/vision-2030.md'),('projects',T('المشاريع','projects'),'~/projects'),('sikka77','سكة 77','~/projects/sikka77'),('hajar','هَجَر','~/projects/hajar'),('mueen','مُعين','~/projects/mueen'),('wadeh','واضح','~/projects/wadeh'),('rawiyyah','رَويَّة','~/projects/rawiyyah'),('dhad','ضاد','~/projects/dhad'),('khalaf','خَلَف','~/projects/khalaf'),('joud','جُود','~/projects/joud'),('next',T('القادم','next'),'~/projects/next'),('more',T('تجارب أخرى','more'),'~/projects/more'),('learning',T('الشهادات','certificates'),'~/learning.md'),('volunteer',T('التطوع','volunteering'),'~/volunteering.log'),('hackathons',T('الهاكاثونات','hackathons'),'~/hackathons.log'),('podcast',T('البودكاست','podcast'),'~/podcast'),('youtube',T('يوتيوب','youtube'),'~/youtube'),('contact',T('تواصل','contact'),'~/contact')]
stops_js='['+','.join(f"'{a}'" for a,_,_ in STOPS)+']'
paths_js='{'+','.join(f"'{a}':'{c}'" for a,_,c in STOPS)+'}'

css=r'''
:root{--glass:rgba(16,22,29,.85);--frame:rgba(16,22,29,.9);--topbar:rgba(10,14,19,.96);--hover:#1a232e;--bar:#121922;--deep:#0a0f15;--soft:#b9c3ce;--ghost:#243142;--dot:rgba(130,170,255,.12);--bg:#0a0e13;--panel:#10161d;--tile:#0d1218;--line:#1d2733;--text:#e6edf3;--muted:#9aa6b4;--acc:#d4ff3f;--kw:#c792ea;--fn:#82aaff;--num:#f78c6c;--cm:#8494a6;--grn:#7fd8a6}
*{box-sizing:border-box;margin:0;padding:0}
html,body{height:100%;background:var(--bg);color:var(--text);font-family:"IBM Plex Sans Arabic",Inter,system-ui,sans-serif;-webkit-font-smoothing:antialiased;overflow:hidden}
a{color:inherit;text-decoration:none}
button{font:inherit;color:inherit;background:none;border:0;cursor:pointer}
.en{display:none}html.lang-en .ar{display:none}html.lang-en .en{display:inline}
html.lang-en body{font-family:Inter,"IBM Plex Sans Arabic",sans-serif}
.mono{font-family:"JetBrains Mono",monospace}
/* top bar */
.top{position:fixed;top:0;left:0;right:0;z-index:30;display:flex;align-items:center;justify-content:space-between;gap:12px;padding:12px 20px;background:linear-gradient(var(--topbar),transparent);pointer-events:none}
.top>*{pointer-events:auto}
.logo{font-family:"JetBrains Mono",monospace;font-size:.95rem;direction:ltr}.logo .u{color:var(--acc)}.logo .m{color:var(--muted)}.logo .h{color:var(--fn)}
.nav{display:flex;gap:4px;background:var(--glass);border:1px solid var(--line);border-radius:12px;padding:4px;backdrop-filter:blur(8px)}
.nav button{font-size:.82rem;padding:7px 12px;border-radius:8px;color:var(--muted)}
.nav button:hover,.nav button.on{background:var(--hover);color:var(--text)}
.tr{display:flex;gap:8px}
.chipbtn{border:1px solid var(--line);background:var(--glass);border-radius:10px;padding:8px 14px;font-size:.85rem;backdrop-filter:blur(8px)}
.chipbtn.acc{background:var(--acc);color:#0a0e13;border-color:var(--acc);font-weight:700}
/* viewport + board */
#vp{position:fixed;inset:0;overflow:hidden;cursor:grab;touch-action:none}
#vp.drag{cursor:grabbing}
#board{position:absolute;left:0;top:0;width:3500px;height:5340px;transform-origin:0 0;will-change:transform;
 background-image:radial-gradient(var(--dot) 1.5px,transparent 1.5px);background-size:32px 32px}
#board.anim{transition:transform .95s cubic-bezier(.65,.02,.2,1)}
.links{position:absolute;left:0;top:0;pointer-events:none}
.links path{fill:none;stroke:#2a3a4c;stroke-width:2.5;stroke-dasharray:8 10}
.note-lbl{position:absolute;font-family:"JetBrains Mono","IBM Plex Sans Arabic",monospace;color:var(--cm);font-size:28px}
.note-lbl.big{font-size:72px;font-weight:700;color:var(--ghost);letter-spacing:-1px}
html:not(.lang-en) .note-lbl{font-family:"IBM Plex Sans Arabic",sans-serif}
/* frames */
.fr{position:absolute;background:var(--frame);border:1px solid var(--line);border-radius:22px;overflow:hidden;box-shadow:0 30px 80px rgba(0,0,0,.45);transition:border-color .3s,box-shadow .3s}
.fr.active{border-color:rgba(212,255,63,.45);box-shadow:0 0 0 1px rgba(212,255,63,.15),0 30px 80px rgba(0,0,0,.5)}
.fr-bar{display:flex;align-items:center;gap:9px;padding:14px 20px;background:var(--bar);border-bottom:1px solid var(--line);direction:ltr}
.fr-bar i{width:13px;height:13px;border-radius:50%;background:#ff5f57}.fr-bar i:nth-child(2){background:#febc2e}.fr-bar i:nth-child(3){background:#28c840}
.fr-bar span{margin-left:12px;font-family:"JetBrains Mono",monospace;font-size:15px;color:var(--muted);flex:1}
.fr-zoom{width:30px;height:30px;border-radius:8px;border:1px solid var(--line);color:var(--muted);font-size:15px}
.fr-zoom:hover{color:var(--acc);border-color:var(--acc)}
.fr-body{padding:40px 46px}
.lbl{font-size:16px;color:var(--cm);margin-bottom:14px}
.lbl::before{content:"// ";font-family:"JetBrains Mono",monospace}
h2{font-size:44px;line-height:1.2;margin-bottom:14px}
.btn{display:inline-flex;align-items:center;gap:8px;border:1px solid var(--line);background:var(--panel);border-radius:12px;padding:14px 22px;font-size:17px;font-weight:600;transition:.2s}
.btn:hover{border-color:var(--muted)}
.btn.acc{background:var(--acc);color:#0a0e13;border-color:var(--acc)}
.btn.sm{padding:10px 16px;font-size:15px}
.row{display:flex;gap:10px;flex-wrap:wrap;margin-top:26px}.row.center{justify-content:center}
.cursor{display:inline-block;width:.5em;height:1em;background:var(--acc);vertical-align:-.12em;margin-inline-start:6px;animation:bl 1s steps(1) infinite}
@keyframes bl{50%{opacity:0}}
/* hero */
.f-hero .fr-body{padding:56px 60px}
.cmd{font-family:"JetBrains Mono",monospace;color:var(--fn);font-size:22px;direction:ltr;text-align:left}.cmd b{color:var(--acc);font-weight:500}
.f-hero h1{font-size:96px;line-height:1.05;margin-top:14px}
.f-hero h1 em{display:block;font-style:normal;font-size:34px;color:var(--acc);font-family:"JetBrains Mono","IBM Plex Sans Arabic",monospace;margin-top:8px}
html.lang-en .f-hero h1 em{font-family:"IBM Plex Sans Arabic",sans-serif}
.tag1{font-size:32px;font-weight:600;color:var(--soft);margin-top:22px}
mark{background:none;color:var(--acc)}
.sub{color:var(--muted);font-size:19px;margin-top:10px}
/* quote */
.f-quote{background:linear-gradient(135deg,rgba(0,108,53,.3),var(--frame) 65%)}
.f-quote blockquote{font-size:30px;font-weight:700;line-height:1.6}
.f-quote cite{display:block;font-style:normal;color:var(--grn);font-size:17px;margin-top:14px;font-weight:600}
/* projects */
.pj{display:grid;grid-template-rows:auto 1fr;height:100%}
.pj.big{grid-template-columns:1fr 1fr;grid-template-rows:auto}
.f-proj .fr-body{padding:0}
.pj-media{position:relative;display:grid;place-items:center;background:#f6f4ef;padding:30px;min-height:230px}
.pj.big .pj-media{min-height:480px}
.pj-media img{max-width:78%;max-height:200px;object-fit:contain}
.pj.big .pj-media img{max-height:340px}
.pj-media.m-hajar{background:#023620;padding:0}.pj-media.m-hajar img{max-width:100%;max-height:100%;width:100%;height:100%;object-fit:contain}
.pj-media.m-white{background:#fff}
.status{position:absolute;top:16px;inset-inline-start:16px;display:inline-flex;align-items:center;gap:8px;font-size:14px;font-weight:600;padding:7px 13px;border-radius:999px;background:rgba(10,14,19,.86);color:#fff}
.status i{width:8px;height:8px;border-radius:50%;background:var(--grn);box-shadow:0 0 8px var(--grn)}
.status.dev i{background:#ffb547;box-shadow:0 0 8px #ffb547}
.pj-info{padding:30px 34px;display:flex;flex-direction:column;gap:10px}
.pj-info h3{font-size:34px;line-height:1.2}
.pj-info h3 .dt{display:inline-block;margin-inline-end:6px}
.pj-info h3 bdi.bd-ar{direction:ltr;unicode-bidi:isolate;font-family:"IBM Plex Sans Arabic",sans-serif}
.pj-info h3 bdi{font-family:"JetBrains Mono",monospace;font-size:.5em;color:var(--muted);font-weight:500}
.hook{font-size:21px;font-weight:600}
.line{color:var(--muted);font-size:16px;line-height:1.7}
.facts{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin-top:4px}
.fact{border:1px solid var(--line);border-radius:10px;padding:9px 11px;background:var(--deep)}
.fact>span{display:block;font-size:12px;color:var(--cm)}.fact b{font-size:14px}
.vis{font-size:14px;color:var(--grn)}
.pj-info .row{margin-top:auto;padding-top:8px}
/* next */
.pj-media.m-next{background:repeating-linear-gradient(45deg,var(--tile) 0 18px,var(--panel) 18px 36px)}
.nx{display:flex;flex-direction:column;align-items:center;gap:12px}
.nx-q{width:140px;height:140px;border-radius:30px;border:3px dashed rgba(212,255,63,.55);display:grid;place-items:center;font-family:"JetBrains Mono",monospace;font-size:80px;color:var(--acc);animation:pulse 2.4s ease-in-out infinite}
.nx-t{font-family:"JetBrains Mono","IBM Plex Sans Arabic",monospace;color:var(--acc);font-size:20px;letter-spacing:.08em}
@keyframes pulse{50%{transform:scale(1.06);box-shadow:0 0 40px rgba(212,255,63,.18)}}
.f-next{border-style:dashed;border-color:rgba(212,255,63,.3)}
.f-proj .pj-media{min-height:340px}

/* unified project media */
.f-proj .pj-media,.f-proj .pj-media.m-hajar,.f-proj .pj-media.m-white,.f-proj .pj-media.m-next{background:radial-gradient(circle at 50% 40%,rgba(212,255,63,.07),transparent 65%),repeating-linear-gradient(0deg,transparent 0 31px,rgba(130,170,255,.06) 31px 32px),repeating-linear-gradient(90deg,transparent 0 31px,rgba(130,170,255,.06) 31px 32px),#0b1016;padding:0;min-height:340px;border-bottom:1px solid var(--line)}
.logo-card{width:300px;height:200px;border-radius:24px;background:transparent;display:grid;place-items:center;overflow:hidden;box-shadow:none}
.logo-card img{max-width:78%!important;max-height:72%!important;width:auto!important;height:auto!important;object-fit:contain}
.logo-card.lc-fill{background:#023620}.logo-card.lc-fill img{max-width:100%!important;max-height:100%!important;width:100%!important;height:100%!important;object-fit:cover}
.logo-card.lc-wide img{transform:scale(1.25)}
.logo-card.lc-next{background:transparent;border:3px dashed rgba(212,255,63,.5);box-shadow:none;animation:pulse 2.4s ease-in-out infinite}
.logo-card .nx-q{direction:ltr;unicode-bidi:isolate}
.logo-card.lc-next .nx-q{border:0;width:auto;height:auto;animation:none}
.mono-b{font-family:"JetBrains Mono",monospace;font-weight:500;font-size:13px!important;direction:ltr;display:block;text-align:start}
.hook{min-height:2.6em}.line{min-height:5.1em}
@media (max-width:760px){.f-proj .pj-media{min-height:250px}.logo-card{width:240px;height:160px}.hook,.line{min-height:0}}
.vsub{color:var(--soft);font-size:19px;margin:-4px 0 20px}
@media (max-width:760px){.vsub{font-size:15px;margin-bottom:14px}}
/* minis */
.pod{display:flex;gap:28px;align-items:center}
.pod-cover{width:200px;height:200px;flex:none;border-radius:14px;border:2.5px solid var(--ink,#1d1d1b);box-shadow:4px 4px 0 var(--shc,#1d1d1b);object-fit:cover}
.pod-tx h3{font-size:32px;line-height:1.2;margin:2px 0 8px}
.pod-l{font-size:17px;line-height:1.7;color:var(--muted)}
.pod-q{margin-top:10px;font-size:15.5px;font-weight:600;color:#d4432b}html:not(.light) .pod-q{color:#f08a76}
.yt-cover{width:300px;height:auto;aspect-ratio:1042/536}
.yt-eps{margin:10px 0 0;padding-inline-start:20px;display:flex;flex-direction:column;gap:3px;font-size:15px;font-weight:600}
@media (max-width:760px){.pod-cover.yt-cover{width:100%;height:auto}.yt-eps{font-size:14px}}
.pod-row{margin-top:16px;align-items:center}.pod-new{display:inline-block;font-size:13px;font-weight:700;border:2px solid var(--ink,#1d1d1b);border-radius:999px;padding:4px 12px;background:var(--yel,#ffe11f);color:#1d1d1b}
@media (max-width:760px){.pod{flex-direction:column;align-items:flex-start;gap:16px}.pod-cover{width:140px;height:140px}.pod-tx h3{font-size:24px}.pod-l{font-size:15px}}
.minis{display:grid;grid-template-columns:repeat(2,1fr);gap:14px}
.mini h4{display:flex;align-items:center;justify-content:space-between;gap:8px}.mini-lk{font-size:13px;font-weight:700;border:2px solid var(--ink,currentColor);border-radius:999px;padding:3px 10px;white-space:nowrap}.mini-lk:hover{background:var(--acc);color:#1d1d1b}
.mini{background:var(--tile);border:1px solid var(--hover);border-radius:16px;padding:20px}
.mini h4{font-size:20px}.mini p{color:var(--muted);font-size:15px;margin:6px 0 12px;line-height:1.6}
.mini>span{font-family:"JetBrains Mono",monospace;font-size:12px;color:var(--kw)}
.mini.soon{border-style:dashed;border-color:rgba(212,255,63,.4)}.mini.soon h4{color:var(--acc)}
/* about */
.lead{font-size:20px;color:var(--soft);line-height:1.85}
.motto{margin:24px 0;padding:22px 24px;border-inline-start:4px solid var(--kw);background:var(--tile);border-radius:12px;font-size:24px;font-weight:700;line-height:1.65}
.chips{display:flex;flex-wrap:wrap;gap:8px;margin-top:10px}
.chips>span{font-family:"JetBrains Mono",monospace;font-size:14px;border:1px solid var(--line);background:var(--tile);padding:8px 13px;border-radius:8px;color:var(--soft)}
.v30{margin-top:18px;padding-bottom:16px;margin-bottom:8px;border-bottom:1px dashed var(--line)}.v30-l{display:block;font-size:13px;color:var(--cm);font-family:"JetBrains Mono","IBM Plex Sans Arabic",monospace}
html:not(.lang-en) .v30-l{font-family:"IBM Plex Sans Arabic",sans-serif}
.chips.g>span{font-family:inherit;font-size:13.5px;font-weight:600;color:var(--grn);border-color:rgba(127,216,166,.3);background:rgba(0,108,53,.14)}

.chips.x>span{font-family:inherit;font-weight:600;color:var(--acc);border-color:rgba(212,255,63,.35);background:rgba(212,255,63,.06)}
/* vision */
.vps{display:flex;flex-direction:column;gap:12px}
.vp{background:linear-gradient(160deg,rgba(0,108,53,.25),var(--tile) 70%);border:1px solid rgba(127,216,166,.2);border-radius:14px;padding:20px}
.vp{position:relative;overflow:hidden;display:grid;grid-template-columns:auto minmax(0,1fr);align-items:center;column-gap:18px;row-gap:4px;padding:18px 22px!important}.vn{grid-row:span 2;font-family:"JetBrains Mono",monospace;font-size:30px;font-weight:700;line-height:1;color:rgba(127,216,166,.32)}
.vp b{display:block;color:var(--grn);font-size:22px;position:relative}.vk{font-size:14px;color:var(--soft);position:relative;line-height:1.6}
.vp.soon>span{color:var(--acc)}
.note{color:var(--cm);font-size:14px;margin-top:14px}
/* contact */
.f-contact{text-align:center}.f-contact h2{font-size:52px;margin-top:6px}
/* dock */
.dock{position:fixed;bottom:18px;left:50%;transform:translateX(-50%);z-index:30;display:flex;align-items:center;gap:6px;background:var(--glass);border:1px solid var(--line);border-radius:16px;padding:6px;backdrop-filter:blur(10px);box-shadow:0 20px 50px rgba(0,0,0,.5);direction:ltr}
.dock button{min-width:42px;height:42px;border-radius:11px;font-size:1.2rem;color:var(--text)}
.dock button:hover{background:var(--hover)}
.dock .where{min-width:210px;text-align:center;font-family:"JetBrains Mono",monospace;font-size:.82rem;color:var(--muted);padding:0 8px}
.dock .where span{font-family:"IBM Plex Sans Arabic",Inter,sans-serif;font-size:.8rem}
.dock .where b{display:block;color:var(--acc);font-weight:500;font-size:.72rem}
.dock .sep{width:1px;height:26px;background:var(--line);margin:0 4px}
.prog{position:fixed;left:0;bottom:0;height:3px;background:var(--acc);z-index:31;transition:width .6s}
.hint .hm{display:none}@media (max-width:760px){.hint .hd{display:none}.hint .hm{display:inline}}
.hint{position:fixed;bottom:84px;left:50%;transform:translateX(-50%);z-index:29;font-size:.8rem;color:var(--muted);background:var(--glass);border:1px solid var(--line);padding:6px 12px;border-radius:8px;transition:opacity .6s;white-space:nowrap}

/* learning */
.lrn{display:flex;gap:18px;align-items:flex-start;background:var(--tile);border:1px solid var(--hover);border-radius:16px;padding:22px 24px}
.lrn-ic{flex:none;width:48px;height:48px;border-radius:12px;display:grid;place-items:center;background:rgba(212,255,63,.08);color:var(--acc);font-size:22px}
.lrn-top{display:flex;align-items:center;gap:12px;flex-wrap:wrap}
.lrn-top h3{font-size:24px;font-family:Inter,"IBM Plex Sans Arabic",sans-serif}
.lrn-cat{font-size:13px;color:var(--muted);border:1px solid var(--line);padding:3px 10px;border-radius:999px}
.lrn-pv{font-family:"JetBrains Mono",monospace;color:var(--fn);font-size:15px;margin-top:4px;direction:ltr;text-align:start}
.lrn-ds{color:var(--soft);font-size:17px;line-height:1.75;margin-top:8px;max-width:70ch}
[dir=rtl] .lrn-pv,[dir=rtl] .mono-b{text-align:right}

.dash-card{margin-top:14px;background:var(--tile);border:1px solid var(--hover);border-radius:16px;padding:18px 20px}
.dash-head{display:flex;justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap}
.dash-head h4{font-size:20px}.dash-head>span{font-family:"JetBrains Mono",monospace;font-size:12px;color:var(--kw);direction:ltr}
.dash-card>p{color:var(--muted);font-size:15px;margin:4px 0 12px}
.dash-grid{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.dash-grid figure{margin:0;border:1px solid var(--line);border-radius:12px;overflow:hidden;background:var(--deep)}
.dash-grid figure{background:var(--deep)!important;border-color:var(--line)!important}
.dw-bar{display:flex;align-items:center;gap:6px;padding:8px 12px;background:var(--bar);border-bottom:1px solid var(--line);direction:ltr}
.dw-bar i{width:9px;height:9px;border-radius:50%;background:#ff5f57}.dw-bar i:nth-child(2){background:#febc2e}.dw-bar i:nth-child(3){background:#28c840}
.dw-bar span{margin-left:8px;font-family:"JetBrains Mono",monospace;font-size:11.5px;color:var(--muted)}
.dash-grid img{display:block;width:calc(100% - 20px);margin:10px;border-radius:8px;aspect-ratio:16/9.4;object-fit:cover;cursor:zoom-in;}
.dash-grid figcaption{padding:10px 12px;font-size:14px;font-weight:600;display:flex;flex-direction:column;gap:2px}
.dash-grid figcaption small{font-family:"JetBrains Mono",monospace;font-weight:400;font-size:11.5px;color:var(--kw);direction:ltr;text-align:start}
[dir=rtl] .dash-grid figcaption small{text-align:right}
@media (max-width:760px){.dash-card{padding:14px}.dash-grid{grid-template-columns:1fr}.dash-head h4{font-size:17px}.dash-card>p{font-size:14px}}
.lb{position:fixed;inset:0;z-index:60;background:rgba(5,8,12,.88);display:grid;place-items:center;padding:20px}
.lb[hidden]{display:none}.lb img{max-width:min(1400px,96vw);max-height:86dvh;border-radius:12px;box-shadow:0 30px 80px rgba(0,0,0,.6)}
.lb button{position:absolute;top:16px;inset-inline-end:16px;width:44px;height:44px;border-radius:12px;border:1px solid var(--line);background:var(--panel);color:var(--text);font-size:18px}
[hidden]{display:none!important}
































.theme-ic{display:grid;place-items:center}.theme-ic svg{display:block}.ti-moon{display:none!important}html.light .ti-sun{display:none!important}html.light .ti-moon{display:block!important}
#theme{display:grid;place-items:center;padding:8px 11px}

.vol{display:grid;grid-template-columns:1fr 1.25fr;gap:18px;align-items:start}
.vol-cert{display:flex;gap:14px;align-items:flex-start;background:linear-gradient(160deg,rgba(212,255,63,.10),var(--tile) 70%);border:1px solid rgba(212,255,63,.28);border-radius:16px;padding:20px}
.vol-cert{flex-direction:column;gap:12px}.vc-num{display:flex;align-items:baseline;gap:10px}.vn2{font-family:"JetBrains Mono",monospace;font-size:64px;font-weight:700;line-height:1;color:var(--acc)}.vu{font-size:16px;color:var(--soft)}
@media (max-width:760px){.vn2{font-size:48px}}
.vc-ic{flex:none;width:46px;height:46px;border-radius:12px;display:grid;place-items:center;background:rgba(212,255,63,.12);color:var(--acc);font-size:20px}
.vol-cert b{display:block;font-size:20px;line-height:1.35}.vol-cert small{display:block;color:var(--muted);font-size:14px;margin-top:6px;line-height:1.6}
.vol-list{list-style:none;display:flex;flex-direction:column;gap:10px}
.vol-list li{display:flex;align-items:center;gap:12px;background:var(--tile);border:1px solid var(--line);border-radius:12px;padding:12px 16px}
.vd{flex:none;width:9px;height:9px;border-radius:50%;background:var(--muted)}.vd.on{background:#28c840;box-shadow:0 0 8px #28c840}
.vt{flex:1;min-width:0}.vt b{display:block;font-size:17px}.vt small{color:var(--muted);font-size:13.5px}
.vy{font-family:"JetBrains Mono","IBM Plex Sans Arabic",monospace;font-size:12.5px;color:var(--cm);white-space:nowrap}
html:not(.lang-en) .vy{font-family:"IBM Plex Sans Arabic",sans-serif}

@media (max-width:760px){.vol{grid-template-columns:1fr;gap:12px}.vol-cert{padding:16px}.vol-cert b{font-size:17px}.vt b{font-size:15px}.vol-list li{padding:10px 12px}}
.vu bdi{white-space:nowrap}.vu{line-height:1.5}
.vs-l{font-size:13px;color:var(--cm);margin:2px 0 8px}.vol-list+.vs-l{margin-top:14px}
.vol-chips{display:flex;flex-wrap:wrap;gap:8px}.vol-chips>span{font-size:14px;border:1px solid var(--line);background:var(--tile);padding:7px 12px;border-radius:999px;color:var(--soft)}
.certs2{list-style:none;display:flex;flex-direction:column;gap:10px}
.sub-l{margin-top:10px;font-size:12.5px;color:var(--cm)}
.subc{list-style:none;display:flex;flex-direction:column;gap:5px;margin-top:6px}
.certs2 .subc li{display:block;background:none;border:0;padding:0;border-radius:0;padding-inline-start:20px;position:relative;line-height:1.45}
.subc li>span{position:absolute;inset-inline-start:0;top:1px;color:var(--acc);font-size:13px}
.certs2 .subc b{display:inline;font-size:14.5px;font-weight:600;line-height:1.4}
.subc em{font-style:normal;font-size:12.5px;color:var(--cm);white-space:nowrap}.subc em::before{content:' · '}
.certs2 li:has(.subc){align-items:flex-start}

.certs2 li{display:flex;align-items:center;gap:14px;background:var(--tile);border:1px solid var(--line);border-radius:14px;padding:14px 18px}
.lc-ic{flex:none;width:40px;height:40px;border-radius:10px;display:grid;place-items:center;background:rgba(212,255,63,.1);color:var(--acc);font-size:17px}
.certs2 b{display:block;font-size:18px;font-family:Inter,"IBM Plex Sans Arabic",sans-serif;direction:ltr;text-align:start;unicode-bidi:plaintext}
.certs2 small{display:block;color:var(--muted);font-size:14px;margin-top:2px}
[dir=rtl] .certs2 b{text-align:right}
.certs2 li>div{flex:1;min-width:0}.lc-ic.now{background:rgba(255,181,71,.1);color:#ffb547}.now2 li{border-color:rgba(255,181,71,.25)}

@media (max-width:760px){.now2 .hk-now{padding:3px 8px;font-size:11px}.now2 li{gap:10px}.certs2 li{padding:12px 14px}.certs2 b{font-size:15.5px}.certs2 small{font-size:13px}.lc-ic{width:34px;height:34px}}
.hk-head{display:flex;align-items:baseline;gap:10px;margin-bottom:14px}.hk-n{font-family:"JetBrains Mono",monospace;font-size:52px;font-weight:700;line-height:1;color:var(--acc)}.hk-u{color:var(--soft);font-size:16px}
.hk-list{list-style:none;display:grid;grid-template-columns:1fr 1fr;gap:10px}
.hk-list li{display:flex;align-items:center;justify-content:space-between;gap:10px;background:var(--tile);border:1px solid var(--line);border-radius:12px;padding:12px 16px}
.hk-now{flex:none;display:inline-flex;align-items:center;gap:6px;font-size:12px;font-weight:600;color:#ffb547;border:1px solid rgba(255,181,71,.35);background:rgba(255,181,71,.08);padding:3px 10px;border-radius:999px}
.hk-now i{width:7px;height:7px;border-radius:50%;background:#ffb547;box-shadow:0 0 8px #ffb547}

@media (max-width:760px){.hk-list{grid-template-columns:1fr;gap:8px}.hk-list li{padding:10px 12px}.hk-n{font-size:40px}}

.sec-h{display:none}
.board-only{display:none!important}
@media (min-width:761px){html:not(.flow) .board-only{display:inline-flex!important;align-items:center}}

/* ===== phone: normal scrolling page (swipe deck only in ?board) ===== */
@media (max-width:760px){
 html.flow,html.flow body{height:auto;overflow-x:hidden;overflow-y:auto;scrollbar-width:none}
 html.flow::-webkit-scrollbar,html.flow body::-webkit-scrollbar{display:none;width:0}
 html.flow body{background-image:radial-gradient(var(--dot) 1.5px,transparent 1.5px);background-size:24px 24px}
 html.flow #vp{position:static;overflow:visible;touch-action:auto}
 html.flow #board{position:static;inset:auto;display:flex;flex-direction:column;gap:14px;padding:76px 12px 44px;transform:none!important;width:auto!important;height:auto!important;background:none}
 html.flow .fr{position:relative!important;left:auto!important;right:auto;top:auto!important;width:auto!important;min-height:0!important;max-height:none;overflow:hidden;opacity:1;transform:none;pointer-events:auto;transition:border-color .3s;scroll-margin-top:72px;box-shadow:0 6px 18px rgba(0,0,0,.25)}
 
 html.flow .fr-bar{position:static}
 html.flow .dock,html.flow .hint,html.flow .idx,html.flow .note-lbl,html.flow .links,html.flow .fr-zoom{display:none!important}
 html.flow .top{background:var(--bg);backdrop-filter:none}
 html.flow .f-hero{order:1}html.flow .f-quote{order:2}html.flow .f-about{order:3}html.flow .f-vision{order:4}
 html.flow #sikka77{order:5;grid-column:1/-1}html.flow #hajar{order:5}html.flow #mueen{order:6}html.flow #wadeh{order:7}html.flow #rawiyyah{order:8}html.flow #dhad,html.flow #khalaf,html.flow #joud,html.flow #next{order:9}
 html.flow .f-more{order:10}html.flow .f-learning{order:11}html.flow .f-volunteer{order:12}html.flow .f-hackathons{order:13}html.flow .f-podcast{order:13}html.flow .f-youtube{order:13}html.flow .f-contact{order:14}
 html.flow .sec-h{display:flex;align-items:center;gap:10px;margin:22px 2px 0;scroll-margin-top:72px}
 html.flow .sec-h .sn{font-family:"JetBrains Mono",monospace;font-size:12px;color:var(--acc);border:1px solid rgba(212,255,63,.35);background:rgba(212,255,63,.06);border-radius:7px;padding:3px 8px}
 
 html.flow .sec-h h2{font-size:22px;margin:0;white-space:nowrap}
 html.flow .sec-h i{flex:1;height:1px;background:var(--line)}
}
/* ===== desktop: normal scrolling page ===== */
@media (min-width:761px){
 html.flow,html.flow body{height:auto;overflow-x:hidden;overflow-y:auto}
 html.flow body{background-image:radial-gradient(var(--dot) 1.5px,transparent 1.5px);background-size:32px 32px}
 html.flow #vp{position:static;overflow:visible;cursor:auto;touch-action:auto}
 html.flow #board{position:static;width:auto!important;height:auto!important;transform:none!important;background:none;
   display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:22px;max-width:1240px;margin:0 auto;padding:96px 28px 150px;align-items:start}
 html.flow .note-lbl,html.flow .links,html.flow .fr-zoom,html.flow .hint{display:none!important}
 html.flow .fr{position:relative;left:auto!important;top:auto!important;width:auto!important;min-height:0!important;grid-column:1/-1;scroll-margin-top:84px;cursor:auto}
 html.flow .f-hero{order:1}html.flow .f-quote{order:2}html.flow .f-about{order:3;grid-column:span 3}html.flow .f-vision{order:4;grid-column:span 3}
 html.flow #sikka77{order:5}html.flow #hajar{order:5}html.flow #mueen{order:6}html.flow #wadeh{order:7}html.flow #rawiyyah{order:8}html.flow #dhad{order:9}html.flow #khalaf{order:9}html.flow #joud{order:9}html.flow #next{order:9}
 html.flow #hajar,html.flow #mueen,html.flow #wadeh,html.flow #rawiyyah,html.flow #dhad,html.flow #khalaf,html.flow #joud,html.flow #next{grid-column:span 3;align-self:stretch}
 html.flow .f-more{order:10}html.flow .f-learning{order:11;grid-column:span 3}html.flow .f-volunteer{order:12;grid-column:span 3}html.flow .f-hackathons{order:13}html.flow .f-podcast{order:13;grid-column:1/-1}html.flow .f-youtube{order:13;grid-column:1/-1}html.flow .f-contact{order:14}
 html.flow .f-learning,html.flow .f-volunteer,html.flow .f-about,html.flow .f-vision{align-self:stretch}
 html.flow .vol{grid-template-columns:1fr}
 html.flow .f-hero .fr-body{padding:48px 56px}
 html.flow .f-hero h1{font-size:clamp(48px,5.4vw,72px)}
 html.flow .dock,html.flow .idx{display:none!important}
 html.flow .top{background:var(--bg);border-bottom:1px solid var(--line);padding:10px 20px}
 html.flow,html.flow body{scrollbar-width:none;-ms-overflow-style:none}html.flow::-webkit-scrollbar,html.flow body::-webkit-scrollbar{display:none;width:0;height:0}
 html.flow .fr{box-shadow:0 8px 24px rgba(0,0,0,.28)}
 html.flow .f-quote blockquote{font-size:26px}
 html.flow .dock [data-act=in],html.flow .dock [data-act=out],html.flow .dock .sep{display:none}
 html:not(.flow) .sec-h{display:none!important}
 html.flow .sec-h{display:flex;align-items:center;gap:16px;grid-column:1/-1;margin:64px 0 2px;scroll-margin-top:100px}
 html.flow .sec-h .sn{font-family:"JetBrains Mono",monospace;font-size:15px;color:var(--acc);border:1px solid rgba(212,255,63,.35);background:rgba(212,255,63,.06);border-radius:8px;padding:5px 10px}
 html.flow .sec-h h2{font-size:34px;line-height:1.2;margin:0;white-space:nowrap}
 html.flow .sec-h i{flex:1;height:1px;background:linear-gradient(90deg,var(--line),transparent)}html[dir=rtl].flow .sec-h i{background:linear-gradient(-90deg,var(--line),transparent)}
 
 html.flow.reveal .fr,html.flow.reveal .sec-h{opacity:0;transform:translate3d(0,44px,0);transition:opacity .55s ease,transform .7s cubic-bezier(.2,.7,.2,1),border-color .3s,box-shadow .3s}
 html.flow.reveal .fr.seen,html.flow.reveal .sec-h.seen{opacity:1;transform:none}
 html.flow.reveal .sec-h{transition:opacity .6s ease,transform .6s ease}
}
@media (min-width:761px) and (max-width:1020px){html.flow .f-about,html.flow .f-vision,html.flow .f-learning,html.flow .f-volunteer,html.flow #hajar,html.flow #mueen,html.flow #wadeh,html.flow #rawiyyah,html.flow #dhad,html.flow #khalaf,html.flow #joud,html.flow #next{grid-column:1/-1}html.flow .f-next .pj{grid-template-columns:1fr}}
/* a11y */
:focus{outline:none}
:focus-visible{outline:2px solid var(--acc);outline-offset:3px;border-radius:10px}
.fr:focus-visible{outline-offset:-2px;border-radius:22px}
.btn{min-height:44px}
.chipbtn{min-height:40px;min-width:44px}
.mono-b{white-space:nowrap}
/* dock refinements */
.dock{direction:inherit;bottom:calc(18px + env(safe-area-inset-bottom))}
.dock button{min-width:44px;height:44px;display:grid;place-items:center}
.dock .where b{direction:ltr;unicode-bidi:isolate}
.dock .where small{display:block;font-family:"JetBrains Mono",monospace;font-size:.66rem;color:var(--cm);direction:ltr}
.dock .where span{display:block}
/* index menu */
.idx{position:fixed;inset:0;z-index:50;background:rgba(5,8,12,.72);backdrop-filter:blur(4px);display:grid;place-items:end center;padding:12px 12px calc(84px + env(safe-area-inset-bottom))}
.idx[hidden]{display:none}
.idx-box{width:min(420px,100%);background:var(--panel);border:1px solid var(--line);border-radius:18px;overflow:hidden;max-height:70dvh;display:flex;flex-direction:column}
.idx-box .fr-bar{padding:10px 14px}.idx-box .fr-bar span{font-size:13px}
.idx-x{width:44px;height:36px;border-radius:8px;color:var(--muted)}
#idx-list{list-style:none;overflow-y:auto;padding:6px}
#idx-list button{width:100%;display:grid;grid-template-columns:28px 1fr auto;align-items:center;gap:10px;min-height:46px;padding:8px 12px;border-radius:10px;text-align:start}
#idx-list button:hover,#idx-list button.on{background:var(--hover)}
#idx-list button.on .ix-p{color:var(--acc)}
.ix-n{font-family:"JetBrains Mono",monospace;font-size:12px;color:var(--num)}
.ix-p{font-family:"JetBrains Mono",monospace;font-size:13px;color:var(--fn);direction:ltr;text-align:start}
.ix-t{font-size:13px;color:var(--muted)}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition-duration:.01ms!important}#board.anim{transition:none!important}}
/* mobile: zoom-transition deck (content-height cards) */
@media (max-width:760px){
  #vp{cursor:auto}
  #board{position:fixed;inset:0;width:auto;height:auto;transform:none!important;background-size:24px 24px}
  .links,.note-lbl{display:none}
  .fr{--area-top:64px;--area-bot:calc(80px + env(safe-area-inset-bottom));
      position:absolute;left:12px!important;right:12px;width:auto!important;min-height:0!important;
      top:calc(var(--area-top) + (100dvh - var(--area-top) - var(--area-bot)) / 2)!important;bottom:auto;
      max-height:calc(100dvh - var(--area-top) - var(--area-bot) - 16px);overflow-y:auto;-webkit-overflow-scrolling:touch;overscroll-behavior:contain;
      border-radius:18px;opacity:0;transform:translateY(-50%) scale(1.1);pointer-events:none;
      transition:opacity .45s ease,transform .6s cubic-bezier(.65,.02,.2,1),border-color .3s}
  .fr.cur{opacity:1;transform:translateY(-50%);pointer-events:auto}
  .fr.out-in{opacity:0;transform:translateY(-50%) scale(.86)}
  .fr.from-small{transform:translateY(-50%) scale(.86)}
  .fr-bar{position:sticky;top:0;z-index:2;padding:11px 16px}.fr-bar i{width:11px;height:11px}.fr-bar span{font-size:13px}
  .fr-body{padding:20px 18px 22px}.f-hero .fr-body{padding:24px 20px 24px}
  .cmd{font-size:14px}
  .f-hero h1{font-size:clamp(34px,10.5vw,44px);margin-top:10px}.f-hero h1 em{font-size:clamp(16px,4.6vw,19px);margin-top:6px}
  .tag1{font-size:clamp(17px,5vw,20px);margin-top:14px;line-height:1.5}.sub{font-size:14px;line-height:1.7;margin-top:8px}
  .row{margin-top:18px;gap:8px}
  h2{font-size:clamp(22px,6.6vw,27px);margin-bottom:10px}
  .lbl{font-size:13px;margin-bottom:8px}
  .f-quote blockquote{font-size:clamp(17px,5vw,20px);line-height:1.75}.f-quote cite{font-size:13px;margin-top:10px}
  .f-proj .pj-media{min-height:0;height:190px}.logo-card{width:220px;height:140px;border-radius:18px}.logo-card img{zoom:.8}
  .status{top:12px;inset-inline-start:12px;font-size:12px;padding:5px 10px}
  .pj-info{padding:18px 18px 20px;gap:8px}.pj-info h3{font-size:clamp(21px,6.2vw,25px)}.hook{font-size:16px}.line{font-size:14.5px;line-height:1.75}
  .facts{grid-template-columns:minmax(0,.85fr) minmax(0,1.4fr) minmax(0,.95fr);gap:6px}.fact{padding:8px 9px}.fact b{font-size:12.5px}.fact>span{font-size:11px}.mono-b{font-size:11.5px!important;overflow:hidden;text-overflow:ellipsis}
  .minis{grid-template-columns:1fr;gap:10px}.mini{padding:14px 16px}.mini h4{font-size:17px}.mini p{font-size:14px;margin:4px 0 8px}
  .lead{font-size:15.5px;line-height:1.85}.motto{font-size:16.5px;line-height:1.75;margin:16px 0;padding:16px 18px}
  .chips{gap:6px}.chips>span{font-size:12.5px;padding:6px 10px}
  .vsub{font-size:14.5px;margin:0 0 12px}
  .vps{gap:8px}.vp{grid-template-columns:auto minmax(0,1fr);column-gap:14px;row-gap:2px;padding:13px 16px!important}.vn{grid-row:span 2;font-size:24px}.vp b{font-size:17px}.vk{font-size:13px}
  .lrn{padding:16px;gap:14px}.lrn-ic{width:40px;height:40px;font-size:18px}.lrn-top h3{font-size:19px}.lrn-cat{font-size:11.5px}.lrn-pv{font-size:13px}.lrn-ds{font-size:14.5px}
  .f-contact h2{font-size:clamp(24px,7vw,30px);margin-top:0}
  .btn{padding:10px 16px;font-size:14.5px;border-radius:11px}
  .btn.sm{padding:9px 14px;font-size:14px}
  .nav{display:none}.fr-zoom{display:none}
  .top{padding:10px 14px;background:var(--topbar);border-bottom:1px solid var(--line);backdrop-filter:blur(8px)}
  .logo{font-size:.88rem}
  .dock{bottom:calc(12px + env(safe-area-inset-bottom));padding:5px;gap:4px}.dock .where{min-width:0;width:min(46vw,190px)}
  .dock [data-act=in],.dock [data-act=out],.dock .sep{display:none}
  .hint{display:block;bottom:calc(74px + env(safe-area-inset-bottom));font-size:.72rem}
}
@media (max-width:360px){
  .facts{grid-template-columns:1fr}.fact{display:flex;justify-content:space-between;align-items:center;gap:10px}.fact>span{display:inline}
  .mono-b{display:inline;text-align:end}
  .logo{font-size:.8rem}
}

/* ===== doodle theme (cream, black outlines, hard shadows) ===== */
:root{--bg:#1b1a17;--panel:#262520;--tile:#2e2c26;--frame:#262520;--line:#4a463c;--text:#fbf6e9;--muted:#cfc8b6;--soft:#e8e1cf;--cm:#bdb6a3;--acc:#ffc933;--ink:#fbf6e9;--shc:#ffc933;--glass:#262520;--topbar:#1b1a17;--hover:#34322b;--bar:#2e2c26;--deep:#2e2c26;--ghost:#3a372f;--dot:rgba(251,246,233,.13);--grn:#9fdc86;--kw:#ff5c8a;--fn:#3b8cff;--num:#ff7a3d;--teal:#11665e;--pink:#8a2c4f;--green:#256b3c;--orange:#8a3d14;--blue:#1e4f8f;--yel:#7a5a00}
html.light{--bg:#f8ece2;--panel:#fffaf4;--tile:#f6e8d8;--frame:#fbf1e6;--line:#1d1d1b;--text:#1d1d1b;--muted:#4a443a;--soft:#2b2823;--cm:#5a5245;--ink:#1d1d1b;--shc:#1d1d1b;--acc:#ffe11f;--glass:#fbf1e6;--topbar:#f8ece2;--hover:#fff3a3;--bar:#f6e8d8;--deep:#f6e8d8;--ghost:#ffcf5c;--dot:rgba(29,29,27,.22);--grn:#2f7d1f;--kw:#c0392b;--fn:#1d4ed8;--num:#c2410c;--teal:#74c7e3;--pink:#f08a84;--green:#7fcf5f;--orange:#f7b41c;--blue:#8fa4f2;--yel:#ffe11f}
html,body{background-color:var(--bg)}
body{font-family:"Baloo Bhaijaan 2",Lexend,system-ui,sans-serif}
html.lang-en body{font-family:Lexend,"Baloo Bhaijaan 2",system-ui,sans-serif}
body *{font-family:inherit!important}
h1,h2,h3{font-weight:800;letter-spacing:-.01em}
#board{background-image:radial-gradient(var(--dot) 1.6px,transparent 1.6px)}
html.flow body{background-image:radial-gradient(var(--dot) 1.6px,transparent 1.6px)!important;background-size:26px 26px!important}
/* top */
.top{background:linear-gradient(var(--bg),transparent)}
html.flow .top{background:var(--bg);border-bottom:3px solid var(--ink)}
@media (max-width:760px){.top{background:var(--bg);border-bottom:3px solid var(--ink);backdrop-filter:none}}
.logo{display:inline-flex;align-items:center;gap:10px;font-weight:800;font-size:1.2rem;direction:ltr;color:var(--text)}
.logo b,.iz-logo b{color:#ee5a52}
.lg-av{width:38px;height:38px;flex:none}
.nav{border:2.5px solid var(--ink);background:var(--panel);border-radius:999px;box-shadow:3px 3px 0 var(--shc);backdrop-filter:none}
.nav button{border-radius:999px;color:var(--text);font-weight:700;font-size:.95rem;padding:8px 16px}
.nav button:hover{background:var(--hover);color:var(--text)}
.nav button.on{background:var(--acc);color:#1d1d1b}
.chipbtn{border:2.5px solid var(--ink);background:var(--panel);color:var(--text);border-radius:999px;box-shadow:3px 3px 0 var(--shc);backdrop-filter:none;font-weight:600}
.chipbtn.acc{background:var(--acc);color:#1d1d1b}
/* buttons */
.btn{border:2.5px solid var(--ink);background:var(--panel);color:var(--text);border-radius:999px;box-shadow:4px 4px 0 var(--shc);font-weight:600;transition:transform .15s,box-shadow .15s}
.btn:hover{border-color:var(--ink);transform:translate(-2px,-2px);box-shadow:6px 6px 0 var(--shc)}
.btn:active{transform:translate(2px,2px);box-shadow:1px 1px 0 var(--shc)}
.btn.acc{background:var(--acc);color:#1d1d1b;border-color:var(--ink)}
html:not(.light) .btn.acc{box-shadow:4px 4px 0 var(--ink)}html:not(.light) .btn.acc:hover{box-shadow:6px 6px 0 var(--ink)}
/* cards */
.fr{background:var(--frame);border:3px solid var(--ink);border-radius:26px;box-shadow:6px 6px 0 var(--shc)}
.fr.active{border-color:var(--ink);box-shadow:9px 9px 0 var(--shc)}
html.flow .fr{box-shadow:6px 6px 0 var(--shc)}
.fr-bar{background:var(--yel);border-bottom:3px solid var(--ink)}
.fr-bar i,.dw-bar i{border:2px solid var(--ink);background:#ff5c8a}.fr-bar i:nth-child(2),.dw-bar i:nth-child(2){background:#ffc933}.fr-bar i:nth-child(3),.dw-bar i:nth-child(3){background:#2ec4b6}
.fr-bar span{color:var(--text);font-weight:600}
.fr-zoom{border:2px solid var(--ink);color:var(--text);border-radius:999px}
html.flow .fr-bar{display:none}
.lbl{display:inline-block;background:var(--acc);color:#1d1d1b;border:2px solid var(--ink);border-radius:999px;padding:3px 14px;font-weight:700;font-size:14px}
.lbl::before{content:none}
.f-quote{background:var(--pink)}.f-quote cite{color:var(--kw)}
.f-vision{background:var(--green)}.f-learning{background:var(--teal)}.f-volunteer{background:var(--orange)}.f-hackathons{background:var(--blue)}.f-podcast{background:var(--pink)}.f-youtube{background:var(--teal)}.f-contact{background:var(--yel)}
.note-lbl{color:var(--muted)}.note-lbl.big{color:var(--text)}
/* hero */
.hero-g{display:grid;grid-template-columns:minmax(0,1.3fr) minmax(0,1fr);gap:28px;align-items:center}
.hi-pill{display:inline-block;background:var(--teal);color:var(--text);border:2.5px solid var(--ink);border-radius:999px;padding:5px 16px;font-weight:600;font-size:18px;box-shadow:3px 3px 0 var(--shc)}
.f-hero h1{margin-top:16px}
.hl{background:linear-gradient(transparent 55%,var(--acc) 55%,var(--acc) 92%,transparent 92%);padding:0 .06em;-webkit-box-decoration-break:clone;box-decoration-break:clone}
html:not(.light) .hl{background:linear-gradient(transparent 58%,rgba(255,201,51,.5) 58%,rgba(255,201,51,.5) 92%,transparent 92%)}
.f-hero h1 em{color:var(--muted);font-size:28px;font-weight:600}
.tag1{color:var(--text)}
mark{background:none;color:inherit;text-decoration:underline wavy #ee5a52;text-decoration-thickness:3px;text-underline-offset:7px;text-decoration-skip-ink:none}
.hero-art{position:relative;aspect-ratio:1;max-width:400px;width:100%;justify-self:center;color:var(--ink)}
.hero-art .dd{position:absolute;inset:0;width:100%;height:100%}
.av-wrap{position:absolute;left:18%;top:17%;width:64%;aspect-ratio:1;border-radius:50%;box-shadow:7px 7px 0 var(--shc)}
.av-wrap svg{width:100%;height:100%;display:block}
@media (max-width:760px){.hero-g{grid-template-columns:1fr;gap:6px}.hero-art{max-width:230px;order:-1}.hi-pill{font-size:14px}.f-hero h1 em{font-size:18px}}
/* inner tiles */
.mini,.lrn,.dash-card,.fact,.certs2 li,.vol-list li,.hk-list li,.vp,.vol-cert,.motto{background:var(--panel);border:2px solid var(--ink);border-radius:16px}
.motto{border-inline-start-width:7px;border-inline-start-color:var(--acc)}
.minis .mini:nth-child(1){background:var(--teal)}.minis .mini:nth-child(2){background:var(--pink)}.minis .mini:nth-child(3){background:var(--blue)}
.mini p,.dash-card>p,.line{color:var(--muted)}
.mini>span,.dash-head>span,.dash-grid figcaption small{color:var(--kw)}
.vn{color:var(--grn);opacity:.55}.vp b{color:var(--text)}.vk{color:var(--muted)}
.chips>span{border:2px solid var(--ink);border-radius:999px;background:var(--panel);color:var(--text);font-weight:500}
.chips.g>span{background:var(--green);color:var(--text);border-color:var(--ink)}
.chips.x>span{background:var(--yel);color:var(--text);border-color:var(--ink)}
.chips:not(.g):not(.x)>span:nth-child(5n+1){background:var(--teal)}.chips:not(.g):not(.x)>span:nth-child(5n+2){background:var(--pink)}.chips:not(.g):not(.x)>span:nth-child(5n+3){background:var(--blue)}.chips:not(.g):not(.x)>span:nth-child(5n+4){background:var(--orange)}.chips:not(.g):not(.x)>span:nth-child(5n){background:var(--green)}
.v30{border-bottom:2px dashed var(--ink)}.v30-l{color:var(--muted)}
/* about: calmer chips */
.f-about .motto{font-size:19px;line-height:1.6;padding:16px 20px;margin:20px 0}
.f-about .chips{gap:6px;margin-top:8px}
.f-about .chips>span{font-size:13px;font-weight:600;padding:4px 11px;border-width:1.5px;line-height:1.5}
.f-about .chips.g>span{background:var(--panel);display:inline-flex;align-items:center;gap:7px}
.f-about .chips.g>span::before{content:"";width:8px;height:8px;border-radius:50%;background:var(--green);border:1.5px solid var(--ink);flex:none}
.f-about .chips.x>span{background:var(--yel)}
.f-about .chips:not(.g):not(.x)>span{background:transparent!important;font-family:"JetBrains Mono",monospace;font-weight:500;font-size:12.5px;border-style:dashed}
.f-about .v30{margin-top:14px;padding-bottom:14px;margin-bottom:6px;border-bottom-width:1.5px}
.f-about .v30-l{font-size:12.5px;margin-bottom:2px}
@media (max-width:760px){.f-about .motto{font-size:16px;padding:14px 16px}.f-about .chips>span{font-size:12px;padding:3px 9px}}
/* projects */
html .f-proj .pj-media{background:var(--tint,var(--yel));border-bottom:3px solid var(--ink)}
#hajar{--tint:var(--green)}#mueen{--tint:var(--blue)}#wadeh{--tint:var(--teal)}#rawiyyah{--tint:var(--orange)}#dhad{--tint:var(--pink)}#khalaf{--tint:var(--yel)}#sikka77{--tint:#1f4a4f}
#sikka77 .pj-media{padding:0!important;overflow:hidden}#sikka77 .logo-card{width:100%!important;height:100%!important;max-width:none;padding:0!important;border:0!important;background:none!important;box-shadow:none!important}
#sikka77 .pj-media{background:#24575c!important;display:flex;align-items:center;justify-content:center}#sikka77 .logo-card{display:flex;align-items:center}
#sikka77 .pj-media img{width:100%!important;height:auto!important;max-width:none!important;max-height:none!important;transform:none!important;display:block}
html.flow #sikka77 .pj{display:grid;grid-template-columns:1.15fr 1fr}html.flow #sikka77 .pj-media{min-height:0;border-bottom:0!important;border-inline-end:3px solid var(--ink)}
@media (max-width:1020px){html.flow #sikka77 .pj{grid-template-columns:1fr}html.flow #sikka77 .pj-media{min-height:0;aspect-ratio:1200/627;border-inline-end:0!important;border-bottom:3px solid var(--ink)!important}}#joud{--tint:var(--orange)}#next{--tint:var(--panel)}
html.light .logo-card img[alt=HAJAR]{border-radius:16px;object-fit:cover}
.status{background:var(--panel);color:var(--text);border:2px solid var(--ink);box-shadow:2px 2px 0 var(--shc)}
.status i{background:#3fbf7f;box-shadow:none;border:1.5px solid var(--ink)}.status.dev i{background:#ffb547;box-shadow:none}
.fact>span{color:var(--muted)}
.pj-info h3 bdi{color:var(--muted)}
.logo-card.lc-next{border:3px dashed var(--ink);animation:none}.nx-q{color:var(--text)}
.f-next{border-style:dashed;border-color:var(--ink)}
.hk-now{color:var(--text);background:var(--yel);border:2px solid var(--ink)}.hk-now i{background:#ff8a3d;box-shadow:none}
.lc-ic{background:var(--acc);color:#1d1d1b;border:2px solid var(--ink);border-radius:50%}.lc-ic.now{background:#ff7a3d;color:#1d1d1b}.now2 li{border-color:var(--ink)}
.subc li>span{color:var(--grn)}
.vn2,.hk-n{color:var(--acc)}
html.light .vn2,html.light .hk-n{color:var(--text);background:linear-gradient(transparent 55%,#fffaf0 55%,#fffaf0 90%,transparent 90%)}
.vd.on{background:#3fbf7f;box-shadow:none;border:1.5px solid var(--ink)}
.vol-cert{background:var(--panel)}
.dash-grid figure{border:2px solid var(--ink)!important;background:var(--panel)!important}
.dw-bar{background:var(--yel);border-bottom:2px solid var(--ink)}.dw-bar span{color:var(--text)}
.dash-grid img{border:2px solid var(--ink)}
/* section headers */
html.flow .sec-h .sn{background:var(--acc);color:#1d1d1b;border:2.5px solid var(--ink);border-radius:999px;box-shadow:3px 3px 0 var(--shc);font-weight:700;padding:4px 12px}
html.flow .sec-h i{height:0;background:none!important;border-top:3px dashed var(--ink);opacity:.45}
/* dock, hint, index, lightbox */
.dock{background:var(--panel);border:2.5px solid var(--ink);border-radius:999px;box-shadow:4px 4px 0 var(--shc);backdrop-filter:none}
.dock button{border-radius:999px}.dock button:hover{background:var(--hover)}
.dock .where b{color:var(--text);font-weight:700}
.prog{background:var(--acc);height:5px}
.hint{background:var(--panel);border:2px solid var(--ink);border-radius:999px;color:var(--text)}
.idx{background:rgba(29,29,27,.55)}
.idx-box{background:var(--panel);border:3px solid var(--ink);border-radius:22px;box-shadow:6px 6px 0 var(--shc)}
#idx-list button.on,#idx-list button.on .ix-p,#idx-list button.on .ix-t{background:var(--acc);color:#1d1d1b}
.lb button{border:2px solid var(--ink);border-radius:999px}
:focus-visible{outline:3px solid var(--fn);outline-offset:3px}
html.light .f-quote,html.light .f-vision,html.light .f-learning,html.light .f-volunteer,html.light .f-hackathons,html.light .f-podcast,html.light .f-youtube,html.light .f-contact,html.light .minis .mini{background:var(--panel)}
html.light .f-proj .pj-media{background:var(--panel) radial-gradient(rgba(29,29,27,.18) 1.4px,transparent 1.4px) 0 0/18px 18px}
html.light .f-proj .pj-media::after{content:"";position:absolute;inset-inline-end:18px;bottom:16px;width:34px;height:34px;border:2.5px solid var(--ink);background:var(--tint);border-radius:8px;transform:rotate(-8deg)}
#hajar{--tint:#5fbf4a}#mueen{--tint:#5a7bea}#wadeh{--tint:#74c7e3}#rawiyyah{--tint:#ee5a52}#dhad{--tint:#ffe11f}#khalaf{--tint:#7fcf5f}#joud{--tint:#d8c6a3}#next{--tint:#fbf1e6}
html.light mark{text-decoration:none;color:#d63c33}
html.light .f-quote cite{color:#b03a2e}
/* project cards: pastel top, tag, stats row, tilt, rings */
html.light #hajar{--tint:#dcefd2}html.light #mueen{--tint:#dfe5fb}html.light #wadeh{--tint:#d4ecea}html.light #rawiyyah{--tint:#f8dcda}html.light #dhad{--tint:#fff1b3}html.light #khalaf{--tint:#e4f2d6}html.light #joud{--tint:#f3e9d8}html.light #next{--tint:var(--panel)}
html:not(.light) #hajar{--tint:var(--green)}html:not(.light) #mueen{--tint:var(--blue)}html:not(.light) #wadeh{--tint:var(--teal)}html:not(.light) #rawiyyah{--tint:var(--orange)}html:not(.light) #dhad{--tint:var(--pink)}html:not(.light) #khalaf{--tint:var(--yel)}html:not(.light) #joud{--tint:#34251f}html:not(.light) #next{--tint:var(--panel)}
#hajar{--pt:#5fbf4a}#mueen{--pt:#8fa4f2}#wadeh{--pt:#74c7e3}#rawiyyah{--pt:#f08a84}#dhad{--pt:#ffe11f}#khalaf{--pt:#7fcf5f}#joud{--pt:#c9a27a}
html.light .f-proj .pj-media{background:var(--tint)}
html.light .f-proj .pj-media::after{content:none}
.f-proj .pj-media{border-radius:23px 23px 0 0}
html.flow .f-proj{overflow:visible}
.ptag{position:absolute;top:16px;inset-inline-start:16px;background:var(--pt);color:#1d1d1b;border:2px solid var(--ink);border-radius:999px;padding:3px 13px;font-size:13px;font-weight:700}
.f-proj .status{inset-inline-start:auto;inset-inline-end:16px}
html .f-proj .facts{gap:0;margin:8px -34px 0;padding:14px 0;border-top:2.5px solid var(--ink);border-bottom:2.5px solid var(--ink)}
.f-proj .fact{background:none;border:0;border-radius:0;text-align:center;display:flex;flex-direction:column-reverse;gap:2px;padding:0 8px}
.f-proj .fact+.fact{border-inline-start:2px dashed var(--ink)}
.f-proj .fact b{font-size:16px;font-weight:700}.f-proj .fact>span{font-size:12px}
.f-proj .mono-b{text-align:center!important;white-space:normal}
@media (max-width:760px){html .f-proj .facts{margin:6px -18px 0}.f-proj .fact b{font-size:13px}}
@media (max-width:360px){.f-proj .fact{flex-direction:row-reverse;justify-content:space-between;text-align:start;padding:4px 18px}.f-proj .fact+.fact{border-inline-start:0;border-top:2px dashed var(--ink)}}
@media (min-width:1021px){html.flow #wadeh,html.flow #rawiyyah,html.flow #dhad,html.flow #khalaf,html.flow #joud,html.flow #next{--ring:block}}
@media (max-width:1020px){html.flow .f-proj:not(#hajar){--ring:block}}
html.flow .f-proj::before,html.flow .f-proj::after{content:"";display:var(--ring,none);position:absolute;top:-36px;inset-inline-start:52px;width:12px;height:48px;z-index:3;background:radial-gradient(circle at 50% 6px,var(--ink) 5px,transparent 5.5px),radial-gradient(circle at 50% calc(100% - 6px),var(--ink) 5px,transparent 5.5px),linear-gradient(var(--ink),var(--ink)) 50% 50%/2.5px calc(100% - 12px) no-repeat}
html.flow .f-proj::after{inset-inline-start:auto;inset-inline-end:52px}
/* ideas from ref1: back button, marker tabs, boxed digits, list rows, phone tab bar */
.back-btn{display:inline-flex;align-items:center;gap:6px;background:var(--acc);color:#1d1d1b}
html[dir=rtl] .back-btn svg{transform:scaleX(-1)}
@media (max-width:760px){.back-btn span{display:none}}
.nav button.on{background:linear-gradient(transparent 52%,var(--acc) 52%,var(--acc) 88%,transparent 88%);color:var(--text);font-weight:700}
html:not(.light) .nav button.on{background:linear-gradient(transparent 52%,rgba(255,201,51,.55) 52%,rgba(255,201,51,.55) 88%,transparent 88%)}
html .vn2,html .hk-n{display:inline-flex;gap:8px;background:none!important;font-size:44px}
.vn2 i,.hk-n i{font-style:normal;display:grid;place-items:center;min-width:1.15em;padding:6px 10px;border:3px solid var(--ink);border-radius:12px;background:var(--panel);box-shadow:3px 3px 0 var(--shc);color:var(--text)}
.hk-list,.vol-list{gap:0!important;grid-template-columns:1fr!important;border:2.5px solid var(--ink);border-radius:18px;background:var(--panel);overflow:hidden;box-shadow:4px 4px 0 var(--shc)}
.hk-list li,.vol-list li{border:0!important;border-radius:0!important;background:none!important;border-bottom:2px solid var(--ink)!important;padding:14px 18px}
.hk-list li:last-child,.vol-list li:last-child{border-bottom:0!important}
@media (max-width:760px){
 html.flow .nav{display:flex;position:fixed;left:12px;right:12px;bottom:calc(12px + env(safe-area-inset-bottom));z-index:40;justify-content:space-around;padding:6px}
 html.flow .nav button{font-size:13px;padding:8px 6px}
 html.flow #board{padding-bottom:110px!important}
}
/* intro: avatar flies into the hero */
#intro{background:none!important}
#intro::before{content:"";position:absolute;inset:0;background:var(--bg) radial-gradient(var(--dot) 1.6px,transparent 1.6px) 0 0/26px 26px;transition:opacity .6s ease}
#intro.fly::before{opacity:0}
#intro.fly .iz-stage{opacity:1!important;transform:none!important}
#intro.fly .iz-ui{opacity:0}
#intro .iz-av{transition:transform 1s cubic-bezier(.65,0,.25,1)}
html.av-hide .f-hero .av-wrap{visibility:hidden}
html.flow.reveal .f-hero{opacity:1!important;transform:none!important}
/* scroll transitions (phone + desktop) */
html.flow.reveal .fr:not(.f-hero){opacity:0;transform:translate3d(0,48px,0) scale(.97);transition:opacity .6s ease,transform .75s cubic-bezier(.2,.7,.2,1),box-shadow .3s}
html.flow.reveal .sec-h{opacity:0;transform:translate3d(-28px,0,0);transition:opacity .55s ease,transform .6s cubic-bezier(.2,.7,.2,1)}
html[dir=rtl].flow.reveal .sec-h{transform:translate3d(28px,0,0)}
html.flow.reveal .fr:not(.f-hero){transform:translate3d(0,80px,0) scale(.94)}
html.flow.reveal .fr.seen,html.flow.reveal .sec-h.seen{opacity:1;transform:none}
html.flow.reveal .fr:not(.f-hero) .fr-body>*,html.flow.reveal .f-proj .pj-info>*{opacity:0;transform:translate3d(0,22px,0);transition:opacity .5s ease,transform .6s cubic-bezier(.2,.7,.2,1)}
html.flow.reveal .fr.seen .fr-body>*,html.flow.reveal .f-proj.seen .pj-info>*{opacity:1;transform:none}
html.flow.reveal .fr.seen .fr-body>*:nth-child(2),html.flow.reveal .f-proj.seen .pj-info>*:nth-child(2){transition-delay:.12s}
html.flow.reveal .fr.seen .fr-body>*:nth-child(3),html.flow.reveal .f-proj.seen .pj-info>*:nth-child(3){transition-delay:.2s}
html.flow.reveal .fr.seen .fr-body>*:nth-child(4),html.flow.reveal .f-proj.seen .pj-info>*:nth-child(4){transition-delay:.28s}
html.flow.reveal .fr.seen .fr-body>*:nth-child(n+5),html.flow.reveal .f-proj.seen .pj-info>*:nth-child(n+5){transition-delay:.36s}
@media (prefers-reduced-motion:reduce){html.flow.reveal .fr:not(.f-hero),html.flow.reveal .sec-h,html.flow.reveal .fr .fr-body>*,html.flow.reveal .f-proj .pj-info>*{transform:none!important;transition:opacity .6s ease!important}}
/* intro: full-screen welcome */
.iz-dd-m{display:none}@media (max-aspect-ratio:4/5){.iz-dd-d{display:none}.iz-dd-m{display:block}}
.iz-stage{transition:opacity .35s ease,transform .45s cubic-bezier(.4,0,.2,1)}
.iz-dd{transition:opacity .5s ease,transform .7s cubic-bezier(.4,0,.2,1)}
#intro.dive .iz-stage{opacity:0;transform:translateY(-28px) scale(.97)}
#intro.dive .iz-dd{opacity:0;transform:scale(1.06)}
#intro{transition:opacity .8s ease,transform .85s cubic-bezier(.7,0,.25,1)}
#intro.lift{transform:translateY(-100%)}
.iz-stage{position:relative;z-index:1;display:flex;flex-direction:column;align-items:center;gap:20px;text-align:center;padding:24px;max-width:680px}
.iz-stage .iz-av{width:min(210px,48vw)}
.iz-stage .iz-hi{font-size:clamp(26px,4.2vw,44px);line-height:1.4;margin:0}
.rd{color:#d63c33}html:not(.light) .rd{color:#ff7a70}
.iz-stage>*{transition:opacity .35s}
#intro.dive .iz-stage>*:not(#iz-scr){opacity:0}
#intro.dive .iz-av{animation:none;box-shadow:none}
/* intro: phone card */
#intro{position:fixed;inset:0;z-index:200;background:var(--bg) radial-gradient(var(--dot) 1.6px,transparent 1.6px) 0 0/26px 26px;overflow:hidden;transition:opacity .8s ease;color:var(--text)}
#intro.gone{opacity:0;pointer-events:none}
html.arrive #vp,html.arrive header.top{animation:arrive .9s cubic-bezier(.2,.7,.2,1) both}
html.flow.arrive #board{animation:arriveZ 1s cubic-bezier(.2,.7,.2,1) both;transform-origin:50% 20%}
@keyframes arrive{from{opacity:0}}@keyframes arriveZ{from{scale:.96}}
#iz-wrap{position:absolute;inset:0;display:grid;place-items:center;transform-origin:0 0;will-change:transform}
#iz-wrap.zoom{transition:transform 1.4s cubic-bezier(.7,0,.25,1)}
.iz-dd{position:absolute;inset:0;color:var(--ink);pointer-events:none}.iz-dd svg{width:100%;height:100%;display:block}
.iz-phone{position:relative;width:min(340px,84vw);height:min(660px,80dvh);background:var(--panel);border:3px solid var(--ink);border-radius:46px;padding:11px;box-shadow:10px 10px 0 var(--shc)}
.iz-screen{position:relative;height:100%;border:2.5px solid var(--ink);border-radius:36px;background:var(--bg);display:flex;flex-direction:column;overflow:hidden;transition:background .4s}
.iz-status{display:flex;justify-content:space-between;align-items:center;padding:14px 22px 0;direction:ltr;font-weight:700;font-size:14px;transition:opacity .3s}
.iz-status .isl{width:76px;height:22px;border-radius:999px;background:var(--ink)}
.iz-status .bat{width:26px;height:13px;border:2px solid var(--ink);border-radius:4px;background:linear-gradient(90deg,var(--ink) 65%,transparent 65%) content-box;padding:1.5px}
.iz-c{flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:12px;padding:14px 22px 26px;text-align:center;transition:opacity .35s}
#intro.dive .iz-c,#intro.dive .iz-status{opacity:0}
.iz-av{width:min(170px,42vw);aspect-ratio:1;border-radius:50%;box-shadow:6px 6px 0 var(--shc);animation:izbob 3s ease-in-out infinite}
.iz-av svg{width:100%;height:100%;display:block}
@keyframes izbob{50%{transform:translateY(-6px)}}
.iz-hi{font-size:30px;font-weight:800;line-height:1.3;margin-top:10px}
.iz-sub{color:var(--muted);font-size:15px;line-height:1.5;max-width:24ch}
.iz-go{margin-top:8px;display:inline-flex;align-items:center;gap:10px;background:var(--acc);color:#1d1d1b;font-weight:700;font-size:17px;border:3px solid var(--ink);border-radius:999px;padding:12px 26px;min-height:50px;box-shadow:5px 5px 0 var(--shc);transition:transform .15s,box-shadow .15s}
html:not(.light) .iz-go{box-shadow:5px 5px 0 var(--ink)}
.iz-go:hover{transform:translate(-2px,-2px)}
.iz-hint{font-size:13px;color:var(--muted)}
.iz-ui{position:absolute;inset:0;pointer-events:none;padding:20px 24px;transition:opacity .4s}
.iz-top{display:flex;justify-content:space-between;align-items:center;direction:ltr}
.iz-logo{font-weight:800;font-size:1.25rem}
.iz-skip{pointer-events:auto;color:var(--text);border:2.5px solid var(--ink);background:var(--panel);border-radius:999px;padding:8px 18px;min-height:42px;font-weight:600;box-shadow:3px 3px 0 var(--shc)}
#intro.run .iz-ui{opacity:0}#intro.run .iz-skip{pointer-events:none}
#iz-flash{position:absolute;inset:0;background:var(--bg);opacity:0;pointer-events:none;transition:opacity .5s ease}
#intro.flash #iz-flash{opacity:1}
@media (prefers-reduced-motion:reduce){#iz-wrap.zoom{transition:none}}
@media (max-height:620px){.iz-av{width:110px}.iz-hi{font-size:24px}}
'''
html=f'''<!DOCTYPE html>
<html lang="en" dir="ltr" class="lang-en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Yasmin Almomen | ياسمين المؤمن</title>
<meta name="description" content="Portfolio of Yasmin Almomen, a final-year Computer Information Systems student at Imam Abdulrahman Bin Faisal University: projects in data, systems analysis and UX.">
{head_meta}
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Lexend:wght@400;500;600;700;800&family=Baloo+Bhaijaan+2:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<script>try{{if(localStorage.getItem('theme')!=='dark')document.documentElement.classList.add('light');}}catch(e){{document.documentElement.classList.add('light');}}try{{if(localStorage.getItem('lang')==='ar'){{document.documentElement.classList.remove('lang-en');document.documentElement.lang='ar';document.documentElement.dir='rtl';}}}}catch(e){{}}</script>
<style>{css}</style>
</head>
<body>
{AV_SYM}

<div id="intro" role="dialog" aria-label="Intro">
  <div id="iz-wrap">
    <div class="iz-dd iz-dd-d" aria-hidden="true">{INTRO_DD}</div><div class="iz-dd iz-dd-m" aria-hidden="true">{INTRO_DD_M}</div>
    <div class="iz-stage">
      <div class="iz-av" id="iz-scr" aria-hidden="true"><svg viewBox="0 0 200 200"><use href="#av"/></svg></div>
      <p class="iz-hi">{T('أهلًا، أنا <span class="rd">ياسمين</span>','Hi, I’m <span class="rd">Yasmin</span>')}</p>
      <button class="iz-go" id="iz-go">{T('استكشف أعمالي ←','See my work →')}</button>
      <p class="iz-hint">{T('اضغط أو مرّر للدخول','tap or scroll to enter')}</p>
    </div>
  </div>
  <div class="iz-ui"><div class="iz-top"><span class="iz-logo">yasmin<b>.</b></span></div></div>
  <div id="iz-flash"></div>
</div>
<header class="top">
  <a href="#" class="logo" data-go="hero"><span>yasmin<b>.</b></span></a>
  <nav class="nav">
    <button class="board-only" data-go="overview">⊞ {T('البورد','board')}</button>
    <button data-go="about">{T('عنّي','About')}</button>
    <button data-go="projects">{T('المشاريع','Projects')}</button>
    <button data-go="learning">{T('الشهادات والخبرات','Experience')}</button>
    <button data-go="contact">{T('تواصل','Contact')}</button>
  </nav>
  <div class="tr"><button class="chipbtn back-btn" id="back-home" aria-label="Back to welcome / العودة للترحيب"><svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M15 18l-6-6 6-6"/></svg><span>{T('الترحيب','Welcome')}</span></button><a class="chipbtn board-only" href="./">{T('عرض عادي','normal view')}</a><button class="chipbtn" id="theme" aria-label="Light / dark mode"><span class="theme-ic" id="theme-ic"><svg class=ti-sun viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.93 4.93l1.41 1.41M17.66 17.66l1.41 1.41M2 12h2M20 12h2M6.34 17.66l-1.41 1.41M19.07 4.93l-1.41 1.41"/></svg><svg class=ti-moon viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"/></svg></span></button><button class="chipbtn" id="lang" aria-label="Switch language / تغيير اللغة">{T('EN','عربي')}</button></div>
</header>

<div id="vp"><div id="board">{lines}{notes}{secs}{quote}{hero}{sikka}{hajar}{mueen}{wadeh}{raw}{dhad}{khalaf}{joud}{nextp}{minis}{about}{vision}{learning}{volunteer}{hacks}{pod}{yt}{contact}
</div></div>

<div class="hint" id="hint"><span class="hd">{T('اسحب للتنقل · عجلة الماوس للتكبير · اضغط على أي نافذة','drag to pan · scroll to zoom · click any window')}</span><span class="hm">{T('اسحب يمينًا ويسارًا للتنقل','swipe to navigate →')}</span></div>
<nav class="dock" aria-label="Sections">
  <button data-act="prev" aria-label="السابق / Previous"><span class="chev">‹</span></button>
  <div class="where" aria-live="polite"><b id="w-path">~/whoami</b><span id="w-name"></span><small id="w-count"></small></div>
  <button data-act="next" aria-label="التالي / Next"><span class="chev">›</span></button>
  <span class="sep"></span>
  <button data-act="out" aria-label="zoom out">−</button>
  <button data-act="overview" aria-label="فهرس الأقسام / Section index" aria-haspopup="dialog">⊞</button>
  <button data-act="in" aria-label="zoom in">+</button>
</nav>
<div class="idx" id="idx" role="dialog" aria-modal="true" aria-label="فهرس الأقسام / Section index" hidden>
  <div class="idx-box"><div class="fr-bar"><i></i><i></i><i></i><span>~/index</span><button class="idx-x" id="idx-x" aria-label="إغلاق / Close">✕</button></div>
  <ul id="idx-list"></ul></div>
</div>
<div class="prog" id="prog"></div>
<div class="lb" id="lb" hidden role="dialog" aria-modal="true"><img loading="lazy" decoding="async" id="lb-img" alt=""><button id="lb-x" aria-label="Close / إغلاق">✕</button></div>

<script>
(function(){{
const root=document.documentElement, vp=document.getElementById('vp'), board=document.getElementById('board');
const STOPS={stops_js}, PATHS={paths_js};
const NAMES={{ar:{{overview:'البورد كامل',hero:'البداية',quote:'جملة ملهمة',projects:'المشاريع',hajar:'هَجَر',mueen:'مُعين',wadeh:'واضح',next:'مشاريع قادمة',rawiyyah:'رَويَّة',more:'تجارب أخرى',learning:'التعلّم والشهادات',volunteer:'التطوع والأنشطة',hackathons:'الهاكاثونات',about:'عنّي',vision:'رؤية 2030',contact:'تواصل'}},
 en:{{overview:'whole board',hero:'start',quote:'inspiration',projects:'projects',hajar:'HAJAR',mueen:"MU'EEN",wadeh:'WADEH',next:'upcoming projects',rawiyyah:'RAWIYYAH',more:'more',learning:'certificates',volunteer:'volunteering',hackathons:'hackathons',about:'about',vision:'vision 2030',contact:'contact'}}}};
const mobile=()=>BOARD&&matchMedia('(max-width:760px)').matches;
const BOARD=new URLSearchParams(location.search).has('board');
if(!BOARD) root.classList.add('flow');
const flow=()=>!BOARD;
let s=1,tx=0,ty=0,cur=1;
const apply=(anim)=>{{board.classList.toggle('anim',!!anim);board.style.transform=`translate(${{tx}}px,${{ty}}px) scale(${{s}})`;}};
const rectOf=id=>{{
  if(id==='overview') return {{x:60,y:20,w:3380,h:5280}};
  if(id==='projects') return {{x:100,y:1380,w:3300,h:860}};
  const el=document.getElementById(id); return {{x:+el.dataset.x,y:+el.dataset.y,w:+el.dataset.w,h:Math.max(+el.dataset.h,el.offsetHeight)}};
}};
function fit(r,anim=true){{
  const W=innerWidth,H=innerHeight-150, pad=40;
  s=Math.min((W-pad*2)/r.w,(H-pad)/r.h,1.25);
  tx=(W-r.w*s)/2-r.x*s; ty=70+(H-r.h*s)/2-r.y*s; apply(anim);
}}
function label(id){{
  const L=root.classList.contains('lang-en')?'en':'ar';
  document.getElementById('w-path').textContent=PATHS[id]||'~/';
  document.getElementById('w-name').textContent=NAMES[L][id]||'';
  document.querySelectorAll('.fr').forEach(f=>f.classList.toggle('active',f.id===id||(id==='projects'&&!flow()&&f.classList.contains('f-proj'))));
  {{ const G={{vision:'about',hajar:'projects',mueen:'projects',wadeh:'projects',rawiyyah:'projects',dhad:'projects',khalaf:'projects',next:'projects',more:'projects',volunteer:'learning',hackathons:'learning',podcast:'learning',youtube:'learning'}}, g=G[id]||id; document.querySelectorAll('.nav button').forEach(b=>b.classList.toggle('on',b.dataset.go===g)); }}
  document.getElementById('prog').style.width=(100*STOPS.indexOf(id)/(STOPS.length-1))+'%';
  const vis=STOPS.filter(x=>x!=='overview'&&x!=='projects'), k=vis.indexOf(id);
  document.getElementById('w-count').textContent=k>=0?String(k+1).padStart(2,'0')+' / '+String(vis.length).padStart(2,'0'):'';
  document.querySelectorAll('#idx-list button').forEach(b=>{{b.classList.toggle('on',b.dataset.to===id); b.setAttribute('aria-current',b.dataset.to===id?'true':'false');}});
}}
let mcur=null, spyLock=0;
function deck(t,dir){{
  const next=document.getElementById(t); if(!next||next===mcur) return;
  const prev=mcur; mcur=next;
  next.classList.remove('out-in','from-small'); if(dir<0) next.classList.add('from-small');
  void next.offsetWidth; next.scrollTop=0; next.classList.add('cur'); next.classList.remove('from-small');
  if(prev){{ prev.classList.remove('cur'); if(dir>0) prev.classList.add('out-in'); else {{ prev.classList.remove('out-in'); }} setTimeout(()=>prev.classList.remove('out-in'),750); }}
}}
function go(id,dir){{
  if(!STOPS.includes(id)) return; const ni=STOPS.indexOf(id); if(dir===undefined) dir=ni>=cur?1:-1; cur=ni; label(id);
  if(mobile()){{ const t=(id==='overview'?'hero':id==='projects'?'hajar':id); deck(t,dir); return; }}
  if(flow()){{ if(id==='overview'){{ location.search='?board'; return; }} const t={{about:'sec-about',projects:'sec-projects',learning:'sec-experience',contact:'sec-contact'}}[id]||id; spyLock=Date.now(); if(STOPS.indexOf(id)>=0){{ cur=STOPS.indexOf(id); label(id); }} document.getElementById(t).scrollIntoView({{behavior:matchMedia('(prefers-reduced-motion:reduce)').matches?'auto':'smooth',block:'start'}}); return; }}
  fit(rectOf(id));
}}
window.__go=go;
const idx=document.getElementById('idx'), idxList=document.getElementById('idx-list');
function buildIdx(){{ const L=root.classList.contains('lang-en')?'en':'ar';
  idxList.innerHTML=STOPS.filter(x=>x!=='overview'&&x!=='projects').map((x,i)=>`<li><button data-to="${{x}}"><span class="ix-n">${{String(i+1).padStart(2,'0')}}</span><span class="ix-p">${{PATHS[x]}}</span><span class="ix-t">${{NAMES[L][x]}}</span></button></li>`).join('');
  idxList.querySelectorAll('button').forEach(b=>b.onclick=()=>{{closeIdx(); go(b.dataset.to);}}); }}
let lastFocus=null;
function openIdx(){{ buildIdx(); lastFocus=document.activeElement; idx.hidden=false; label(STOPS[cur]); const on=idxList.querySelector('.on')||idxList.querySelector('button'); on&&on.focus(); }}
function closeIdx(){{ idx.hidden=true; lastFocus&&lastFocus.focus(); }}
document.getElementById('idx-x').onclick=closeIdx;
idx.addEventListener('click',e=>{{ if(e.target===idx) closeIdx(); }});
addEventListener('keydown',e=>{{ if(e.key==='Escape'&&!idx.hidden) closeIdx(); }});
document.querySelectorAll('[data-go]').forEach(b=>b.addEventListener('click',e=>{{e.preventDefault();e.stopPropagation();go(b.dataset.go);}}));
document.querySelectorAll('.dock button').forEach(b=>b.addEventListener('click',()=>{{
  const a=b.dataset.act;
  const step=k=>{{ let i=cur+k; if(mobile()||flow()) while(STOPS[i]==='overview'||STOPS[i]==='projects') i+=k; i=Math.min(Math.max(i,(mobile()||flow())?1:0),STOPS.length-1); go(STOPS[i],k); }};
  if(a==='next') step(1);
  if(a==='prev') step(-1);
  if(a==='overview'){{ if(mobile()||flow()) openIdx(); else go('overview'); }}
  if(a==='in'||a==='out') zoomAt(innerWidth/2,innerHeight/2,a==='in'?1.3:1/1.3,true);
}}));
document.querySelectorAll('.fr').forEach(f=>{{
  f.addEventListener('click',e=>{{ if(moved||mobile()||flow()) return; if(e.target.closest('a,button:not(.fr-zoom)')) return; go(f.id); }});
}});
function zoomAt(cx,cy,k,anim){{ const ns=Math.min(Math.max(s*k,.12),2.5); tx=cx-(cx-tx)*(ns/s); ty=cy-(cy-ty)*(ns/s); s=ns; apply(anim); }}
vp.addEventListener('wheel',e=>{{ if(mobile()||flow()) return; e.preventDefault(); if(e.ctrlKey||Math.abs(e.deltaY)>Math.abs(e.deltaX)) zoomAt(e.clientX,e.clientY,Math.exp(-e.deltaY*0.0015),false); else {{tx-=e.deltaX;ty-=e.deltaY;apply(false);}} hideHint(); }},{{passive:false}});
let ptrs=new Map(), start=null, moved=false, pinch=null;
vp.addEventListener('pointerdown',e=>{{ if(mobile()||flow()) return; if(e.target.closest('a,button')) return; ptrs.set(e.pointerId,e); moved=false; start={{x:e.clientX,y:e.clientY,tx,ty}}; vp.classList.add('drag');
  if(ptrs.size===2){{const [a,b]=[...ptrs.values()]; pinch={{d:Math.hypot(a.clientX-b.clientX,a.clientY-b.clientY),s}};}} }});
addEventListener('pointermove',e=>{{ if(!ptrs.has(e.pointerId)) return; ptrs.set(e.pointerId,e);
  if(ptrs.size===2&&pinch){{const [a,b]=[...ptrs.values()]; const d=Math.hypot(a.clientX-b.clientX,a.clientY-b.clientY); zoomAt((a.clientX+b.clientX)/2,(a.clientY+b.clientY)/2,(pinch.s*d/pinch.d)/s,false); moved=true; return;}}
  const dx=e.clientX-start.x, dy=e.clientY-start.y; if(Math.abs(dx)+Math.abs(dy)>5) moved=true; tx=start.tx+dx; ty=start.ty+dy; apply(false); hideHint(); }});
addEventListener('pointerup',e=>{{ ptrs.delete(e.pointerId); if(ptrs.size<2) pinch=null; if(!ptrs.size) vp.classList.remove('drag'); setTimeout(()=>moved=false,0); }});
let tsx=null,tsy=null;
vp.addEventListener('touchstart',e=>{{ if(!mobile()) return; tsx=e.touches[0].clientX; tsy=e.touches[0].clientY; }},{{passive:true}});
vp.addEventListener('touchend',e=>{{ if(!mobile()||tsx===null) return; const dx=e.changedTouches[0].clientX-tsx, dy=e.changedTouches[0].clientY-tsy; tsx=null;
  if(Math.abs(dx)>60&&Math.abs(dx)>Math.abs(dy)*1.4){{ const rtl=root.dir==='rtl'; const fwd=rtl?dx>0:dx<0; document.querySelector('.dock [data-act='+(fwd?'next':'prev')+']').click(); hideHint(); }} }});
addEventListener('keydown',e=>{{ if(mobile()||flow()||document.getElementById('intro').style.display!=='none') return; const rtl=root.dir==='rtl';
  if(e.key==='ArrowRight') go(STOPS[rtl?Math.max(cur-1,0):Math.min(cur+1,STOPS.length-1)]);
  if(e.key==='ArrowLeft') go(STOPS[rtl?Math.min(cur+1,STOPS.length-1):Math.max(cur-1,0)]);
  if(e.key==='Escape'||e.key==='0') go('overview'); }});
addEventListener('resize',()=>{{ if(mobile()){{ if(!mcur) deck('hero',1); }} else if(!flow()) fit(rectOf(STOPS[cur]),false); }});
let hinted=false; function hideHint(){{ if(hinted) return; hinted=true; const h=document.getElementById('hint'); if(h) h.style.opacity=0; }}
setTimeout(hideHint,7000);
document.getElementById('lang').onclick=()=>{{ const en=!root.classList.contains('lang-en'); root.classList.toggle('lang-en',en); root.lang=en?'en':'ar'; root.dir=en?'ltr':'rtl'; try{{localStorage.setItem('lang',en?'en':'ar')}}catch(e){{}} label(STOPS[cur]); if(!idx.hidden) buildIdx(); }};

// CV buttons appear only when the file exists (assets/cv.pdf, optional assets/cv-en.pdf)
(async()=>{{
  const ok=async u=>{{ try{{ const r=await fetch(u,{{method:'HEAD',cache:'no-store'}}); return r.ok; }}catch(e){{ return false; }} }};
  const ar=await ok('assets/cv.pdf'), en=await ok('assets/cv-en.pdf');
  if(!ar&&!en) return;
  const set=()=>{{ const isEn=root.classList.contains('lang-en'); const u=(isEn&&en)||!ar?'assets/cv-en.pdf':'assets/cv.pdf';
    document.querySelectorAll('.cv-btn').forEach(a=>{{a.href=u; a.hidden=false;}}); }};
  set(); document.getElementById('lang').addEventListener('click',set);
}})();
const lb=document.getElementById('lb'), lbi=document.getElementById('lb-img');
document.querySelectorAll('.dash-grid img').forEach(im=>{{ im.tabIndex=0; const open=e=>{{ e.stopPropagation(); lbi.src=im.src; lbi.alt=im.alt; lb.hidden=false; document.getElementById('lb-x').focus(); }}; im.addEventListener('click',open); im.addEventListener('keydown',e=>{{ if(e.key==='Enter') open(e); }}); }});
const lbClose=()=>{{ lb.hidden=true; }}; document.getElementById('lb-x').onclick=lbClose; lb.addEventListener('click',e=>{{ if(e.target===lb) lbClose(); }});
addEventListener('keydown',e=>{{ if(e.key==='Escape'&&!lb.hidden) lbClose(); }});

const thBtn=document.getElementById('theme'), thIc=document.getElementById('theme-ic');
const thSet=()=>{{ const L=root.classList.contains('light'); document.querySelectorAll('img[data-light]').forEach(i=>i.src=L?i.dataset.light:i.dataset.dark); }}; thSet();
thBtn.onclick=()=>{{ const l=!root.classList.contains('light'); root.classList.toggle('light',l); try{{localStorage.setItem('theme',l?'light':'dark')}}catch(e){{}} thSet(); }};
// scroll spy + reveal on the normal desktop page
if(!BOARD){{
  root.classList.add('reveal');
  const spy=new IntersectionObserver(es=>es.forEach(e=>{{ if(!e.isIntersecting||!flow()||Date.now()-spyLock<900) return; const i=STOPS.indexOf(e.target.id); if(i>=0){{ cur=i; label(e.target.id); }} }}),{{rootMargin:'-42% 0px -52% 0px'}});
  const GR=[[0,2],[3,4],[5,10],[11,13],[14,14]];
  const grpOf=e=>{{ const o=+getComputedStyle(e).order; return GR.findIndex(([a,b])=>o>=a&&o<=b); }};
  const rv=new IntersectionObserver(es=>es.forEach(e=>{{ if(!e.isIntersecting) return; const g=grpOf(e.target);
    const mem=[...document.querySelectorAll('#board > .fr, #board > .sec-h')].filter(x=>grpOf(x)===g&&!x.classList.contains('seen')).sort((a,b)=>a.getBoundingClientRect().top-b.getBoundingClientRect().top);
    mem.forEach((x,k)=>{{ const r=x.getBoundingClientRect(); if(r.top<innerHeight*1.4){{ x.style.transitionDelay=(Math.min(k,4)*70)+'ms'; x.classList.add('seen'); rv.unobserve(x); }} }});
    e.target.classList.add('seen'); rv.unobserve(e.target); }}),{{rootMargin:'0px 0px -10% 0px',threshold:.05}});
  document.querySelectorAll('.fr').forEach(f=>{{ spy.observe(f); rv.observe(f); }}); document.querySelectorAll('.sec-h').forEach(f=>rv.observe(f));
  addEventListener('scroll',()=>{{ if(flow()&&scrollY<40&&Date.now()-spyLock>900){{ cur=1; label('hero'); }} }},{{passive:true}});
}}
function startSite(){{
  if(mobile()){{ if(!mcur) deck('hero',1); }}
  else if(flow()){{ scrollTo(0,0); cur=1; label('hero'); }}
  else if(!window.__bh){{ fit(rectOf('overview'),false); label('overview'); cur=0; setTimeout(()=>go('hero'),900); }}
}}
if(mobile()) deck('hero',1); else if(flow()){{ cur=1; label('hero'); }} else {{ fit(rectOf('overview'),false); label('overview'); cur=0; }}

// ===== intro: fly into the laptop screen =====
(function(){{
  const intro=document.getElementById('intro'), wrap=document.getElementById('iz-wrap'), scr=document.getElementById('iz-scr');
  let done=false, running=false;
  const RM=matchMedia('(prefers-reduced-motion:reduce)').matches;
  const prevOv=root.style.overflow;
  let seen=false; try{{ seen=localStorage.getItem('introSeen')==='1'; }}catch(_){{}}
  if(new URLSearchParams(location.search).has('nointro')){{ intro.style.display='none'; done=true; window.__intro={{run(){{}},skip(){{}}}}; startSite(); return; }}
  root.style.overflow='hidden';
  const finish=()=>{{ if(done) return; done=true; try{{ localStorage.setItem('introSeen','1'); }}catch(_){{}} intro.classList.add('gone'); root.style.overflow=prevOv; setTimeout(()=>{{ intro.style.display='none'; }},900); if(!root.classList.contains('arrive')) startSite(); }};
  const skip=()=>{{ if(done) return; intro.classList.add('run','flash'); setTimeout(finish,260); }};
  const run=()=>{{
    if(running||done) return; running=true; intro.classList.add('run','typing');
    if(RM){{ skip(); return; }}
    intro.classList.add('dive'); startSite();
    const tg=document.querySelector('.f-hero .av-wrap'), tr=tg&&tg.getBoundingClientRect();
    if(!tr||!tr.width){{ root.classList.add('arrive'); setTimeout(()=>intro.classList.add('lift'),380); setTimeout(finish,1250); return; }}
    root.classList.add('av-hide');
    const sr=scr.getBoundingClientRect(), k=tr.width/sr.width, dx=(tr.left+tr.width/2)-(sr.left+sr.width/2), dy=(tr.top+tr.height/2)-(sr.top+sr.height/2);
    intro.classList.add('fly');
    requestAnimationFrame(()=>{{ scr.style.transform=`translate(${{dx}}px,${{dy}}px) scale(${{k}})`; }});
    setTimeout(()=>{{ root.classList.remove('av-hide'); finish(); }},1050);
  }};
  const show=()=>{{ done=false; running=false; root.classList.remove('arrive'); intro.style.display=''; void intro.offsetWidth; intro.classList.remove('gone','lift','dive','run','flash','typing','fly'); scr.style.transform=''; root.style.overflow='hidden'; setTimeout(()=>{{ try{{ document.getElementById('iz-go').focus({{preventScroll:true}}); }}catch(_){{}} }},200); }};
  window.__intro={{run,skip,show}};
  document.getElementById('iz-go').addEventListener('click',e=>{{ e.stopPropagation(); run(); }});
  intro.addEventListener('click',()=>run());
  intro.addEventListener('wheel',e=>{{ e.preventDefault(); if(e.deltaY>8) run(); }},{{passive:false}});
  let ty0=null; intro.addEventListener('touchstart',e=>{{ ty0=e.touches[0].clientY; }},{{passive:true}});
  intro.addEventListener('touchend',e=>{{ if(ty0!==null&&ty0-e.changedTouches[0].clientY>40) run(); ty0=null; }});
  addEventListener('keydown',e=>{{ if(done) return; if(['Enter',' ','ArrowDown','PageDown'].includes(e.key)){{ e.preventDefault(); run(); }} if(e.key==='Escape') skip(); }});
  setTimeout(()=>{{ try{{ document.getElementById('iz-go').focus({{preventScroll:true}}); }}catch(_){{}} }},300);
}})();
document.getElementById('back-home').addEventListener('click',e=>{{ e.preventDefault(); if(window.__intro&&window.__intro.show) window.__intro.show(); else go('hero'); }});
}})();
</script>
</body>
</html>
'''
open(OUT,'w',encoding='utf-8').write(html)
print('ok', len(html))
