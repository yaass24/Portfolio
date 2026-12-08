import re
import os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT=os.path.join(ROOT,'index.html')
src=open(OUT,encoding='utf-8').read()
d=open('/tmp/dash.html',encoding='utf-8').read()
head_meta=re.search(r'(<meta property="og:type".*?<meta name="theme-color" content="#0e0e10">)',src,re.S).group(1)
quote_motto=re.search(r'<p class="quote-line">(.*?)</p>',d,re.S).group(1)
def T(a,e): return f'<span class="ar">{a}</span><span class="en">{e}</span>'
LI='https://www.linkedin.com/in/yasmin-almomen-9a45a13a5'
GM='mailto:yasssssmin38@gmail.com'

def frame(fid,path,x,y,w,h,inner,cls=''):
    return f'''
  <section class="fr {cls}" id="{fid}" data-x="{x}" data-y="{y}" data-w="{w}" data-h="{h}" style="left:{x}px;top:{y}px;width:{w}px;min-height:{h}px">
    <div class="fr-bar"><i></i><i></i><i></i><span>{path}</span><button class="fr-zoom" aria-label="zoom">⤢</button></div>
    <div class="fr-body">{inner}</div>
  </section>'''

hero=frame('hero','yasmin@portfolio — zsh',1250,480,1000,560,f'''
      <div class="cmd"><b>❯</b> whoami</div>
      <h1>{T('ياسمين المؤمن','Yasmin Almomen')}<em>{T('Yasmin Almomen','ياسمين المؤمن')}</em></h1>
      <p class="tag1">{T('أبني حلولًا رقمية <mark>لمشاكل حقيقية</mark>','I build digital solutions for <mark>real problems</mark>')}<span class="cursor"></span></p>
      <p class="sub">{T('طالبة نظم معلومات حاسوبية في السنة الأخيرة · جامعة الإمام عبدالرحمن بن فيصل','Final-year Computer Information Systems student · Imam Abdulrahman Bin Faisal University')}</p>
      <div class="row"><button class="btn acc" data-go="projects">{T('استكشف أعمالي ←','explore my work →')}</button><button class="btn" data-go="contact">{T('تواصل معي','Contact me')}</button><a class="btn cv-btn" href="assets/cv.pdf" download hidden>{T('السيرة الذاتية ↓','Résumé ↓')}</a></div>''','f-hero')

quote=frame('quote','~/quote.txt',1250,160,1000,260,f'''
      <blockquote>{T('«إن العالم يعيش في زمن الابتكارات العلمية والتقنية غير المسبوقة، وآفاق النمو غير المحدودة»','“The world is living in an era of unprecedented scientific and technological innovation, and limitless horizons for growth.”')}</blockquote>
      <cite>{T('صاحب السمو الملكي الأمير محمد بن سلمان بن عبدالعزيز آل سعود','HRH Prince Mohammed bin Salman bin Abdulaziz Al Saud')}</cite>''','f-quote')

def proj(fid,x,img,ar,en,hook,desc,typ,tools,st,urls,cls='',extra='',y=1440):
    stc,sa,se=st
    labels=[('جرّب','Try it',1),('Figma','Figma',0),('GitHub','GitHub',0)]
    if not img: labels=[('تابعني لتعرفه أولًا','Follow to see it first',1)]
    lk=''.join(f'<a href="{u}" target="_blank" rel="noopener" class="btn{" acc" if p else ""} sm">{T(a,e)} ↗&#xFE0E;</a>' for u,(a,e,p) in zip(urls,labels) if u)
    SZ={'hajar': ['assets/hajar-logo-dark-v5.png', 226, 106], 'mueen': ['assets/mueen-logo-trim.png', 242, 99], 'wadeh': ['assets/wadeh-logo-v2-trim.png', 241, 100], 'rawiyyah': ['assets/rawiyyah-logo-dark-trim.png', 204, 118], 'dhad': ['assets/dhad-logo-trim.png', 168, 152], 'khalaf': ['assets/khalaf-logo-dark-v2.png', 300, 148]}
    sz=SZ.get(fid)
    if sz: img=sz[0]
    LIGHT={'wadeh':'assets/wadeh-logo-light-trim.png','rawiyyah':'assets/rawiyyah-logo-light-trim.png','hajar':'assets/hajar-logo-light-v5.png','khalaf':'assets/khalaf-logo-light-v2.png'}
    dl=f' data-dark="{img}" data-light="{LIGHT[fid]}"' if fid in LIGHT else ''
    media=(f'<img loading="lazy" decoding="async" src="{img}"{dl} alt="{en}" style="width:{sz[1]}px!important;height:{sz[2]}px!important;max-width:none!important;max-height:none!important;transform:none">' if sz else f'<img loading="lazy" decoding="async" src="{img}" alt="{en}">') if img else '<span class="nx-q">+2</span>'
    facts=f'<div class="facts"><div class="fact"><span>{T("النوع","Type")}</span><b>{typ}</b></div><div class="fact"><span>{T("الأدوات","Tools")}</span><b class="mono-b">{tools}</b></div><div class="fact"><span>{T("الحالة","Status")}</span><b>{T(sa,se)}</b></div></div>'
    title=T(ar+' <bdi>· '+en+'</bdi>', en+' <bdi class="bd-ar"><span class="dt">·</span> '+ar+'</bdi>') if en else T(ar,extra)
    return frame(fid,f'~/projects/{fid}',x,y,620,780,f"""
      <div class="pj">
        <div class="pj-media"><div class="logo-card {cls}">{media}</div><span class="status {stc}"><i></i>{T(sa,se)}</span></div>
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
 ['https://hajar-3d-adventure.yaassmin38.workers.dev/','https://www.figma.com/design/ATX26Fxhx2PWwExfgdswzQ','https://github.com/yaass24/Hajar'])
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
nextp=proj('next',2590,'','مشاريع قادمة','',
 T('مشروعان جديدان قيد العمل','2 new projects in progress'),
 '',
 '—','—',('dev','قيد العمل','In progress'),
 [LI,None,None],'lc-next','Upcoming projects',y=2440)

M=[('Greno ♻️',T('صوّر النفاية، واعرف أين ترميها','Snap the waste, learn where it goes'),'Python · YOLOv8 · Flask',''),
('EduTrack',T('مهامك الدراسية في مكان واحد','All your coursework in one place'),'Microsoft Project',''),
('<bdi>FitPass+</bdi>',T('حصص رياضية ووجبات صحية بلمسة','Classes and healthy meals in one tap'),'Figma',''),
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
      <div class="v30"><span class="v30-l">{T('مشاريعي تخدم برامج رؤية 2030','My projects serve Vision 2030 programs')}</span><div class="chips g">{''.join(f'<span>{T(a,b)}</span>' for a,b in [('جودة الحياة','Quality of Life'),('تحول القطاع الصحي','Health Sector Transformation'),('تطوير القطاع المالي','Financial Sector Development'),('تنمية القدرات البشرية','Human Capability Development')])}</div></div>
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
      <div class="vs-l">{T('أدرس حاليًا','Currently studying')}</div>
      <ul class="certs2 now2">
        <li><span class="lc-ic now" aria-hidden="true">◉</span><div><b>KAUST Academy · Bioinformatics</b><small>{T('أكاديمية كاوست · المعلوماتية الحيوية','King Abdullah University of Science and Technology')}</small><p class="sub-l">{T('أنهيت ضمن البرنامج · Coursera','Completed in the program · Coursera')}</p><ul class="subc"><li><span aria-hidden="true">✓</span><b>Fundamental Skills in Bioinformatics</b><em>KAUST</em></li><li><span aria-hidden="true">✓</span><b>Python Programming Essentials</b><em>Rice University</em></li><li><span aria-hidden="true">✓</span><b>Linux Commands &amp; Shell Scripting</b><em>IBM</em></li></ul></div><span class="hk-now"><i></i>{T('جارٍ','ongoing')}</span></li>

      </ul>
      <div class="vs-l" style="margin-top:16px">{T('مكتملة','Completed')}</div>
      <ul class="certs2"><li><span class="lc-ic" aria-hidden="true">✦</span><div><b>AWS Solutions Architect – Associate (SAA-C03)</b><small>{T('دورة · Amazon Web Services','Course · Amazon Web Services')}</small></div></li><li><span class="lc-ic" aria-hidden="true">✦</span><div><b>AI Foundations</b><small>OpenAI Academy</small></div></li><li><span class="lc-ic" aria-hidden="true">✦</span><div><b>Introduction to UI/UX Design</b><small>{T('جمعية ترميز لتقنية المعلومات','Tarmiz Association for IT')}</small></div></li><li><span class="lc-ic" aria-hidden="true">✦</span><div><b>Introduction to AI &amp; ML on Google Cloud</b><small>{T('وزارة الاتصالات وتقنية المعلومات','Ministry of Communications and IT')}</small></div></li></ul>''','f-learning')

VR=[(T('قائدة وحدة الإعلام والتصوير','Leader of Media &amp; Photography Unit'),'GDG at IAU'),
    (T('منسقة الشهادات','Certification Coordinator'),T('نادي CCSIT','CCSIT Club')),
    (T('مسؤولة الساعات التطوعية ومتابعة الأعضاء','Volunteer Hours &amp; Member Follow-up Officer'),T('نادي AI &amp; Robot','AI &amp; Robot Club'))]
VM=[T('عضو أساسي · فريق التصوير · CCSIT','Core Member · Photography Team · CCSIT'),T('نادي الأمن السيبراني','Cyber Security Club'),T('نادي ريادة الأعمال التقنية','Tech Entrepreneurship Club')]
volunteer=frame('volunteer','~/volunteering.log',1250,2960,1000,480,f'''
      <div class="lbl">{T('التطوع والأنشطة','Volunteering &amp; Activities')}</div>
      <div class="vol">
        <div class="vol-cert"><div class="vc-num"><span class="vn2">181</span><span class="vu">{T('ساعة تطوعية<br>العام الدراسي <bdi>2025–2026</bdi>','volunteer hours<br>academic year <bdi>2025–2026</bdi>')}</span></div><div><b>{T('شهادة ساعات تطوعية','Volunteer Hours Certificate')}</b><small>{T('أندية كلية علوم الحاسب وتقنية المعلومات · جامعة الإمام عبدالرحمن بن فيصل','CCSIT Clubs · Imam Abdulrahman Bin Faisal University')}</small></div></div>
        <div class="vol-side"><div class="vs-l">'''+T('الأندية','Clubs')+'''</div><ul class="vol-list"><li><span class="vd on"></span><div class="vt"><b>'''+T('نادي CCSIT','CCSIT Club')+'''</b></div></li><li><span class="vd on"></span><div class="vt"><b>'''+T('GDG at IAU','GDG at IAU')+'''</b></div></li><li><span class="vd on"></span><div class="vt"><b>'''+T('نادي AI &amp; Robot','AI &amp; Robot Club')+'''</b></div></li><li><span class="vd on"></span><div class="vt"><b>'''+T('نادي الأمن السيبراني','Cyber Security Club')+'''</b></div></li><li><span class="vd on"></span><div class="vt"><b>'''+T('نادي ريادة الأعمال التقنية','Tech Entrepreneurship Club')+'''</b></div></li></ul></div>
      </div>''','f-volunteer')

HK=[(T('هاكاثون فرق','Farq Hackathon'),T('جامعة اليمامة','Al Yamamah University'),''),
    (T('هاكاثون الطفولة','Childhood Hackathon'),T('جمعية إنماء لرعاية الطفولة','Enmaa Association'),''),
    ('AgentX Hackathon',T('الرياض','Riyadh'),''),
    (T('بطولة الاستشارات','Consulting Championship'),T('أرامكو','Aramco'),''),
    (T('هاكاثون الابتكار للتحول الرقمي الصحي العسكري','Military Health Digital Transformation Hackathon'),T('كلية الأمير سلطان العسكرية للعلوم الصحية','Prince Sultan Military College of Health Sciences'),'now'),
    (T('هاكاثون نمكّن للذكاء الاصطناعي 2026','Nmkkn AI Hackathon 2026'),T('نمكّن','Nmkkn'),'now')]
hacks=frame('hackathons','~/hackathons.log',1250,3520,1000,460,f'''
      <div class="lbl">{T('الهاكاثونات والمسابقات','Hackathons &amp; Competitions')}</div>
      <div class="hk-head"><span class="hk-n">6</span><span class="hk-u">{T('مشاركات','participations')}</span></div>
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

STOPS=[('overview',T('البورد','board'),'~/'),('hero',T('البداية','start'),'~/whoami'),('quote',T('الرؤية الملهمة','inspiration'),'~/quote.txt'),('about',T('عنّي','about'),'~/about.md'),('vision',T('رؤية 2030','vision 2030'),'~/vision-2030.md'),('projects',T('المشاريع','projects'),'~/projects'),('hajar','هَجَر','~/projects/hajar'),('mueen','مُعين','~/projects/mueen'),('wadeh','واضح','~/projects/wadeh'),('rawiyyah','رَويَّة','~/projects/rawiyyah'),('dhad','ضاد','~/projects/dhad'),('khalaf','خَلَف','~/projects/khalaf'),('next',T('القادم','next'),'~/projects/next'),('more',T('تجارب أخرى','more'),'~/projects/more'),('learning',T('الشهادات','certificates'),'~/learning.md'),('volunteer',T('التطوع','volunteering'),'~/volunteering.log'),('hackathons',T('الهاكاثونات','hackathons'),'~/hackathons.log'),('contact',T('تواصل','contact'),'~/contact')]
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
#board{position:absolute;left:0;top:0;width:3500px;height:4440px;transform-origin:0 0;will-change:transform;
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
.minis{display:grid;grid-template-columns:repeat(3,1fr);gap:14px}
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
html.light .chips.g>span{color:#047857;background:#ecfdf5;border-color:rgba(4,120,87,.25)}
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

html.light{--bg:#eef1f5;--panel:#ffffff;--tile:#f6f8fa;--line:#e1e6ec;--text:#111827;--muted:#5f6b7a;--cm:#5f6b7a;--acc:#c6f432;--kw:#7c3aed;--fn:#2563eb;--num:#c2410c;--grn:#047857;
 --glass:rgba(255,255,255,.92);--frame:#ffffff;--topbar:rgba(238,241,245,.95);--hover:#f1f4f8;--bar:#f6f8fa;--deep:#f6f8fa;--soft:#374151;--ghost:#dfe5ec;--dot:rgba(17,24,39,.09)}
html.light body{color:var(--text)}
html.light .fr{box-shadow:0 1px 2px rgba(17,24,39,.04),0 12px 32px rgba(17,24,39,.07)}
html.light .fr.active{border-color:#a3c92b;box-shadow:0 0 0 3px rgba(198,244,50,.35),0 12px 32px rgba(17,24,39,.08)}
html.light .fr-bar{background:#f8fafc}
html.light .btn{background:#fff;border-color:var(--line)}
html.light .btn.acc,html.light .chipbtn.acc{background:#c6f432;color:#111827;border-color:#b5e01f}
html.light .chipbtn,html.light .nav{background:#fff;box-shadow:0 1px 2px rgba(17,24,39,.05)}
html.light mark,html.light .f-hero h1 em,html.light .logo .u,html.light .dock .where b{color:#4d7c0f}
html.light .cmd b,html.light .cursor{color:#4d7c0f}html.light .cursor{background:#4d7c0f}
html.light .lbl{color:#7a8696}
html.light .logo-card.lc-next{border-color:rgba(77,124,15,.45)}html.light .nx-q,html.light .nx-t{color:#4d7c0f}
html.light .status{background:#fff;color:#111827;border:1px solid var(--line)}
html.light .f-quote{background:#fff}html.light .f-quote blockquote{color:#111827}html.light .f-quote cite{color:#047857}
html.light .vp{background:#f6f8fa;border-color:var(--line)}html.light .vp b{color:#047857}html.light .vn{color:rgba(4,120,87,.12)}
html.light .mini,html.light .lrn,html.light .dash-card,html.light .fact{background:#f8fafc;border-color:var(--line)}
html.light .mini.soon{border-color:rgba(77,124,15,.45)}html.light .mini.soon h4{color:#4d7c0f}
html.light .chips>span{background:#fff}
html.light .chips.x>span{color:#3f6212;border-color:rgba(77,124,15,.3);background:#f2fbd8}
html.light .lrn-ic{background:#f2fbd8;color:#4d7c0f}
html.light .motto{background:#f8fafc}
html.light .prog{background:#84cc16}
html.light .f-proj .pj-media{background:#f6f8fa!important;border-bottom-color:var(--line)}
html.light .dock{background:#fff;box-shadow:0 10px 30px rgba(17,24,39,.10)}
html.light .hint{background:#fff}
html.light .dash-grid figure{background:#fff!important}
html.light .dw-bar{background:#f8fafc}
html.light .idx{background:rgba(238,241,245,.8)}html.light .idx-box{background:#fff}
html.light #idx-list button.on .ix-p{color:#4d7c0f}
html.light :focus-visible{outline-color:#4d7c0f}
html.light .logo-card img[alt=HAJAR]{border-radius:16px;object-fit:cover}
.theme-ic{display:grid;place-items:center}.theme-ic svg{display:block}.ti-moon{display:none!important}html.light .ti-sun{display:none!important}html.light .ti-moon{display:block!important}
#theme{display:grid;place-items:center;padding:8px 11px}

.vol{display:grid;grid-template-columns:1fr 1.25fr;gap:18px;align-items:start}
.vol-cert{display:flex;gap:14px;align-items:flex-start;background:linear-gradient(160deg,rgba(212,255,63,.10),var(--tile) 70%);border:1px solid rgba(212,255,63,.28);border-radius:16px;padding:20px}
.vol-cert{flex-direction:column;gap:12px}.vc-num{display:flex;align-items:baseline;gap:10px}.vn2{font-family:"JetBrains Mono",monospace;font-size:64px;font-weight:700;line-height:1;color:var(--acc)}.vu{font-size:16px;color:var(--soft)}html.light .vn2{color:#4d7c0f}
@media (max-width:760px){.vn2{font-size:48px}}
.vc-ic{flex:none;width:46px;height:46px;border-radius:12px;display:grid;place-items:center;background:rgba(212,255,63,.12);color:var(--acc);font-size:20px}
.vol-cert b{display:block;font-size:20px;line-height:1.35}.vol-cert small{display:block;color:var(--muted);font-size:14px;margin-top:6px;line-height:1.6}
.vol-list{list-style:none;display:flex;flex-direction:column;gap:10px}
.vol-list li{display:flex;align-items:center;gap:12px;background:var(--tile);border:1px solid var(--line);border-radius:12px;padding:12px 16px}
.vd{flex:none;width:9px;height:9px;border-radius:50%;background:var(--muted)}.vd.on{background:#28c840;box-shadow:0 0 8px #28c840}
.vt{flex:1;min-width:0}.vt b{display:block;font-size:17px}.vt small{color:var(--muted);font-size:13.5px}
.vy{font-family:"JetBrains Mono","IBM Plex Sans Arabic",monospace;font-size:12.5px;color:var(--cm);white-space:nowrap}
html:not(.lang-en) .vy{font-family:"IBM Plex Sans Arabic",sans-serif}
html.light .vol-cert{background:#f2fbd8;border-color:rgba(77,124,15,.3)}html.light .vc-ic{background:#e6f6b8;color:#4d7c0f}
@media (max-width:760px){.vol{grid-template-columns:1fr;gap:12px}.vol-cert{padding:16px}.vol-cert b{font-size:17px}.vt b{font-size:15px}.vol-list li{padding:10px 12px}}
.vu bdi{white-space:nowrap}.vu{line-height:1.5}
.vs-l{font-size:13px;color:var(--cm);margin:2px 0 8px}.vol-list+.vs-l{margin-top:14px}
.vol-chips{display:flex;flex-wrap:wrap;gap:8px}.vol-chips>span{font-size:14px;border:1px solid var(--line);background:var(--tile);padding:7px 12px;border-radius:999px;color:var(--soft)}
.certs2{list-style:none;display:flex;flex-direction:column;gap:10px}
.sub-l{margin-top:10px;font-size:12.5px;color:var(--cm)}
.subc{list-style:none;display:flex;flex-direction:column;gap:5px;margin-top:6px}
.certs2 .subc li{display:block;background:none;border:0;padding:0;border-radius:0;padding-inline-start:20px;position:relative;line-height:1.45}
.subc li>span{position:absolute;inset-inline-start:0;top:1px;color:var(--acc);font-size:13px}html.light .subc li>span{color:#4d7c0f}
.certs2 .subc b{display:inline;font-size:14.5px;font-weight:600;line-height:1.4}
.subc em{font-style:normal;font-size:12.5px;color:var(--cm);white-space:nowrap}.subc em::before{content:' · '}
.certs2 li:has(.subc){align-items:flex-start}

.certs2 li{display:flex;align-items:center;gap:14px;background:var(--tile);border:1px solid var(--line);border-radius:14px;padding:14px 18px}
.lc-ic{flex:none;width:40px;height:40px;border-radius:10px;display:grid;place-items:center;background:rgba(212,255,63,.1);color:var(--acc);font-size:17px}
.certs2 b{display:block;font-size:18px;font-family:Inter,"IBM Plex Sans Arabic",sans-serif;direction:ltr;text-align:start;unicode-bidi:plaintext}
.certs2 small{display:block;color:var(--muted);font-size:14px;margin-top:2px}
[dir=rtl] .certs2 b{text-align:right}
.certs2 li>div{flex:1;min-width:0}.lc-ic.now{background:rgba(255,181,71,.1);color:#ffb547}.now2 li{border-color:rgba(255,181,71,.25)}
html.light .lc-ic{background:#f2fbd8;color:#4d7c0f}
@media (max-width:760px){.now2 .hk-now{padding:3px 8px;font-size:11px}.now2 li{gap:10px}.certs2 li{padding:12px 14px}.certs2 b{font-size:15.5px}.certs2 small{font-size:13px}.lc-ic{width:34px;height:34px}}
.hk-head{display:flex;align-items:baseline;gap:10px;margin-bottom:14px}.hk-n{font-family:"JetBrains Mono",monospace;font-size:52px;font-weight:700;line-height:1;color:var(--acc)}.hk-u{color:var(--soft);font-size:16px}
.hk-list{list-style:none;display:grid;grid-template-columns:1fr 1fr;gap:10px}
.hk-list li{display:flex;align-items:center;justify-content:space-between;gap:10px;background:var(--tile);border:1px solid var(--line);border-radius:12px;padding:12px 16px}
.hk-now{flex:none;display:inline-flex;align-items:center;gap:6px;font-size:12px;font-weight:600;color:#ffb547;border:1px solid rgba(255,181,71,.35);background:rgba(255,181,71,.08);padding:3px 10px;border-radius:999px}
.hk-now i{width:7px;height:7px;border-radius:50%;background:#ffb547;box-shadow:0 0 8px #ffb547}
html.light .hk-n{color:#4d7c0f}html.light .hk-now{color:#b45309}
@media (max-width:760px){.hk-list{grid-template-columns:1fr;gap:8px}.hk-list li{padding:10px 12px}.hk-n{font-size:40px}}

/* ===== intro ===== */
#intro{position:fixed;inset:0;z-index:200;background:#090c12;overflow:hidden;transition:opacity .8s ease}
html.arrive #vp,html.arrive header.top{animation:arrive .9s cubic-bezier(.2,.7,.2,1) both}
html.flow.arrive #board{animation:arriveZ 1s cubic-bezier(.2,.7,.2,1) both;transform-origin:50% 20%}
@keyframes arrive{from{opacity:0}}@keyframes arriveZ{from{scale:.96}}
#intro.gone{opacity:0;pointer-events:none}
#iz-wrap{position:absolute;inset:0;transform-origin:0 0;will-change:transform}
#iz-wrap.zoom{transition:transform 1.6s cubic-bezier(.7,0,.25,1)}
#iz-svg{width:100%;height:100%;display:block}
.iz-term{transition:opacity .45s ease}#intro.dive .iz-term{opacity:0}
.st{animation:tw 4s ease-in-out infinite}@keyframes tw{50%{opacity:.25}}
.iz-glow{animation:glow 3.2s ease-in-out infinite}@keyframes glow{50%{opacity:.6}}
.iz-cur{animation:bl 1s steps(1) infinite}
.iz-t2,.iz-t3{opacity:0}
#intro.typing .iz-t2{animation:fin .3s .35s forwards}#intro.typing .iz-t3{animation:fin .3s .8s forwards}
@keyframes fin{to{opacity:1}}
.iz-ui{position:absolute;inset:0;display:flex;flex-direction:column;justify-content:space-between;padding:22px 26px calc(34px + env(safe-area-inset-bottom));transition:opacity .4s}
#intro.run .iz-ui{opacity:0;pointer-events:none}
.iz-top{display:flex;justify-content:space-between;align-items:center;direction:ltr}
.iz-logo{font-family:"JetBrains Mono",monospace;font-size:.95rem}.iz-logo .u{color:#d4ff3f}.iz-logo .m{color:#8b98a7}.iz-logo .h{color:#82aaff}
.iz-skip{color:#9aa6b4;border:1px solid #26323f;background:rgba(16,22,29,.7);border-radius:10px;padding:9px 16px;min-height:40px;font-size:.88rem}
.iz-skip:hover{color:#e6edf3}
.iz-bottom{display:flex;flex-direction:column;align-items:center;gap:12px;text-align:center}
.iz-hi{font-size:clamp(20px,3vw,30px);font-weight:600;color:#e6edf3}
.iz-go{display:inline-flex;align-items:center;gap:10px;background:#d4ff3f;color:#0a0e13;font-weight:700;font-size:17px;border-radius:14px;padding:14px 26px;min-height:48px;box-shadow:0 0 0 6px rgba(212,255,63,.12),0 10px 40px rgba(212,255,63,.18)}
.iz-go:hover{box-shadow:0 0 0 8px rgba(212,255,63,.16),0 10px 40px rgba(212,255,63,.25)}
.iz-arr{display:inline-block;animation:bob 1.6s ease-in-out infinite}@keyframes bob{50%{transform:translateY(4px)}}
.iz-hint{font-size:.8rem;color:#8b98a7}
#iz-flash{position:absolute;inset:0;background:var(--bg);opacity:0;pointer-events:none;transition:opacity .5s ease}
#intro.flash #iz-flash{opacity:1}
@media (prefers-reduced-motion:reduce){#iz-wrap.zoom{transition:none}}
.iz-day{display:none}
html.light #intro{background:#b5ddf7}
html.light .iz-day{display:inline}
html.light .iz-stars{display:none}
html.light .iz-ground{fill:url(#izgroundday);stroke:rgba(110,140,40,.45)}
html.light .iz-grid{stroke:rgba(120,90,40,.10)}
html.light .iz-shadow{opacity:.07}
html.light .iz-glow{opacity:.35;animation:none}
html.light .iz-desk{fill:#9a7650}html.light .iz-leg{fill:#7a5c3e}
html.light .iz-t2{fill:#111827}
html.light .iz-logo .u{color:#3f6212}html.light .iz-logo .h{color:#1d4ed8}html.light .iz-logo .m{color:#334155}
html.light .iz-skip{color:#1f2937;background:rgba(255,255,255,.75);border-color:rgba(15,23,42,.12)}
html.light .iz-hi{color:#0f172a}html.light .iz-hint{color:#334155}
html.light .iz-go{box-shadow:0 0 0 6px rgba(77,124,15,.15),0 10px 30px rgba(77,124,15,.2)}
.iz-cloud{animation:drift linear infinite alternate}@keyframes drift{to{transform:translateX(-120px)}}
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
 html.light.flow .fr{box-shadow:0 1px 2px rgba(17,24,39,.05),0 4px 14px rgba(17,24,39,.06)}
 html.flow .fr-bar{position:static}
 html.flow .dock,html.flow .hint,html.flow .idx,html.flow .note-lbl,html.flow .links,html.flow .fr-zoom{display:none!important}
 html.flow .top{background:var(--bg);backdrop-filter:none}
 html.flow .f-hero{order:1}html.flow .f-quote{order:2}html.flow .f-about{order:3}html.flow .f-vision{order:4}
 html.flow #hajar{order:5}html.flow #mueen{order:6}html.flow #wadeh{order:7}html.flow #rawiyyah{order:8}html.flow #dhad,html.flow #khalaf,html.flow #next{order:9}
 html.flow .f-more{order:10}html.flow .f-learning{order:11}html.flow .f-volunteer{order:12}html.flow .f-hackathons{order:13}html.flow .f-contact{order:14}
 html.flow .sec-h{display:flex;align-items:center;gap:10px;margin:22px 2px 0;scroll-margin-top:72px}
 html.flow .sec-h .sn{font-family:"JetBrains Mono",monospace;font-size:12px;color:var(--acc);border:1px solid rgba(212,255,63,.35);background:rgba(212,255,63,.06);border-radius:7px;padding:3px 8px}
 html.light.flow .sec-h .sn{color:#4d7c0f;border-color:rgba(77,124,15,.35);background:#f2fbd8}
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
 html.flow #hajar{order:5}html.flow #mueen{order:6}html.flow #wadeh{order:7}html.flow #rawiyyah{order:8}html.flow #dhad{order:9}html.flow #khalaf{order:9}html.flow #next{order:9}
 html.flow #hajar,html.flow #mueen,html.flow #wadeh,html.flow #rawiyyah,html.flow #dhad,html.flow #khalaf{grid-column:span 3;align-self:stretch}
 html.flow .f-next .pj{grid-template-columns:1fr 1fr;grid-template-rows:auto}
 html.flow .f-next .pj-media{min-height:260px;border-bottom:0;border-inline-end:1px solid var(--line)}
 html.flow .f-more{order:10}html.flow .f-learning{order:11;grid-column:span 3}html.flow .f-volunteer{order:12;grid-column:span 3}html.flow .f-hackathons{order:13}html.flow .f-contact{order:14}
 html.flow .f-learning,html.flow .f-volunteer,html.flow .f-about,html.flow .f-vision{align-self:stretch}
 html.flow .vol{grid-template-columns:1fr}
 html.flow .f-hero .fr-body{padding:48px 56px}
 html.flow .f-hero h1{font-size:clamp(48px,5.4vw,72px)}
 html.flow .dock,html.flow .idx{display:none!important}
 html.flow .top{background:var(--bg);border-bottom:1px solid var(--line);padding:10px 20px}
 html.flow,html.flow body{scrollbar-width:none;-ms-overflow-style:none}html.flow::-webkit-scrollbar,html.flow body::-webkit-scrollbar{display:none;width:0;height:0}
 html.flow .fr{box-shadow:0 8px 24px rgba(0,0,0,.28)}html.light.flow .fr{box-shadow:0 1px 2px rgba(17,24,39,.05),0 6px 18px rgba(17,24,39,.06)}
 html.flow .f-quote blockquote{font-size:26px}
 html.flow .dock [data-act=in],html.flow .dock [data-act=out],html.flow .dock .sep{display:none}
 html:not(.flow) .sec-h{display:none!important}
 html.flow .sec-h{display:flex;align-items:center;gap:16px;grid-column:1/-1;margin:64px 0 2px;scroll-margin-top:100px}
 html.flow .sec-h .sn{font-family:"JetBrains Mono",monospace;font-size:15px;color:var(--acc);border:1px solid rgba(212,255,63,.35);background:rgba(212,255,63,.06);border-radius:8px;padding:5px 10px}
 html.flow .sec-h h2{font-size:34px;line-height:1.2;margin:0;white-space:nowrap}
 html.flow .sec-h i{flex:1;height:1px;background:linear-gradient(90deg,var(--line),transparent)}html[dir=rtl].flow .sec-h i{background:linear-gradient(-90deg,var(--line),transparent)}
 html.light.flow .sec-h .sn{color:#4d7c0f;border-color:rgba(77,124,15,.35);background:#f2fbd8}
 html.flow.reveal .fr,html.flow.reveal .sec-h{opacity:0;transform:translate3d(0,44px,0);transition:opacity .55s ease,transform .7s cubic-bezier(.2,.7,.2,1),border-color .3s,box-shadow .3s}
 html.flow.reveal .fr.seen,html.flow.reveal .sec-h.seen{opacity:1;transform:none}
 html.flow.reveal .sec-h{transition:opacity .6s ease,transform .6s ease}
}
@media (min-width:761px) and (max-width:1020px){html.flow .f-about,html.flow .f-vision,html.flow .f-learning,html.flow .f-volunteer,html.flow #hajar,html.flow #mueen,html.flow #wadeh,html.flow #rawiyyah,html.flow #dhad,html.flow #khalaf{grid-column:1/-1}html.flow .f-next .pj{grid-template-columns:1fr}}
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
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Arabic:wght@300;400;600;700&family=Inter:wght@400;600;700&family=JetBrains+Mono:wght@400;500;700&display=swap" rel="stylesheet">
<script>try{{var t=localStorage.getItem('theme'),h=new Date().getHours();if(t==='light'||(!t&&h>=5&&h<18))document.documentElement.classList.add('light');}}catch(e){{var h2=new Date().getHours();if(h2>=5&&h2<18)document.documentElement.classList.add('light');}}try{{if(localStorage.getItem('lang')==='ar'){{document.documentElement.classList.remove('lang-en');document.documentElement.lang='ar';document.documentElement.dir='rtl';}}}}catch(e){{}}</script>
<style>{css}</style>
</head>
<body>

<div id="intro" role="dialog" aria-label="Intro">
  <div id="iz-wrap"><svg id="iz-svg" viewBox="0 150 1600 900" preserveAspectRatio="xMidYMid slice" aria-hidden="true" direction="ltr" style="direction:ltr">
<defs>
 <radialGradient id="izsky" cx="50%" cy="85%" r="85%"><stop offset="0" stop-color="#1a2440"/><stop offset=".55" stop-color="#0f1626"/><stop offset="1" stop-color="#090c12"/></radialGradient>
 <radialGradient id="izmoon" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#eef1f5" stop-opacity=".22"/><stop offset="1" stop-color="#eef1f5" stop-opacity="0"/></radialGradient>
 <linearGradient id="izground" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1b2538"/><stop offset=".4" stop-color="#111827"/><stop offset="1" stop-color="#0a0e13"/></linearGradient>
 <radialGradient id="izglow" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#d4ff3f" stop-opacity=".32"/><stop offset="1" stop-color="#d4ff3f" stop-opacity="0"/></radialGradient>
 <linearGradient id="izskyday" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6fbcf0"/><stop offset=".55" stop-color="#b5ddf7"/><stop offset="1" stop-color="#eef7fc"/></linearGradient>
 <radialGradient id="izsun" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#fff1b8" stop-opacity=".9"/><stop offset=".4" stop-color="#ffe9a0" stop-opacity=".35"/><stop offset="1" stop-color="#ffe9a0" stop-opacity="0"/></radialGradient>
 <linearGradient id="izgroundday" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f1e2bf"/><stop offset=".35" stop-color="#e2cc9b"/><stop offset="1" stop-color="#c9ad74"/></linearGradient>
 <radialGradient id="izfloor" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#d4ff3f" stop-opacity=".13"/><stop offset="1" stop-color="#d4ff3f" stop-opacity="0"/></radialGradient>
</defs>
<rect x="-200" y="-200" width="2000" height="1400" fill="url(#izsky)"/>
<g class="iz-stars" fill="#dfe6f2" transform="translate(0 110)"><circle class="st" cx="518" cy="84" r="0.7" style="animation-delay:0.3s"/><circle class="st" cx="857" cy="205" r="0.7" style="animation-delay:3.6s"/><circle class="st" cx="344" cy="48" r="1.4" style="animation-delay:0.3s"/><circle class="st" cx="145" cy="238" r="1.8" style="animation-delay:0.5s"/><circle class="st" cx="357" cy="351" r="0.7" style="animation-delay:2.3s"/><circle class="st" cx="635" cy="547" r="0.7" style="animation-delay:2.2s"/><circle class="st" cx="213" cy="235" r="1.8" style="animation-delay:0.5s"/><circle class="st" cx="494" cy="457" r="0.9" style="animation-delay:0.4s"/><circle class="st" cx="914" cy="105" r="0.7" style="animation-delay:2.2s"/><circle class="st" cx="100" cy="33" r="0.9" style="animation-delay:2.0s"/><circle class="st" cx="851" cy="435" r="1.4" style="animation-delay:2.3s"/><circle class="st" cx="725" cy="168" r="0.9" style="animation-delay:2.8s"/><circle class="st" cx="391" cy="322" r="1.8" style="animation-delay:2.0s"/><circle class="st" cx="550" cy="251" r="1.8" style="animation-delay:3.9s"/><circle class="st" cx="189" cy="234" r="1.1" style="animation-delay:0.6s"/><circle class="st" cx="782" cy="22" r="0.7" style="animation-delay:3.1s"/><circle class="st" cx="917" cy="490" r="1.1" style="animation-delay:1.4s"/><circle class="st" cx="560" cy="278" r="1.4" style="animation-delay:0.3s"/><circle class="st" cx="150" cy="151" r="0.7" style="animation-delay:0.2s"/><circle class="st" cx="1122" cy="362" r="1.4" style="animation-delay:1.1s"/><circle class="st" cx="617" cy="374" r="0.7" style="animation-delay:3.8s"/><circle class="st" cx="569" cy="342" r="1.4" style="animation-delay:0.2s"/><circle class="st" cx="1229" cy="72" r="0.9" style="animation-delay:1.6s"/><circle class="st" cx="1467" cy="278" r="0.9" style="animation-delay:1.8s"/><circle class="st" cx="879" cy="495" r="1.4" style="animation-delay:3.5s"/><circle class="st" cx="445" cy="233" r="1.1" style="animation-delay:2.7s"/><circle class="st" cx="609" cy="129" r="0.7" style="animation-delay:0.7s"/><circle class="st" cx="371" cy="131" r="1.4" style="animation-delay:3.3s"/><circle class="st" cx="292" cy="158" r="0.9" style="animation-delay:1.7s"/><circle class="st" cx="591" cy="317" r="0.9" style="animation-delay:2.8s"/><circle class="st" cx="825" cy="346" r="0.7" style="animation-delay:1.8s"/><circle class="st" cx="1394" cy="533" r="1.8" style="animation-delay:1.6s"/><circle class="st" cx="638" cy="58" r="1.4" style="animation-delay:0.2s"/><circle class="st" cx="108" cy="117" r="0.9" style="animation-delay:0.4s"/><circle class="st" cx="961" cy="57" r="1.8" style="animation-delay:0.6s"/><circle class="st" cx="162" cy="204" r="0.7" style="animation-delay:0.3s"/><circle class="st" cx="333" cy="211" r="1.1" style="animation-delay:3.8s"/><circle class="st" cx="964" cy="266" r="0.7" style="animation-delay:3.4s"/><circle class="st" cx="1589" cy="261" r="1.4" style="animation-delay:1.2s"/><circle class="st" cx="231" cy="420" r="1.1" style="animation-delay:1.9s"/><circle class="st" cx="1107" cy="289" r="0.9" style="animation-delay:3.8s"/><circle class="st" cx="845" cy="82" r="1.8" style="animation-delay:3.7s"/><circle class="st" cx="1213" cy="167" r="0.7" style="animation-delay:2.8s"/><circle class="st" cx="418" cy="205" r="0.9" style="animation-delay:1.4s"/><circle class="st" cx="356" cy="303" r="1.8" style="animation-delay:1.3s"/><circle class="st" cx="357" cy="454" r="0.9" style="animation-delay:3.2s"/><circle class="st" cx="1309" cy="414" r="0.9" style="animation-delay:0.8s"/><circle class="st" cx="788" cy="409" r="0.7" style="animation-delay:3.2s"/><circle class="st" cx="756" cy="108" r="1.8" style="animation-delay:3.8s"/><circle class="st" cx="716" cy="525" r="1.1" style="animation-delay:3.8s"/><circle class="st" cx="583" cy="123" r="0.9" style="animation-delay:1.9s"/><circle class="st" cx="540" cy="270" r="1.8" style="animation-delay:3.4s"/><circle class="st" cx="767" cy="366" r="0.7" style="animation-delay:3.3s"/><circle class="st" cx="192" cy="218" r="0.9" style="animation-delay:1.9s"/><circle class="st" cx="286" cy="442" r="1.1" style="animation-delay:0.3s"/><circle class="st" cx="1514" cy="404" r="1.4" style="animation-delay:1.6s"/><circle class="st" cx="1515" cy="406" r="0.9" style="animation-delay:4.0s"/><circle class="st" cx="44" cy="331" r="1.4" style="animation-delay:3.2s"/><circle class="st" cx="234" cy="463" r="1.4" style="animation-delay:2.6s"/><circle class="st" cx="561" cy="307" r="0.9" style="animation-delay:0.1s"/><circle class="st" cx="1279" cy="407" r="0.7" style="animation-delay:2.1s"/><circle class="st" cx="1494" cy="243" r="0.9" style="animation-delay:3.3s"/><circle class="st" cx="338" cy="141" r="1.1" style="animation-delay:2.0s"/><circle class="st" cx="1222" cy="183" r="1.8" style="animation-delay:1.7s"/><circle class="st" cx="210" cy="510" r="1.1" style="animation-delay:3.6s"/><circle class="st" cx="1060" cy="456" r="1.8" style="animation-delay:1.7s"/><circle class="st" cx="1468" cy="281" r="1.8" style="animation-delay:0.6s"/><circle class="st" cx="817" cy="489" r="0.9" style="animation-delay:2.4s"/><circle class="st" cx="1242" cy="84" r="0.9" style="animation-delay:1.9s"/><circle class="st" cx="1160" cy="312" r="1.1" style="animation-delay:2.7s"/><circle class="st" cx="849" cy="270" r="0.7" style="animation-delay:3.5s"/><circle class="st" cx="91" cy="107" r="0.7" style="animation-delay:3.1s"/><circle class="st" cx="812" cy="315" r="0.7" style="animation-delay:1.8s"/><circle class="st" cx="980" cy="283" r="1.8" style="animation-delay:0.8s"/><circle class="st" cx="443" cy="285" r="1.4" style="animation-delay:2.0s"/><circle class="st" cx="396" cy="293" r="1.1" style="animation-delay:3.7s"/><circle class="st" cx="1428" cy="113" r="1.4" style="animation-delay:0.5s"/><circle class="st" cx="195" cy="248" r="0.7" style="animation-delay:2.7s"/><circle class="st" cx="685" cy="119" r="1.1" style="animation-delay:3.1s"/><circle class="st" cx="1435" cy="86" r="1.1" style="animation-delay:0.6s"/><circle class="st" cx="1413" cy="542" r="0.9" style="animation-delay:3.0s"/><circle class="st" cx="151" cy="496" r="0.9" style="animation-delay:4.0s"/><circle class="st" cx="1332" cy="90" r="1.4" style="animation-delay:4.0s"/><circle class="st" cx="646" cy="236" r="1.1" style="animation-delay:1.3s"/><circle class="st" cx="1155" cy="11" r="1.8" style="animation-delay:1.8s"/><circle class="st" cx="1125" cy="215" r="1.8" style="animation-delay:2.5s"/><circle class="st" cx="820" cy="36" r="0.9" style="animation-delay:3.9s"/><circle class="st" cx="168" cy="149" r="0.7" style="animation-delay:3.6s"/><circle class="st" cx="290" cy="423" r="1.4" style="animation-delay:3.4s"/><circle class="st" cx="1082" cy="530" r="1.4" style="animation-delay:0.6s"/><circle class="st" cx="1471" cy="320" r="1.1" style="animation-delay:0.4s"/><circle class="st" cx="92" cy="385" r="1.4" style="animation-delay:3.6s"/><circle class="st" cx="430" cy="9" r="0.7" style="animation-delay:3.2s"/><circle class="st" cx="134" cy="479" r="0.7" style="animation-delay:1.1s"/><circle class="st" cx="195" cy="6" r="1.8" style="animation-delay:1.7s"/><circle class="st" cx="1465" cy="348" r="0.7" style="animation-delay:2.1s"/><circle class="st" cx="381" cy="61" r="0.9" style="animation-delay:1.0s"/><circle class="st" cx="290" cy="522" r="1.1" style="animation-delay:2.1s"/><circle class="st" cx="329" cy="250" r="0.9" style="animation-delay:1.1s"/><circle class="st" cx="1286" cy="557" r="0.7" style="animation-delay:0.1s"/><circle class="st" cx="1173" cy="309" r="0.9" style="animation-delay:2.1s"/><circle class="st" cx="393" cy="250" r="1.4" style="animation-delay:2.6s"/><circle class="st" cx="873" cy="498" r="1.8" style="animation-delay:1.2s"/><circle class="st" cx="344" cy="129" r="0.9" style="animation-delay:3.3s"/><circle class="st" cx="1131" cy="356" r="1.4" style="animation-delay:4.0s"/><circle class="st" cx="1571" cy="469" r="0.7" style="animation-delay:0.3s"/><circle class="st" cx="1185" cy="143" r="0.9" style="animation-delay:0.2s"/><circle class="st" cx="1064" cy="213" r="1.8" style="animation-delay:2.7s"/><circle class="st" cx="451" cy="136" r="1.1" style="animation-delay:0.2s"/><circle class="st" cx="297" cy="151" r="0.7" style="animation-delay:1.1s"/><circle class="st" cx="1539" cy="545" r="1.8" style="animation-delay:1.3s"/><circle class="st" cx="55" cy="494" r="0.9" style="animation-delay:1.4s"/><circle class="st" cx="2" cy="214" r="1.4" style="animation-delay:1.1s"/><circle class="st" cx="1050" cy="139" r="0.7" style="animation-delay:0.4s"/><circle class="st" cx="1307" cy="81" r="1.8" style="animation-delay:0.2s"/><circle class="st" cx="36" cy="170" r="0.9" style="animation-delay:0.3s"/><circle class="st" cx="1532" cy="478" r="0.9" style="animation-delay:2.6s"/><circle class="st" cx="1146" cy="492" r="1.4" style="animation-delay:3.1s"/><circle class="st" cx="1153" cy="277" r="1.1" style="animation-delay:2.9s"/><circle class="st" cx="1029" cy="25" r="1.8" style="animation-delay:2.5s"/><circle class="st" cx="1174" cy="455" r="0.9" style="animation-delay:3.6s"/><circle class="st" cx="1205" cy="318" r="0.7" style="animation-delay:3.3s"/><circle class="st" cx="934" cy="500" r="0.9" style="animation-delay:0.3s"/><circle class="st" cx="67" cy="357" r="0.7" style="animation-delay:1.5s"/><circle class="st" cx="722" cy="28" r="0.7" style="animation-delay:2.5s"/><circle class="st" cx="1089" cy="274" r="0.7" style="animation-delay:1.8s"/><circle class="st" cx="112" cy="522" r="1.8" style="animation-delay:0.4s"/><circle class="st" cx="842" cy="418" r="1.4" style="animation-delay:1.0s"/><circle class="st" cx="119" cy="149" r="0.9" style="animation-delay:0.9s"/><circle class="st" cx="1040" cy="258" r="1.4" style="animation-delay:0.3s"/><circle class="st" cx="1457" cy="161" r="0.7" style="animation-delay:2.5s"/><circle class="st" cx="1028" cy="43" r="0.9" style="animation-delay:1.3s"/><circle class="st" cx="1042" cy="388" r="1.8" style="animation-delay:2.3s"/><circle class="st" cx="20" cy="34" r="1.1" style="animation-delay:3.9s"/><circle class="st" cx="159" cy="122" r="1.4" style="animation-delay:1.2s"/><circle class="st" cx="826" cy="260" r="1.4" style="animation-delay:3.1s"/><circle class="st" cx="1589" cy="307" r="1.1" style="animation-delay:3.9s"/><circle class="st" cx="1498" cy="10" r="1.4" style="animation-delay:0.3s"/><circle class="st" cx="811" cy="557" r="1.1" style="animation-delay:1.5s"/><circle class="st" cx="1466" cy="521" r="0.7" style="animation-delay:2.3s"/><circle class="st" cx="227" cy="293" r="1.1" style="animation-delay:0.5s"/><circle class="st" cx="1312" cy="285" r="0.7" style="animation-delay:2.8s"/><circle class="st" cx="370" cy="503" r="1.4" style="animation-delay:1.6s"/><circle class="st" cx="255" cy="532" r="1.4" style="animation-delay:1.6s"/><circle class="st" cx="1163" cy="233" r="1.4" style="animation-delay:1.3s"/><circle class="st" cx="1344" cy="1" r="1.1" style="animation-delay:3.4s"/><circle class="st" cx="192" cy="519" r="0.7" style="animation-delay:3.6s"/><circle class="st" cx="464" cy="208" r="1.4" style="animation-delay:1.6s"/><circle class="st" cx="1392" cy="43" r="1.4" style="animation-delay:3.0s"/><circle class="st" cx="1367" cy="157" r="0.7" style="animation-delay:3.3s"/></g>
<g transform="translate(0 120)"><circle cx="1250" cy="170" r="190" fill="url(#izmoon)"/>
<circle cx="1250" cy="170" r="74" fill="#e8ecf2"/><circle cx="1226" cy="150" r="13" fill="#d3d9e2"/><circle cx="1272" cy="196" r="9" fill="#d3d9e2"/><circle cx="1280" cy="140" r="6" fill="#d3d9e2"/>
<circle cx="330" cy="250" r="18" fill="#2f3d5c"/></g>
<g class="iz-day">
 <rect x="-200" y="-200" width="2000" height="1300" fill="url(#izskyday)"/>
<g transform="translate(0 120)"> <circle cx="1250" cy="170" r="230" fill="url(#izsun)"/>
 <circle cx="1250" cy="170" r="70" fill="#ffd45c"/><circle cx="1250" cy="170" r="70" fill="none" stroke="#fff3c4" stroke-width="6" opacity=".7"/>
 <g class="iz-cloud" style="animation-duration:70s"><g transform="translate(240 170) scale(1.3)" fill="#ffffff"><ellipse cx="0" cy="0" rx="60" ry="22"/><ellipse cx="-28" cy="-10" rx="30" ry="22"/><ellipse cx="18" cy="-18" rx="34" ry="28"/><ellipse cx="46" cy="-4" rx="26" ry="18"/></g></g><g class="iz-cloud" style="animation-duration:90s"><g transform="translate(620 110) scale(0.9)" fill="#ffffff"><ellipse cx="0" cy="0" rx="60" ry="22"/><ellipse cx="-28" cy="-10" rx="30" ry="22"/><ellipse cx="18" cy="-18" rx="34" ry="28"/><ellipse cx="46" cy="-4" rx="26" ry="18"/></g></g><g class="iz-cloud" style="animation-duration:80s"><g transform="translate(980 250) scale(1.1)" fill="#ffffff"><ellipse cx="0" cy="0" rx="60" ry="22"/><ellipse cx="-28" cy="-10" rx="30" ry="22"/><ellipse cx="18" cy="-18" rx="34" ry="28"/><ellipse cx="46" cy="-4" rx="26" ry="18"/></g></g><g class="iz-cloud" style="animation-duration:100s"><g transform="translate(1480 330) scale(0.8)" fill="#ffffff"><ellipse cx="0" cy="0" rx="60" ry="22"/><ellipse cx="-28" cy="-10" rx="30" ry="22"/><ellipse cx="18" cy="-18" rx="34" ry="28"/><ellipse cx="46" cy="-4" rx="26" ry="18"/></g></g><g class="iz-cloud" style="animation-duration:95s"><g transform="translate(420 380) scale(0.7)" fill="#ffffff"><ellipse cx="0" cy="0" rx="60" ry="22"/><ellipse cx="-28" cy="-10" rx="30" ry="22"/><ellipse cx="18" cy="-18" rx="34" ry="28"/><ellipse cx="46" cy="-4" rx="26" ry="18"/></g></g><g class="iz-cloud" style="animation-duration:85s"><g transform="translate(1700 140) scale(1.0)" fill="#ffffff"><ellipse cx="0" cy="0" rx="60" ry="22"/><ellipse cx="-28" cy="-10" rx="30" ry="22"/><ellipse cx="18" cy="-18" rx="34" ry="28"/><ellipse cx="46" cy="-4" rx="26" ry="18"/></g></g><path d="M560 230 q7 -7 14 0 q7 -7 14 0" fill="none" stroke="#3b4a5e" stroke-width="2.2" stroke-linecap="round"/><path d="M600 250 q7 -7 14 0 q7 -7 14 0" fill="none" stroke="#3b4a5e" stroke-width="2.2" stroke-linecap="round"/><path d="M585 205 q7 -7 14 0 q7 -7 14 0" fill="none" stroke="#3b4a5e" stroke-width="2.2" stroke-linecap="round"/></g>
</g>
<ellipse class="iz-ground" cx="800" cy="1420" rx="1300" ry="780" fill="url(#izground)" stroke="rgba(212,255,63,.28)" stroke-width="2"/>
<g class="iz-grid" fill="none" stroke="rgba(130,170,255,.07)" stroke-width="1.5"><ellipse cx="800" cy="1420" rx="1150" ry="690" /><ellipse cx="800" cy="1420" rx="1000" ry="600" /><ellipse cx="800" cy="1420" rx="850" ry="510" /><ellipse cx="800" cy="1420" rx="700" ry="420" /><ellipse cx="800" cy="1420" rx="550" ry="330" /><ellipse cx="800" cy="1420" rx="400" ry="240" /></g>
<ellipse class="iz-shadow" cx="850" cy="738" rx="200" ry="16" fill="#05070b" opacity=".45"/>
<ellipse cx="865" cy="650" rx="260" ry="80" fill="url(#izfloor)"/>
<circle class="iz-glow" cx="865" cy="566" r="190" fill="url(#izglow)"/>
<rect class="iz-desk" x="730" y="612" width="280" height="11" rx="3" fill="#2b3649"/>
<rect class="iz-leg" x="748" y="623" width="9" height="105" fill="#222c3c"/><rect class="iz-leg" x="984" y="623" width="9" height="105" fill="#222c3c"/>
<rect x="966" y="590" width="18" height="22" rx="3" fill="#3a4a62"/><path d="M984 595 q9 0 9 8 q0 8 -9 8" fill="none" stroke="#3a4a62" stroke-width="3"/>
<polygon points="782,612 948,612 962,621 768,621" fill="#3b4b63"/>
<rect x="788" y="514" width="154" height="98" rx="7" fill="#1c2534"/>
<rect id="iz-scr" x="794" y="520" width="142" height="86" rx="3" style="fill:var(--bg)"/>
<g class="iz-term" font-family="JetBrains Mono, monospace" font-size="7">
 <circle cx="800" cy="526" r="1.6" fill="#ff5f57"/><circle cx="805.5" cy="526" r="1.6" fill="#febc2e"/><circle cx="811" cy="526" r="1.6" fill="#28c840"/>
 <text x="800" y="542" fill="#d4ff3f">&gt; <tspan fill="#82aaff">whoami</tspan></text>
 <text class="iz-t2" x="800" y="556" fill="#e6edf3" font-size="9" font-family="Inter, sans-serif">Yasmin Almomen</text>
 <text class="iz-t3" x="800" y="570" fill="#8b98a7">&gt; open portfolio</text>
 <rect class="iz-cur" x="800" y="576" width="5" height="8" fill="#d4ff3f"/>
</g>
<defs>
 <linearGradient id="izbody" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#1c2435"/><stop offset=".7" stop-color="#2a3449"/><stop offset="1" stop-color="#43516f"/></linearGradient>
 <linearGradient id="izhead" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#222c40"/><stop offset=".65" stop-color="#313d58"/><stop offset="1" stop-color="#55668a"/></linearGradient>
</defs>
<g transform="translate(336 237) scale(.6)">
 <rect x="548" y="672" width="168" height="15" rx="7" fill="#273146"/>
 <rect x="626" y="687" width="12" height="120" fill="#1c2434"/>
 <path d="M578 818 L632 803 L686 818" stroke="#1c2434" stroke-width="9" stroke-linecap="round" fill="none"/>
 <path d="M698 574 C726 596 750 612 774 622" stroke="#2c3752" stroke-width="20" stroke-linecap="round" fill="none"/>
 <path d="M701 571 C728 591 751 607 773 617" stroke="#d4ff3f" stroke-opacity=".45" stroke-width="2.5" stroke-linecap="round" fill="none"/>
 <ellipse cx="779" cy="623" rx="10" ry="6.5" fill="#4a5878"/>
 <path d="M632 432 C662 432 680 454 680 484 C680 506 676 524 676 536 C692 548 706 562 710 580 L714 676 L552 676 C548 632 552 598 562 578 C572 558 584 542 588 530 C583 516 582 500 582 484 C582 454 602 432 632 432 Z" fill="url(#izbody)"/>
 <path d="M632 432 C662 432 680 454 680 484 C680 512 678 530 690 548 C702 566 706 590 702 606 C668 620 600 620 564 606 C556 590 566 562 578 546 C588 532 583 510 582 484 C582 454 602 432 632 432 Z" fill="url(#izhead)"/>
 <path d="M604 448 C596 470 596 500 604 526" stroke="#3b4864" stroke-opacity=".5" stroke-width="2" fill="none"/>
 <path d="M566 606 C600 620 668 620 702 606" stroke="#4a5878" stroke-opacity=".6" stroke-width="1.8" fill="none"/>
 <path d="M671 455 C682 476 682 506 680 528 C686 546 700 562 704 584" stroke="#d4ff3f" stroke-opacity=".8" stroke-width="3" stroke-linecap="round" fill="none"/>
 <rect x="560" y="602" width="146" height="82" rx="18" fill="#1d2536"/>
 <rect x="560" y="602" width="146" height="82" rx="18" fill="none" stroke="#2e3a52" stroke-width="2"/>
 <path d="M690 612 C700 632 702 656 700 676" stroke="#d4ff3f" stroke-opacity=".3" stroke-width="2.5" fill="none"/>
</g>
</svg></div>
  <div class="iz-ui">
    <div class="iz-top"><span class="iz-logo"><span class="u">yasmin</span><span class="m">@</span><span class="h">portfolio</span><span class="m">:~$</span></span><button class="iz-skip" id="iz-skip">{T('تخطي','skip')}</button></div>
    <div class="iz-bottom">
      <p class="iz-hi">{T('أهلًا، أنا ياسمين','Hi, I’m Yasmin')}</p>
      <button class="iz-go" id="iz-go">{T('ابدأ الرحلة','start the journey')}<span class="iz-arr" aria-hidden="true">↓</span></button>
      <p class="iz-hint">{T('مرّر أو اضغط للدخول','scroll or tap to enter')}</p>
    </div>
  </div>
  <div id="iz-flash"></div>
</div>
<header class="top">
  <a href="#" class="logo" data-go="hero"><span class="u">yasmin</span><span class="m">@</span><span class="h">portfolio</span><span class="m">:~$</span></a>
  <nav class="nav">
    <button class="board-only" data-go="overview">⊞ {T('البورد','board')}</button>
    <button data-go="about">{T('عنّي','About')}</button>
    <button data-go="projects">{T('المشاريع','Projects')}</button>
    <button data-go="learning">{T('الشهادات والخبرات','Experience')}</button>
    <button data-go="contact">{T('تواصل','Contact')}</button>
  </nav>
  <div class="tr"><a class="chipbtn board-only" href="./">{T('عرض عادي','normal view')}</a><button class="chipbtn" id="theme" aria-label="Light / dark mode"><span class="theme-ic" id="theme-ic"><svg class=ti-sun viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.93 4.93l1.41 1.41M17.66 17.66l1.41 1.41M2 12h2M20 12h2M6.34 17.66l-1.41 1.41M19.07 4.93l-1.41 1.41"/></svg><svg class=ti-moon viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"/></svg></span></button><button class="chipbtn" id="lang" aria-label="Switch language / تغيير اللغة">{T('EN','عربي')}</button></div>
</header>

<div id="vp"><div id="board">{lines}{notes}{secs}{quote}{hero}{hajar}{mueen}{wadeh}{raw}{dhad}{khalaf}{nextp}{minis}{about}{vision}{learning}{volunteer}{hacks}{contact}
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
  if(id==='overview') return {{x:60,y:20,w:3380,h:4380}};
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
  {{ const G={{vision:'about',hajar:'projects',mueen:'projects',wadeh:'projects',rawiyyah:'projects',dhad:'projects',khalaf:'projects',next:'projects',more:'projects',volunteer:'learning',hackathons:'learning'}}, g=G[id]||id; document.querySelectorAll('.nav button').forEach(b=>b.classList.toggle('on',b.dataset.go===g)); }}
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
  {{ const sv=document.getElementById('iz-svg'), fit=()=>sv.setAttribute('viewBox',(innerWidth<innerHeight?'50':'0')+' 150 1600 900'); fit(); addEventListener('resize',fit); }}
  let seen=false; try{{ seen=localStorage.getItem('introSeen')==='1'; }}catch(_){{}}
  if(seen&&!new URLSearchParams(location.search).has('intro')){{ intro.style.display='none'; done=true; window.__intro={{run(){{}},skip(){{}}}}; startSite(); return; }}
  root.style.overflow='hidden';
  const finish=()=>{{ if(done) return; done=true; try{{ localStorage.setItem('introSeen','1'); }}catch(_){{}} intro.classList.add('gone'); root.style.overflow=prevOv; setTimeout(()=>{{ intro.style.display='none'; }},900); if(!root.classList.contains('arrive')) startSite(); }};
  const skip=()=>{{ if(done) return; intro.classList.add('run','flash'); setTimeout(finish,260); }};
  const run=()=>{{
    if(running||done) return; running=true; intro.classList.add('run','typing');
    if(RM){{ skip(); return; }}
    setTimeout(()=>{{
      const r=scr.getBoundingClientRect(), cx=r.left+r.width/2, cy=r.top+r.height/2;
      const k=Math.max(innerWidth/r.width,innerHeight/r.height)*1.3;
      wrap.style.transformOrigin=cx+'px '+cy+'px';
      wrap.classList.add('zoom');
      wrap.style.transform=`translate(${{innerWidth/2-cx}}px,${{innerHeight/2-cy}}px) scale(${{k}})`;
      setTimeout(()=>intro.classList.add('dive'),250);
      setTimeout(()=>{{ intro.classList.add('gone'); root.classList.add('arrive'); startSite(); }},1450);
      setTimeout(finish,2300);
    }},700);
  }};
  window.__intro={{run,skip}};
  document.getElementById('iz-go').addEventListener('click',e=>{{ e.stopPropagation(); run(); }});
  document.getElementById('iz-skip').addEventListener('click',e=>{{ e.stopPropagation(); skip(); }});
  intro.addEventListener('click',()=>run());
  intro.addEventListener('wheel',e=>{{ e.preventDefault(); if(e.deltaY>8) run(); }},{{passive:false}});
  let ty0=null; intro.addEventListener('touchstart',e=>{{ ty0=e.touches[0].clientY; }},{{passive:true}});
  intro.addEventListener('touchend',e=>{{ if(ty0!==null&&ty0-e.changedTouches[0].clientY>40) run(); ty0=null; }});
  addEventListener('keydown',e=>{{ if(done) return; if(['Enter',' ','ArrowDown','PageDown'].includes(e.key)){{ e.preventDefault(); run(); }} if(e.key==='Escape') skip(); }});
  setTimeout(()=>{{ try{{ document.getElementById('iz-go').focus({{preventScroll:true}}); }}catch(_){{}} }},300);
}})();
}})();
</script>
</body>
</html>
'''
open(OUT,'w',encoding='utf-8').write(html)
print('ok', len(html))
