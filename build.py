import base64
def b64(p): return base64.b64encode(open(p,'rb').read()).decode()
HERO = "data:image/webp;base64," + b64('assets/hero-cutout.webp')
AV   = "data:image/webp;base64," + b64('assets/mobile-avatar.webp')

roles = [
  dict(date="Jun 2025 — Present", badge="ft", role="Product Manager", org="Jio Financial Services &middot; Mumbai", featured=True,
       highlight="As the sole PM on JioPay, I own seven parallel workstreams &mdash; I built and launched the merchant website, stood up the developer portal, and I&rsquo;m building a net-new billing product end to end.",
       details=[],
       groups=[
         ("Merchant website &amp; releases", [
            "Led the end-to-end build and public launch of the JioPay merchant website in ~2.5 months &mdash; owning the UX, information architecture, and content from a blank page to a live product.",
            "As the sole PM, I own the site&rsquo;s monthly release cycle &mdash; 10+ releases since launch, each bundling 5+ enhancements &mdash; and wrote the SOP that governs how we version and deploy.",
            "Instrumented Google Analytics to steer the roadmap: the site has passed 52K+ users year-to-date (~8K+ monthly active), and I use that data to A/B validate design changes and prioritise every release.",
            "Benchmarked against 4 competitors and turned the gaps into an approved 6-month roadmap, now in active development &mdash; coordinating delivery across 6+ functions and an external vendor."]),
         ("Developer portal", [
            "Built JioPay&rsquo;s developer documentation portal (docs.jiopay.in) from the ground up, and hand-coded the landing page myself for a cleaner developer experience.",
            "Published and maintain the full API catalogue &mdash; 28 live endpoints across 6 sections &mdash; with copy-ready SDK guides so developers can self-serve their integration.",
            "Grew the portal past 53K page views since its August launch, and wired an &lsquo;Ask AI&rsquo; feature to multiple LLMs for 24/7 integration support.",
            "Represented the product at Finovate, the organisation&rsquo;s flagship event."]),
         ("AI &amp; customer support", [
            "Architected an AI-powered support chatbot end to end &mdash; evaluating the options, writing the requirements, running the cost/benefit analysis, designing the conversation flows, and selecting the build &mdash; now queued to go live this quarter."]),
         ("Lead generation &amp; marketing", [
            "Delivered the first phase of a lead-capture and nurturing system on Zoho CRM &mdash; ~2,500 merchant leads since May 2026, all routed to sales &mdash; with 2 custom APIs and a mailer that makes first contact within 10 seconds of sign-up.",
            "Ran 3 enablement workshops training 40+ salespeople on the new workflow.",
            "Run a tiered comms strategy &mdash; a monthly newsletter for JioPay&rsquo;s top 13 merchants plus a quarterly org-wide edition, published 100% on schedule &mdash; and built the blogs microsite end to end (live July 2026, four posts a week)."]),
         ("New product ownership", [
            "Conceived and own a net-new digital billing product end to end &mdash; from research and strategy through the functional spec &mdash; and I&rsquo;m building it single-handedly, targeting completion by end of October 2026.",
            "Scoped the marketplace-plugin strategy for Shopify and WooCommerce; the plugins are now in testing ahead of publishing."]),
       ],
       tags=["Product","Payments","UX/UI","AI","Marketing","Analytics"]),
  dict(date="Apr — Jun 2024", badge="intern", role="Associate, Summer Intern", org="Morgan Stanley &middot; Mumbai", featured=True,
       highlight="I automated two critical risk reports in Python &mdash; cutting manual effort by ~91% and improving data accuracy ~15%.",
       details=["I rebuilt the daily Counterparty Risk and weekly Global IA reporting from the ground up, replacing manual assembly with automated Python pipelines.",
                "The weekly automation alone saved around 5 man-hours every week (an ~80% efficiency gain), while the daily report cut manual processing time by roughly 91% and improved accuracy ~15%.",
                "I also dug into large datasets with Excel and Power BI to surface 5+ key risk drivers, and presented those insights to global teams.",
                "Working cross-functionally, I wrote 2+ process documents to remove redundancy and keep operations running smoothly."],
       tags=["Python","Power BI","Risk"]),
  dict(date="Oct 2022 — May 2023", badge="intern", role="Research Assistant", org="IIT Bombay &middot; Mumbai", featured=True,
       highlight="I built a deep-learning model to detect cancer-cell nuclei in tissue scans &mdash; ~95% accuracy, 0.79 F1.",
       details=["Using U-Net and Hover-Net architectures, I segmented CT tissue images and generated masks that outline individual cancer-cell nuclei across different human organs.",
                "With limited labelled data, I leaned on image-augmentation techniques to expand the training set and push accuracy to around 95% with a 0.79 F1 score."],
       tags=["TensorFlow","Deep Learning","Computer Vision"]),
  dict(date="Aug — Sep 2022", badge="intern", role="Intern", org="L&amp;T Infotech (LTI) &middot; Mumbai", featured=False,
       highlight="I led an end-to-end ML project and built an NLP chatbot with human-like, sentiment-aware replies.",
       details=["I handled the full pipeline &mdash; preprocessing numerical, textual, ordinal, and date-time data in Python (NumPy, Pandas, Matplotlib) and building regression and classification models.",
                "I then built a chatbot that texts like a person, using NLP and sentiment analysis to read tone and respond naturally."],
       tags=["NLP","Python","ML"]),
  dict(date="Oct — Nov 2021", badge="intern", role="Research Assistant", org="Indian Institute of Foreign Trade &middot; Delhi", featured=False,
       highlight="I researched blockchain for supply-chain transparency, turning my findings into data-backed recommendations.",
       details=["I worked on trade-facilitation and logistics projects in supply-chain management, focusing on how blockchain could improve transparency and efficiency.",
                "I studied SCM fundamentals and helped introduce technology-driven approaches to manage it."],
       tags=["Blockchain","Research"]),
  dict(date="Aug — Sep 2021", badge="intern", role="Data Visualization Intern", org="Citizen's Association for Child's Rights &middot; Mumbai", featured=False,
       highlight="I built a MERN website + impact tracker for a children's-rights NGO, helping lift volunteer sign-ups ~15%.",
       details=["I designed and built a MERN-stack site that visualizes the NGO's past and ongoing projects and the impact behind them.",
                "I added a tracking system so benefactors could follow progress across sectors, plus a space where visitors could browse active projects and volunteer for causes they cared about."],
       tags=["MERN","Data Viz","Social Impact"]),
  dict(date="Jun — Jul 2021", badge="intern", role="Data Analyst Intern", org="L&amp;T Electrical &amp; Automation &middot; Mumbai", featured=False,
       highlight="I built sales dashboards in SAP-HANA / BI-BO and MIS reports that informed managers' decisions.",
       details=["I studied Business Information Warehouse (BIW) and MIS using SAP-HANA and BI-BO, and used them for data analysis to improve the end experience.",
                "Working in a team, I built a dashboard and two reports, turning raw data into information that supported real business decisions."],
       tags=["SAP-HANA","BI"]),
  dict(date="Dec 2020 — Mar 2021", badge="intern", role="Project Trainee", org="Winsoft Technology &middot; Mumbai", featured=False,
       highlight="My first role &mdash; I built and deployed small front-end projects on the MERN stack.",
       details=["I worked with the development team on small-scale front-end projects using the MERN stack.",
                "I focused on getting developed projects deployed &mdash; my first real taste of shipping software."],
       tags=["MERN","Frontend"]),
]
def bdg(b): return ('<span class="badge badge-ft">Full-time</span>' if b=='ft' else '<span class="badge badge-intern">Internship</span>')
def tgs(t): return "".join('<span class="chip">{}</span>'.format(x) for x in t)
EXP_PLAIN=[
 "I&rsquo;m the only product person on JioPay, looking after seven projects at once &mdash; I built and launched the payments website, created a documentation site for developers, and I&rsquo;m designing a brand-new billing product from scratch, all on my own.",
 "I swapped two slow, manual reports for software that builds them on its own &mdash; saving the team hours every week and making the numbers more reliable.",
 "I built an AI tool that looks through medical scans and flags likely cancer cells &mdash; and it&rsquo;s right about 95% of the time.",
 "I ran a machine-learning project end to end, then built a chatbot that chats like a real person and can sense whether you sound happy or upset.",
 "I dug into how a secure, shared digital record could make it easier to trust and track where products come from.",
 "I built a website for a children&rsquo;s charity that made it easier for people to find causes and sign up &mdash; about 15% more volunteers joined.",
 "I turned messy sales data into clear dashboards and reports that helped managers make their calls.",
 "My first job ever &mdash; I helped build small websites and get them online for real people to use.",
]
for _r,_t in zip(roles, EXP_PLAIN): _r["plain"]=_t

EXP_DPLAIN=[
 "I&rsquo;m the sole product manager across seven projects at once, so most weeks touch a bit of everything. I built the company&rsquo;s payments website from a blank page and launched it in about two and a half months, and I now run its monthly updates myself &mdash; more than ten so far. I watch how people actually use the site (it&rsquo;s passed 52,000 visitors this year) and let that decide what I build next. I also built a documentation site for developers from scratch &mdash; now past 53,000 views &mdash; set up a system that&rsquo;s gathered around 2,500 sales leads and emails each one within ten seconds, write the company newsletters, and I&rsquo;m quietly building a brand-new billing product entirely by myself, aiming to finish by the end of October.",
 "Instead of people piecing two important reports together by hand, I got software to build them automatically &mdash; which saved about five hours a week and meant far fewer slips. I also dug through huge piles of data to spot the main things that could go wrong, shared what I found with teams around the world, and wrote simple guides so everyone worked the same way.",
 "I built an AI tool that looks at medical scans and carefully outlines cancer cells in different parts of the body. There weren&rsquo;t many example scans to learn from, so I made extra practice ones out of what we had &mdash; and got it right about 95% of the time.",
 "I took a big, messy pile of information, tidied it up, and used it to make smart predictions. Then I built a chatbot that chats like a real person and can pick up on whether someone sounds happy or upset before it replies.",
 "I looked into how trade and shipping could run more smoothly, focusing on how a secure, shared digital record could make it easier to see exactly where products come from &mdash; and to trust that information.",
 "I built a website for a charity that helps children, showing the projects they&rsquo;ve done and the difference they&rsquo;ve made. I added a way for supporters to follow along, plus a spot where visitors could browse causes and sign up to help with the ones they cared about.",
 "I learned a couple of business tools and used them to make sense of the company&rsquo;s sales numbers. Working with my team, I turned all that raw data into a clear dashboard and two reports managers could actually use.",
 "In my very first job, I helped the team build small websites and focused on getting them online for real people &mdash; my first taste of actually putting software out into the world.",
]
for _r,_t in zip(roles, EXP_DPLAIN): _r["dplain"]="<ul class='tl-points'><li>"+_t+"</li></ul>"

# Jio: grouped plain-language sections for magic mode (mirrors the normal-mode groups)
JIO_PLAIN_GROUPS=[
 ("The payments website", [
   "I built the company&rsquo;s payments website from a blank page and launched it in about two and a half months.",
   "Now I run its monthly updates on my own &mdash; more than ten so far &mdash; and I watch how people actually use it (it&rsquo;s passed 52,000 visitors this year) to decide what to build next.",
   "I compared it against four rival sites and turned the gaps into a six-month plan that got approved and is now being built."]),
 ("The developer site", [
   "I built a separate site that helps other developers connect to our payment tools, and coded the main page myself.",
   "It lays out all 28 ways to plug in, with ready-to-copy examples &mdash; and it&rsquo;s already passed 53,000 views.",
   "I added an &lsquo;Ask AI&rsquo; helper too, so developers can get answers any time of day."]),
 ("The AI helper", [
   "I designed an AI assistant to answer customer questions &mdash; comparing the options, planning how it should talk, and picking the right one to build. It goes live this quarter."]),
 ("Finding &amp; keeping customers", [
   "I set up a system that&rsquo;s gathered around 2,500 interested businesses and emails each one within ten seconds of signing up.",
   "I ran three training sessions for 40+ salespeople, write the company newsletters, and built a blog site from scratch that now publishes four posts a week."]),
 ("Building something new", [
   "I came up with a brand-new billing product and I&rsquo;m building the whole thing by myself, aiming to finish by the end of October.",
   "I also mapped out how to put our tools on shopping platforms like Shopify &mdash; those are now being tested."]),
]
roles[0]["dplain"]="".join("<p class='tl-group-h'>{}</p><ul class='tl-points'>{}</ul>".format(h,"".join("<li>{}</li>".format(p) for p in ps)) for h,ps in JIO_PLAIN_GROUPS)

def body(r):
    if r.get('groups'):
        inner=""
        for head,ps in r['groups']:
            inner+='<p class="tl-group-h">{}</p><ul class="tl-points">{}</ul>'.format(head, "".join("<li>{}</li>".format(x) for x in ps))
    else:
        inner='<ul class="tl-points">{}</ul>'.format("".join("<li>{}</li>".format(x) for x in r['details']))
    dm=(' data-magic="'+r['plain']+'"') if r.get('plain') else ''
    ddm=(' data-magic="'+r['dplain']+'"') if r.get('dplain') else ''
    return ('<p class="tl-highlight"'+dm+'>{h}</p><div class="tl-details"'+ddm+'>'+inner+'</div>'
            '<button class="tl-toggle" aria-expanded="false">More details<span class="chev">&#9662;</span></button>'
            '<div class="tl-tags">{t}</div>').format(h=r['highlight'], t=tgs(r['tags']))
def split_org(org):
    parts=org.split('&middot;'); name=parts[0].strip()
    loc=('&middot; '+parts[1].strip()) if len(parts)>1 else ''
    return name,loc
ROLE_META={
 "Jio Financial Services":("Jio","purple"),
 "Morgan Stanley":("MS","rose"),
 "IIT Bombay":("IIT","teal"),
 "L&amp;T Infotech (LTI)":("LTI","amber"),
 "Indian Institute of Foreign Trade":("IIFT","purple"),
 "Citizen's Association for Child's Rights":("CACR","rose"),
 "L&amp;T Electrical &amp; Automation":("L&amp;T","teal"),
 "Winsoft Technology":("WT","amber"),
}
def meta(r):
    name,_=split_org(r['org']); return ROLE_META.get(name,("&bull;","purple"))
ROLE_TYPE={
 "Jio Financial Services":"product",
 "Morgan Stanley":"analytics",
 "IIT Bombay":"research",
 "L&amp;T Infotech (LTI)":"code",
 "Indian Institute of Foreign Trade":"research",
 "Citizen's Association for Child's Rights":"analytics",
 "L&amp;T Electrical &amp; Automation":"analytics",
 "Winsoft Technology":"code",
}
PIN_ICONS={
 "product":'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 2.5 20 7v10l-8 4.5L4 17V7z"/><path d="M4 7l8 4.5L20 7"/><line x1="12" y1="11.5" x2="12" y2="21.5"/></svg>',
 "analytics":'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><line x1="5" y1="20" x2="5" y2="12"/><line x1="12" y1="20" x2="12" y2="5"/><line x1="19" y1="20" x2="19" y2="14"/></svg>',
 "research":'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M9 3h6M10 3v5l-4.6 8.2A2 2 0 0 0 7.2 20h9.6a2 2 0 0 0 1.8-3.8L14 8V3"/></svg>',
 "code":'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M8 8l-4 4 4 4M16 8l4 4-4 4"/></svg>',
}
def pin_icon(r):
    name,_=split_org(r['org']); return PIN_ICONS.get(ROLE_TYPE.get(name,"product"),"")
LOGOS={
 "Jio Financial Services":"jio.svg",
 "Morgan Stanley":"ms.png",
 "IIT Bombay":"iit.png",
 "L&amp;T Infotech (LTI)":"lti.png",
 "Indian Institute of Foreign Trade":"iift.png",
 "Citizen's Association for Child's Rights":"cacr.png",
 "L&amp;T Electrical &amp; Automation":"lt.png",
 "Winsoft Technology":"winsoft.png",
}
def logo_uri(fn):
    mt="image/svg+xml" if fn.endswith(".svg") else "image/png"
    return "data:%s;base64,%s"%(mt, b64("assets/logos/"+fn))
def mono_span(name):
    lg=LOGOS.get(name)
    if not lg:
        mono,_=ROLE_META.get(name,("&bull;","purple")); ms='font-size:11px;' if len(mono.replace("&amp;","&"))>3 else ''
        return '<span class="tl-mono" style="%s">%s</span>'%(ms,mono)
    alt=name.replace("&amp;","&").replace("'","")
    if lg.endswith(".svg") or name=="Morgan Stanley":
        extra=" ms-logo" if name=="Morgan Stanley" else ""
        return '<span class="tl-mono has-logo%s"><img src="%s" alt="%s logo" loading="lazy"></span>'%(extra,logo_uri(lg),alt)
    dk=logo_uri(lg[:-4]+"_dark.png")
    return '<span class="tl-mono has-logo"><img class="lg-lt" src="%s" alt="%s logo" loading="lazy"><img class="lg-dk" src="%s" alt="" aria-hidden="true" loading="lazy"></span>'%(logo_uri(lg),alt,dk)
def orgrole(r):
    name,loc=split_org(r['org']); locspan=' <span class="loc">{}</span>'.format(loc) if loc else ''
    mono,acc=meta(r); ms='font-size:11px;' if len(mono.replace('&amp;','&'))>3 else ''
    return ('<div class="tl-idrow">{monospan}'
            '<div class="tl-idtext"><h3 class="tl-org-name">{n}</h3>'
            '<p class="tl-roleline"><span class="role">{role}</span>{loc}</p></div></div>'
           ).format(monospan=mono_span(name),n=name,role=r['role'],loc=locspan)
def home_item(r,i=0):
    f=" featured" if r['featured'] else ""; acc=['purple','rose','teal','amber'][i%4]
    d=' style="transition-delay:%.2fs"'%min(i*0.05,0.3)
    return ('<div class="tl-item reveal acc-'+acc+f+'"'+d+'><span class="tl-dot">'+pin_icon(r)+'</span><span class="tl-date">'+r['date']+'</span>'
            '<div class="tl-card"><div class="tl-head">'+bdg(r['badge'])+'</div>'+orgrole(r)+body(r)+'</div></div>')
def alt_item(r,i):
    s="left" if i%2==0 else "right"; f=" featured" if r['featured'] else ""; acc=['purple','rose','teal','amber'][i%4]
    d=' style="transition-delay:%.2fs"'%min(i*0.05,0.4)
    return ('<div class="tl2-item '+s+' reveal acc-'+acc+f+'"'+d+'><span class="tl2-dot">'+pin_icon(r)+'</span>'
            '<span class="tl2-date">'+r['date']+'</span>'
            '<div class="tl-card"><div class="tl-head">'+bdg(r['badge'])+'</div>'+orgrole(r)+body(r)+'</div></div>')
home_timeline="\n".join(home_item(r,i) for i,r in enumerate(roles[:4]))
alt_timeline ="\n".join(alt_item(r,i) for i,r in enumerate(roles))

# ---------------- PROJECTS ----------------
CAT_CLASS={"AI/ML":"cat-aiml","Product":"cat-product","Analytics":"cat-analytics","Strategy":"cat-strategy"}
projects=[
 dict(title="Strategic Corporate Strategy Marketplace Live Simulation", cats=["Strategy","Product"], date="Jun–Sep 2024", ctx="MBA", featured=True, placeholder=False,
      teaser="I ran a virtual global company across 8 quarters &mdash; and grew EPS by 210%.",
      desc="In this live, multi-round business simulation I ran a virtual global company end to end, making integrated calls across finance, production, sales, R&amp;D, and marketing as part of a 6-person executive team. Across 8 quarters I launched 5+ brands and designed 4+ brand campaigns after benchmarking 6+ competitor ads across 10+ factors, analyzing 50+ consumer insights along the way. I opened 20+ sales offices and 5 web centers (capturing 54% of sales online), steered $19M of R&amp;D investment, and pushed sales-force productivity to 98.7% &mdash; ultimately growing earnings per share by 210% within two quarters.",
      tags=["Strategy","Market Research","Cross-functional"], links={"View final deck (PDF)":"assets/strategy-simulation-deck.pdf"}),
 dict(title="Multilingual Transformation of Native Indian Languages", cats=["AI/ML"], date="Jun 2022 – Mar 2023", ctx="Engineering", featured=True, placeholder=False,
      teaser="I built speech recognition across 10+ Indian languages &mdash; 98.9% on word-error-rate.",
      desc="For my B-Tech thesis, I built a universal speech-recognition application that interprets audio across 10+ low-resource Indian languages like Hindi, Tamil, and Gujarati. Using a transformer encoder-decoder architecture, it transcribes speech for accessibility and reached 98.9% accuracy on word-error-rate &mdash; earning the highest &lsquo;O&rsquo; grade for the final-year thesis.",
      tags=["Transformers","Speech Recognition","NLP"], links={"View code on GitHub":"https://github.com/muskan132/BE-PROJECT"}),
 dict(title="User Review Analysis", cats=["AI/ML","Analytics","Product"], date="Sep 2021 – Jan 2022", ctx="Engineering", featured=True, placeholder=False,
      teaser="I turned Amazon reviews into product direction using NLP + BiLSTM.",
      desc="Using NLP and a BiLSTM model on the Amazon review dataset, I built a tool that turns customer reviews into clear product direction. It constructs feature graphs that pinpoint a product's strengths and weaknesses, forecasts demand from review signals, and presents it all through sentiment-analysis dashboards that map improvements to what users actually want.",
      tags=["Python","BiLSTM","NLP"], links={"View code on GitHub":"https://github.com/muskan132/customer-prediction"}),
 dict(title="Analyzing Consumer Behavior in Online Car Purchases", cats=["Analytics","Product"], date="Jan–Mar 2024", ctx="MBA", featured=False, placeholder=False,
      teaser="I ran a 10,000+ data-point study on what makes people buy cars online.",
      desc="I led a market-research study into how people decide when buying cars online, analyzing 10,000+ data points and 50+ customer responses. Using regression, ANOVA, factor analysis, and cluster analysis in SPSS across 22 hypotheses, I found that brand, mileage, and functionality weigh almost equally &mdash; that virtual advisors lift conversions by 23%, and that test drives stay pivotal. I turned it into a 360&deg; set of recommendations for optimizing an online car-buying platform.",
      tags=["SPSS","Market Research","Statistics"], links={"View code on GitHub":"https://github.com/muskan132/carbuy"}),
 dict(title="Hard-Hat Detection using Images", cats=["AI/ML"], date="Mar–Jun 2022", ctx="Engineering", featured=False, placeholder=False,
      teaser="I built real-time safety-helmet detection to keep construction sites safe.",
      desc="I built a real-time computer-vision system that detects whether construction workers are wearing safety helmets and alerts the site manager. To balance speed against accuracy, I built two models &mdash; one with YOLOv5 and one with SSD &mdash; and compared their trade-offs on live detection.",
      tags=["YOLOv5","SSD","Computer Vision"], links={"View code on GitHub":"https://github.com/muskan132/hard-hat-detection"}),
]
ICONS={
 "AI/ML":'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3l1.6 4.4L18 9l-4.4 1.6L12 15l-1.6-4.4L6 9z"/><path d="M18 14l.7 2L21 16.7l-2.3.7L18 20l-.7-2.3L15 16.7l2.3-.7z"/></svg>',
 "Analytics":'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><line x1="5" y1="20" x2="5" y2="12"/><line x1="12" y1="20" x2="12" y2="5"/><line x1="19" y1="20" x2="19" y2="14"/></svg>',
 "Product":'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M12 2.5 20 7v10l-8 4.5L4 17V7z"/><path d="M4 7l8 4.5L20 7"/><line x1="12" y1="11.5" x2="12" y2="21.5"/></svg>',
 "Strategy":'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="8.5"/><circle cx="12" cy="12" r="4.5"/><circle cx="12" cy="12" r="1"/></svg>',
}
CC_OF={"AI/ML":"acc-purple","Product":"acc-rose","Analytics":"acc-teal","Strategy":"acc-amber"}
PROJ_ICONS={
 "Strategic":'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M4 17l5-5 3 3 7-7"/><path d="M16 8h4v4"/></svg>',
 "Multilingual":'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5 11a7 7 0 0 0 14 0"/><line x1="12" y1="18" x2="12" y2="21"/></svg>',
 "User Review":'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M21 11.5a8.4 8.4 0 0 1-8.5 8.5 8.5 8.5 0 0 1-3.8-.9L3 21l1.9-5.7A8.4 8.4 0 0 1 4 11.5 8.5 8.5 0 0 1 12.5 3 8.4 8.4 0 0 1 21 11.5z"/></svg>',
 "Consumer Behavior":'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M5 13l1.4-4.2A2 2 0 0 1 8.3 7.4h7.4a2 2 0 0 1 1.9 1.4L19 13v4h-2"/><path d="M7 17H5v-4M5 13h14"/><circle cx="7.5" cy="17" r="1.6"/><circle cx="16.5" cy="17" r="1.6"/></svg>',
 "Hard-Hat":'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M4 16a8 8 0 0 1 16 0"/><path d="M9.5 8.5V6A1.5 1.5 0 0 1 11 4.5h2A1.5 1.5 0 0 1 14.5 6v2.5"/><line x1="3" y1="16" x2="21" y2="16"/><line x1="3" y1="19" x2="21" y2="19"/></svg>',
}
def proj_icon(title, primary):
    for k,v in PROJ_ICONS.items():
        if k in title: return v
    return ICONS.get(primary,"")
def proj_card(p, idx):
    feat=" featured" if p['featured'] else ""
    hero=" hero" if idx==1 else ""
    primary=p['cats'][0]; cc=CC_OF.get(primary,"acc-purple"); icon=proj_icon(p['title'],primary)
    cats=" ".join(p['cats'])
    catlabels="".join('<span class="proj2-cat {c}">{n}</span>'.format(c=CAT_CLASS[c],n=c) for c in p['cats'])
    chips_some="".join('<span class="chip">{}</span>'.format(t) for t in p['tags'][:3])
    chips_all="".join('<span class="chip">{}</span>'.format(t) for t in p['tags'])
    dc="{} &middot; {}".format(p['date'], p['ctx'])
    links=p.get('links') or {}
    if links:
        lbtns="".join('<a class="btn btn-secondary" href="{}" target="_blank" rel="noopener">{}</a>'.format(u,n) for n,u in links.items())
    else:
        lbtns='<span class="modal-soon">Project link coming soon</span>'
    wip='<span class="proj2-wip">In progress</span>' if p.get('placeholder') else ''
    full=('<div class="proj2-full" hidden><div class="modal-meta">{cl}<span class="modal-date">{dc}</span></div>'
          '<h3 class="modal-title">{title}</h3><p class="modal-desc"{pdd}>{desc}</p>'
          '<div class="modal-tags">{ca}</div><div class="modal-links">{lb}</div></div>'
         ).format(cl=catlabels,dc=dc,title=p['title'],desc=p['desc'],ca=chips_all,lb=lbtns,
            pdd=(' data-magic="'+p['dplain']+'"') if p.get('dplain') else '')
    delay=' style="transition-delay:%.2fs"'%min(idx*0.06,0.4)
    return ('<article class="proj2-card '+cc+feat+hero+'" data-cats="{cats}" tabindex="0" role="button"'+delay+'>'
            '<span class="proj2-num">{num}</span>'
            '<div class="proj2-icon">{icon}</div>'
            '<div class="proj2-top"><div class="proj2-cats">{cl}</div>{wip}</div>'
            '<span class="proj2-date">{dc}</span>'
            '<h3 class="proj2-title">{title}</h3><p class="proj2-teaser"{pdm}>{teaser}</p>'
            '<div class="proj2-tags">{cs}</div>'
            '<span class="proj2-more">View project <span class="arr">&rarr;</span></span>{full}'
            '</article>').format(cats=cats,num="%02d"%idx,icon=icon,cl=catlabels,wip=wip,dc=dc,
                                 title=p['title'],teaser=p['teaser'],cs=chips_some,full=full,
                                 pdm=(' data-magic="'+p['plain']+'"') if p.get('plain') else '')
PROJ_PLAIN=[
 "I ran a pretend global company in a business game for 8 rounds and more than tripled its profits.",
 "I built an app that listens to people speaking 10+ Indian languages and writes down what they said &mdash; almost always correctly.",
 "I built a tool that reads online reviews and turns them into clear tips for making a product better.",
 "I ran a big study on what actually makes people decide to buy a car online.",
 "I built a camera system that checks, live, whether construction workers are wearing their safety helmets.",
]
for _p,_t in zip(projects, PROJ_PLAIN): _p["plain"]=_t
PROJ_DPLAIN=[
 "In a hands-on business game, my team of six ran a pretend global company for eight rounds &mdash; making every big call on money, products, sales, research, and advertising. We launched products, studied rivals&rsquo; ads, opened shops and online stores, and more than tripled the company&rsquo;s profits.",
 "For my final college project, I built an app that listens to people speaking 10+ less-common Indian languages (like Hindi, Tamil, and Gujarati) and writes down what they said &mdash; so more people can use technology in their own language. It got it right almost every time, and earned the top grade.",
 "I built a tool that reads through piles of online reviews and turns them into clear, useful tips &mdash; flagging what people love and dislike, guessing how much will sell, and laying it all out in simple charts.",
 "I led a study into how people decide when buying a car online, digging into thousands of data points and lots of responses. It turns out brand, mileage, and features matter almost equally, online advisors help people decide, and test drives still count &mdash; and I turned all of it into clear advice for a car-selling site.",
 "I built a camera system that watches a construction site live and checks whether workers are wearing their safety helmets, nudging the manager if someone isn&rsquo;t. I made two versions to see which was faster and more accurate.",
]
for _p,_t in zip(projects, PROJ_DPLAIN): _p["dplain"]=_t
featured_projects=[p for p in projects if p['featured']]
featured_html="\n".join(proj_card(p,i+1) for i,p in enumerate(featured_projects))
all_html="\n".join(proj_card(p,i+1) for i,p in enumerate(projects))

# ---------------- RESEARCH PAPERS ----------------
PAPER_ICONS={
 "person":'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="8" r="4"/><path d="M4 20a8 8 0 0 1 16 0"/></svg>',
 "chart":'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><line x1="5" y1="20" x2="5" y2="12"/><line x1="12" y1="20" x2="12" y2="5"/><line x1="19" y1="20" x2="19" y2="14"/></svg>',
 "database":'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><ellipse cx="12" cy="5" rx="8" ry="3"/><path d="M4 5v6c0 1.7 3.6 3 8 3s8-1.3 8-3V5"/><path d="M4 11v6c0 1.7 3.6 3 8 3s8-1.3 8-3v-6"/></svg>',
 "briefcase":'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="7" width="18" height="13" rx="2"/><path d="M8 7V5a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2"/><line x1="3" y1="12" x2="21" y2="12"/></svg>',
}
papers=[
 dict(title="Predicting Personality from Social Media",
      full_title="A Research Attempt to Predict and Model Personalities through Users&rsquo; Social Media Details",
      venue="IEEE Xplore", year="2023", status="Published", acc="acc-purple", icon="person",
      sum="Can a handful of tweets reveal your personality? I fine-tuned a BERT language model to read someone's social posts and predict their Myers-Briggs type across all 16 categories &mdash; returning a probability for each, rather than a single label.",
      detail="Published in IEEE Xplore, where I was the first author. The study asks whether a person's Myers-Briggs personality type can be inferred purely from how they write online. I fine-tuned a pre-trained BERT (large, uncased) transformer on a labelled dataset of users' tweets, framing it as a multi-class problem across all 16 MBTI types and outputting a probability for each type rather than a single hard label. After training across a range of hyperparameter settings and judging performance by F1 score, the model reached a best F1 of 66% with 76% precision.",
      metric="76% precision", tags=["BERT","NLP","Transformers"],
      link="https://ieeexplore.ieee.org/document/10037272", linklabel="View on IEEE Xplore", link2="https://www.kaggle.com/code/muskangoyal132/inference-of-social-media-bert", linklabel2="View code on Kaggle"),
 dict(title="Air Quality &amp; the Spread of Covid-19",
      full_title="Analyzing the Correlation between AQI and the Spread of Covid Cases in India",
      venue="JUSST Journal", year="2022", status="Published", acc="acc-teal", icon="chart",
      sum="Did cleaner air track with fewer Covid cases? Across 1.5 years of data from Indian cities, I found that as lockdowns cleared the air, the virus's spread shifted alongside it &mdash; a pattern that may extend to other airborne illnesses.",
      detail="Published in the Journal of University of Shanghai for Science and Technology (JUSST). I analyzed roughly 1.5 years of Covid-19 data across multiple Indian cities &mdash; tracking cases, recoveries, and deaths &mdash; and processed each city's Air Quality Index over the same window. Aligning lockdown dates against both series surfaced a correlation of around 0.3 between air quality and viral spread, suggesting the approach could generalize to other airborne viruses.",
      metric="0.3 correlation", tags=["Python","Data Analysis"],
      link="https://doi.org/10.51201/JUSST/22/1246", linklabel="Read paper", link2="https://github.com/muskan132/covid19_analysis", linklabel2="View code on GitHub"),
 dict(title="Smarter, Fairer Job Matching",
      full_title="Job Role and Personality Prediction Using CV and Text Analysis",
      venue="IJRASET", year="2022", status="Published", acc="acc-rose", icon="briefcase",
      sum="Can hiring be faster and fairer? I built a web app that reads a candidate's CV and writing to match them to roles &mdash; cutting recruiter search time by 75%, lifting match accuracy 15%, and reducing biased shortlisting by 20%.",
      detail="Published in IJRASET. I built a two-sided web application to make hiring faster and fairer. Recruiters can post jobs, set technical screening questions, and review each applicant's results, r&eacute;sum&eacute;, a personality report drawn from their social activity, and an overall fit score; candidates can search and apply for roles, answer screening questions, and see the jobs best matched to their profile. By combining CV parsing with text analysis (NLTK / NLP), the system cut recruiter search time by about 75%, improved match accuracy by around 15%, and reduced biased shortlisting by roughly 20%.",
      metric="75% faster", tags=["MERN","Python","NLP","NLTK"],
      link="https://doi.org/10.22214/ijraset.2022.47201", linklabel="Read paper", link2="https://github.com/muskan132/IPD-2022", linklabel2="View code on GitHub"),
 dict(title="Comparing Trending Graph Databases",
      full_title="A Comparative Study of Trending Graph Databases",
      venue="Int. Journal of Information Management", year="2022", status="Published", acc="acc-amber", icon="database",
      sum="Which graph database fits which job? I compared the leading options &mdash; Neo4j, OrientDB, and AllegroGraph &mdash; through real-world case studies, with a deep dive into OrientDB.",
      detail="Published in the International Journal of Information Management (2022), co-authored with four peers. The paper compares leading graph databases &mdash; Neo4j, OrientDB, and AllegroGraph &mdash; by walking through a real-world case study for each, from film-data analysis to healthcare-record normalization and chemical-exposure knowledge graphs, with a focused deep-dive into OrientDB. The goal was to map out which database fits which kind of data problem, and why.",
      metric="", tags=["Graph DBs","OrientDB"],
      link="assets/graph-databases-paper.pdf", linklabel="Read paper (PDF)"),
]
def paper_card(p,i):
    icon=PAPER_ICONS.get(p['icon'],""); venue="{} &middot; {}".format(p['venue'],p['year'])
    chips="".join('<span class="chip">{}</span>'.format(t) for t in p['tags'])
    metric=('<span class="paper-metric">{}</span>'.format(p['metric']) if p['metric'] else '')
    if p['link']:
        lbtn='<a class="btn btn-secondary" href="{}" target="_blank" rel="noopener">{}</a>'.format(p['link'],p['linklabel'])
        if p.get('link2'):
            lbtn+='<a class="btn btn-secondary" href="{}" target="_blank" rel="noopener">{}</a>'.format(p['link2'],p['linklabel2'])
    else:
        lbtn='<span class="modal-soon">PDF coming soon</span>'
    full=('<div class="proj2-full" hidden><div class="modal-meta"><span class="modal-date">{status} &middot; {venue}</span></div>'
          '<h3 class="modal-title">{ft}</h3><p class="modal-desc"{pdd}>{detail}</p>'
          '<div class="modal-tags">{chips}</div><div class="modal-links">{lbtn}</div></div>'
         ).format(status=p['status'],venue=venue,ft=p['full_title'],detail=p['detail'],chips=chips,lbtn=lbtn,
            pdd=(' data-magic="'+p['dplain']+'"') if p.get('dplain') else '')
    delay=' style="transition-delay:%.2fs"'%min(i*0.06,0.3)
    return ('<article class="paper-card '+p['acc']+'" tabindex="0" role="button"'+delay+'>'
            '<div class="paper-top"><div class="paper-icon">'+icon+'</div><span class="paper-status">'+p['status']+'</span></div>'
            '<span class="paper-venue">'+venue+'</span><h3 class="paper-title">'+p['title']+'</h3>'
            '<p class="paper-sum"'+((' data-magic="'+p['plain']+'"') if p.get('plain') else '')+'>'+p['sum']+'</p><div class="paper-tags">'+chips+'</div>'
            '<div class="paper-foot">'+metric+'<span class="paper-more">Details <span class="arr">&rarr;</span></span></div>'
            +full+'</article>')
PAPER_PLAIN=[
 "Can a few social-media posts reveal your personality? I taught a computer to take a pretty good guess from how people write online.",
 "I looked at whether cleaner air during lockdowns lined up with fewer Covid cases &mdash; and found a connection.",
 "I built a website that reads a person&rsquo;s CV to match them to the right jobs &mdash; making hiring faster and fairer.",
 "I compared the most popular tools for storing connected information, to work out which one fits which job.",
]
for _p,_t in zip(papers, PAPER_PLAIN): _p["plain"]=_t
PAPER_DPLAIN=[
 "Published in IEEE (a big research library), with me as lead author. It grew out of a fun question: can you guess someone&rsquo;s personality just from how they write online? I taught a computer to read people&rsquo;s posts and estimate their personality type, giving the odds for each of the 16 types &mdash; and at its best, it was right about two times out of three.",
 "Published in a science journal. I lined up about a year and a half of Covid numbers across Indian cities with how clean the air was at the time. Matching those against lockdown dates, I found a link between cleaner air and how the virus spread &mdash; something that might hold for other illnesses that travel through the air too.",
 "Published in a research journal. I built a website with two sides: companies post jobs and review applicants, and job-seekers apply and see the roles that fit them best. By having the computer read people&rsquo;s CVs and writing, it cut recruiters&rsquo; search time by about three-quarters, made the matches better, and helped cut down unfair shortlisting.",
 "Published in an international research journal, with four classmates. We compared the most popular tools for storing connected information (the kind that links people, places, and things) using real examples &mdash; movie data, health records, chemical-safety maps &mdash; to show which tool suits which kind of job.",
]
for _p,_t in zip(papers, PAPER_DPLAIN): _p["dplain"]=_t
papers_html="\n".join(paper_card(p,i) for i,p in enumerate(papers))

# ---------------- ACHIEVEMENTS ----------------
AWARD_ICONS={
 "trophy":'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M8 21h8M12 17v4M7 4h10v4a5 5 0 0 1-10 0z"/><path d="M7 6H4v1a3 3 0 0 0 3 3M17 6h3v1a3 3 0 0 1-3 3"/></svg>',
 "medal":'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="14" r="6"/><path d="M8.5 8.4 6 3h4l2 3 2-3h4l-2.5 5.4"/></svg>',
 "award":'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="9" r="6"/><path d="M9 14l-2 7 5-3 5 3-2-7"/></svg>',
 "star":'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3l2.6 5.3 5.9.9-4.3 4.1 1 5.8L12 16.9 6.8 19.1l1-5.8L3.5 9.2l5.9-.9z"/></svg>',
}
stats=[
 dict(num="1st", label="ProDigi 4.0", sub="of 1500+ &middot; XLRI", desc="Placed 1st of 1500+ participants in ProDigi 4.0, a national product-management competition by XLRI Jamshedpur."),
 dict(num="2nd", label="ProdPro", sub="of 390+ &middot; FMS Delhi", desc="Came 2nd of 390+ teams in ProdPro, a national product &amp; strategy competition hosted by FMS Delhi."),
 dict(num="Top 20", label="BlinkX", sub="of 2700+ teams", desc="Ranked in the top 20 of 2700+ teams in a national corporate product-management case competition by BlinkX."),
 dict(num="1st", label="Code for Good", sub="JP Morgan hackathon", desc="Won 1st prize at JP Morgan's Code for Good national hackathon, building a web application for an NGO."),
]
awards=[
 dict(icon="award", acc="acc-purple", title="All-India board ranks", sub="23rd (ISC XII) &middot; 17th (ICSE X)",
      desc="Ranked 23rd in India &amp; abroad in the Class XII (ISC) boards, and 17th in Class X (ICSE)."),
 dict(icon="star", acc="acc-rose", title="Highest 'O' grade &mdash; B-Tech thesis", sub="multilingual speech recognition",
      desc="Earned the highest 'O' grade for my final-year thesis on multilingual speech recognition across 10+ Indian languages."),
 dict(icon="trophy", acc="acc-teal", title="1st &mdash; Code-IT", sub="DJ-Ecell hackathon",
      desc="Won the Code-IT hackathon with an app that cracks codes and finds the shortest path between nodes."),
 dict(icon="award", acc="acc-amber", title="3rd &mdash; G20 Summit Debate", sub="G20 / MEA, Govt. of India",
      desc="Took 3rd in the G20 Summit debate, organised by the G20 and India's Ministry of External Affairs at IIM Indore."),
 dict(icon="star", acc="acc-purple", title="111/120 &mdash; TOEFL", sub="30/30 reading &middot; 28/30 writing",
      desc="Scored 111 on the TOEFL &mdash; a perfect 30/30 in reading and 28/30 in writing."),
 dict(icon="award", acc="acc-rose", title="Best Delegate &mdash; MUN", sub="MPSTME Intra-MUN",
      desc="Named Best Delegate at MPSTME's Intra-MUN, with a High Commendation at the HFS Intra-MUN."),
 dict(icon="star", acc="acc-teal", title="4 Letters of Recommendation", sub="AI/ML &amp; analytics professors",
      desc="Received four letters of recommendation from professors recognising my work in AI/ML and analytics."),
 dict(icon="medal", acc="acc-amber", title="3rd &mdash; Design-a-thon", sub="design &amp; analytics &middot; IIM Indore",
      desc="Placed 3rd in Design-a-thon and Bring-IT-On, design and analytical case competitions at IIM Indore."),
]
CHEV='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M6 9l6 6 6-6"/></svg>'
def stat_tile(s):
    inner='<div class="stat-num">{n}</div><div class="stat-label">{l}</div><div class="stat-sub">{s}</div>'.format(n=s['num'],l=s['label'],s=s['sub'])
    d=s.get('desc','')
    if d:
        return '<div class="stat-tile has-desc" tabindex="0" role="button" aria-expanded="false">'+inner+'<span class="stat-chev">'+CHEV+'</span><p class="stat-desc">'+d+'</p></div>'
    return '<div class="stat-tile">'+inner+'</div>' 
stats_html="".join(stat_tile(s) for s in stats)
CHEV='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M6 9l6 6 6-6"/></svg>'
def hstat(num,lbl,desc):
    return ('<span class="hstat has-desc" tabindex="0" role="button" aria-expanded="false">'
            '<span class="hstat-top"><span class="hstat-main">'
            '<span class="hstat-num">'+num+'</span><span class="hstat-lbl">'+lbl+'</span></span>'
            '<span class="hstat-chev">'+CHEV+'</span></span>'
            '<span class="hstat-desc">'+desc+'</span></span>')
HERO_STATS=[
 ("4","published papers","Four research papers, published in Scopus-indexed journals including IEEE&nbsp;Xplore."),
 ("326","GRE &middot; of 340","Scored 326 out of 340 on the GRE &mdash; 167 Quant, 159 Verbal, 4.5 AWA."),
 ("Top 5%","Strategy &middot; Marketing &middot; Ops","Ranked in the top 5 percentile among 600+ students in Strategy, Operations, Marketing, Accounting and Costing courses at IIM&nbsp;Indore."),
 ("9.01","B.Tech CGPA","A 9.01 / 10 CGPA in B.Tech Information Technology, with a specialisation in AI &amp; Machine Learning."),
]
hstats_html="".join(hstat(*h) for h in HERO_STATS)
def award_card(a,i):
    icon=AWARD_ICONS.get(a['icon'],""); delay=' style="transition-delay:%.2fs"'%min(i*0.04,0.3)
    desc=a.get('desc','')
    if desc:
        return ('<div class="award-card has-desc '+a['acc']+'"'+delay+' tabindex="0" role="button" aria-expanded="false">'
                '<div class="award-row"><div class="award-icon">'+icon+'</div>'
                '<div class="award-id"><p class="award-title">'+a['title']+'</p><p class="award-sub">'+a['sub']+'</p></div>'
                '<span class="award-chev">'+CHEV+'</span></div>'
                '<p class="award-desc">'+desc+'</p></div>')
    return ('<div class="award-card '+a['acc']+'"'+delay+'><div class="award-row"><div class="award-icon">'+icon+'</div>'
            '<div class="award-id"><p class="award-title">'+a['title']+'</p><p class="award-sub">'+a['sub']+'</p></div></div></div>')
awards_html="\n".join(award_card(a,i) for i,a in enumerate(awards))

# ---------------- CP5: LEADERSHIP, EDUCATION, MEET, CONTACT ----------------
MEET = "data:image/webp;base64," + b64('assets/meet-cutout.webp')
ICN={
 "product":PIN_ICONS["product"],
 "research":PIN_ICONS["research"],
 "edit":'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M12 20h9"/><path d="M16.5 3.5a2.1 2.1 0 0 1 3 3L7 19l-4 1 1-4z"/></svg>',
 "megaphone":'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M3 11v2a1 1 0 0 0 1 1h2l5 4V6L6 10H4a1 1 0 0 0-1 1z"/><path d="M15 8.5a4 4 0 0 1 0 7"/></svg>',
 "cap":'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M22 10 12 5 2 10l10 5 10-5z"/><path d="M6 12v5c0 1.2 2.7 3 6 3s6-1.8 6-3v-5"/></svg>',
 "linkedin":'<svg viewBox="0 0 24 24" fill="currentColor"><path d="M4.98 3.5A2.5 2.5 0 1 0 5 8.5 2.5 2.5 0 0 0 4.98 3.5zM3 9h4v12H3zM10 9h3.8v1.7h.05a4.2 4.2 0 0 1 3.8-2.1C21 8.6 22 11 22 14.3V21h-4v-5.9c0-1.4 0-3.2-2-3.2s-2.3 1.5-2.3 3.1V21h-4z"/></svg>',
 "github":'<svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 2a10 10 0 0 0-3.16 19.49c.5.09.68-.22.68-.48v-1.7c-2.78.6-3.37-1.34-3.37-1.34-.45-1.16-1.11-1.47-1.11-1.47-.91-.62.07-.6.07-.6 1 .07 1.53 1.03 1.53 1.03.9 1.53 2.36 1.09 2.94.83.09-.65.35-1.09.63-1.34-2.22-.25-4.55-1.11-4.55-4.94 0-1.09.39-1.98 1.03-2.68-.1-.26-.45-1.27.1-2.65 0 0 .84-.27 2.75 1.02a9.5 9.5 0 0 1 5 0c1.91-1.29 2.75-1.02 2.75-1.02.55 1.38.2 2.39.1 2.65.64.7 1.03 1.59 1.03 2.68 0 3.84-2.34 4.69-4.57 4.94.36.31.68.92.68 1.85v2.74c0 .27.18.58.69.48A10 10 0 0 0 12 2z"/></svg>',
 "kaggle":'<svg viewBox="0 0 24 24" fill="currentColor"><path d="M9.4 3v12.2l5.1-5.2h2.6l-5.4 5.4 5.6 5.6h-2.7l-5.2-5.3V21H7.3V3z"/></svg>',
 "mail":'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></svg>',
}
leaders=[
 dict(org="Product Management Club (Prodlab)", inst="IIM Indore", role="Senior Member &middot; prev. Junior Member", period="Jul 2023 – Mar 2025", acc="acc-purple", icon="product",
      highlight="I launched <strong>Pocket-i</strong>, IIM Indore's campus app &mdash; now used by 800+ students every day.",
      points=["Launched Pocket-i &mdash; the campus app now used by 800+ students daily (1000+ downloads, 8+ features) &mdash; and secured an MoU plus &#8377;59K in seed funding, with follow-on rounds, to build the MVP.",
              "As a Junior Member, I shaped the product itself &mdash; building its roadmap and running the feature prioritisation behind Pocket-i.",
              "Ran national PM case competitions drawing 1200+ participants across 200+ campuses &mdash; and, earlier, 1600+ students across 12+.",
              "Curated the 7th edition of the IIM Indore PM casebook (55+ cases), after contributing to its 3rd iteration for 1000+ students.",
              "Across 4+ partner firms, lined up 10+ live product projects for the student community."]),
 dict(org="Computer Society of India", inst="DJ Sanghvi", role="Editorial Head", period="Jun 2020 – Jun 2022", acc="acc-rose", icon="edit",
      highlight="I hosted the inaugural hybrid <strong>Codeshastra</strong> and raised &#8377;3L+ in sponsorship.",
      points=["Hosted the inaugural hybrid edition of Codeshastra &mdash; a 24-hour hackathon with 250+ footfall &mdash; leading a 13+ member team.",
              "Brought in &#8377;3L+ in sponsorship from 20+ businesses.",
              "As Chief Editor of the department magazine, Protocol, I wrote two of its articles."]),
 dict(org="INIT-AI", inst="DJ Sanghvi", role="Senior Mentor", period="Jun 2022 – Jun 2023", acc="acc-teal", icon="research",
      highlight="I mentored 25+ students and taught ML to a class of 50+ juniors.",
      points=["Mentored 25+ students and taught machine-learning concepts to a class of 50+ college juniors.",
              "Through a sharper digital strategy, doubled the committee's reach and drove 50%+ YoY growth in impressions.",
              "Wrote technical blogs and learning resources to help others pick up the basics."]),
 dict(org="I5 &mdash; Media &amp; PR", inst="IIM Indore", role="Media &amp; Public Relations", period="Jul 2023 – Sep 2023", acc="acc-amber", icon="megaphone",
      highlight="I drove 15,000+ outreach across the fest's social handles.",
      points=["Ran press conferences and managed PR throughout the event.",
              "Grew the festival's social handles (Instagram, LinkedIn, Twitter) to 15,000+ outreach.",
              "Created content for print and digital media, reaching 20+ outlets regionally and nationally."]),
]
def lead_card(l,i):
    pts="".join("<li>{}</li>".format(x) for x in l['points'])
    delay=' style="transition-delay:%.2fs"'%min(i*0.06,0.3)
    return ('<article class="lead-card '+l['acc']+' reveal"'+delay+'>'
            '<div class="lead-top"><div class="lead-icon">'+ICN.get(l['icon'],'')+'</div>'
            '<div><h3 class="lead-org">'+l['org']+'</h3>'
            '<p class="lead-role"><span class="role">'+l['role']+'</span> &middot; '+l['inst']+'</p></div></div>'
            '<span class="lead-period">'+l['period']+'</span>'
            '<p class="lead-high"'+((' data-magic="'+l['plain']+'"') if l.get('plain') else '')+'>'+l['highlight']+'</p>'
            '<button class="lead-more" aria-expanded="false">More details <span class="lm-chev">&#9662;</span></button>'
            '<ul class="lead-points"'+((' data-magic="<li>'+l['dplain']+'</li>"') if l.get('dplain') else '')+'>'+pts+'</ul></article>')
LEAD_PLAIN=[
 "I launched <strong>Pocket-i</strong>, IIM Indore&rsquo;s campus app &mdash; and 800+ students now use it every single day.",
 "I ran the very first <strong>Codeshastra</strong> and raised over &#8377;3 lakh from sponsors to make it happen.",
 "I guided 25+ students one-on-one and taught a class of 50+ juniors how computers can learn.",
 "I grew the festival&rsquo;s social media to reach over 15,000 people.",
]
for _l,_t in zip(leaders, LEAD_PLAIN): _l["plain"]=_t
LEAD_DPLAIN=[
 "I launched Pocket-i, the campus app now used by 800+ students daily, and raised the money to build it. Early on, as a junior member, I planned what it should do; later I ran big national product contests for thousands of students, put together the club&rsquo;s case-study books, and lined up 10+ real projects with partner companies.",
 "I ran the college&rsquo;s first-ever Codeshastra &mdash; a 24-hour hackathon with 250+ people &mdash; alongside a team of 13, and raised over &#8377;3 lakh from 20+ sponsors. I was also chief editor of the department&rsquo;s magazine and wrote two articles for it.",
 "I guided 25+ students and taught a class of 50+ juniors the basics of how computers learn &mdash; and along the way doubled the group&rsquo;s online following and wrote guides to help others pick it up.",
 "I handled press and PR for the festival &mdash; running press conferences, posting across Instagram, LinkedIn, and Twitter to reach 15,000+ people, and making content that got picked up by 20+ outlets.",
]
for _l,_t in zip(leaders, LEAD_DPLAIN): _l["dplain"]=_t
leaders_html="\n".join(lead_card(l,i) for i,l in enumerate(leaders))

edu=[
 dict(deg="MBA", inst="Indian Institute of Management, Indore", year="2025", note="Product &middot; Strategy &middot; Analytics &middot; Marketing"),
 dict(deg="B.Tech, Information Technology", inst="Dwarkadas J. Sanghvi College of Engineering", year="2023", note="CGPA 9.01 / 10 &middot; specialised in AI &amp; Machine Learning"),
 dict(deg="Class XII (ISC)", inst="Hiranandani Foundation School", year="2019", note="92.80% &middot; perfect 100 in Computer Science"),
 dict(deg="Class X (ICSE)", inst="Hiranandani Foundation School", year="2017", note="95.17% &middot; perfect 100 in Computer Science"),
]
EDU_LOGOS={"Indian Institute of Management, Indore":"iim.png","Dwarkadas J. Sanghvi College of Engineering":"djs.png","Hiranandani Foundation School":"hfs.png"}
def edu_cap(e):
    lg=EDU_LOGOS.get(e['inst'])
    if not lg: return '<div class="edu-cap">'+ICN["cap"]+'</div>'
    dk=logo_uri(lg[:-4]+"_dark.png")
    return '<div class="edu-cap has-logo"><img class="lg-lt" src="%s" alt="%s logo" loading="lazy"><img class="lg-dk" src="%s" alt="" aria-hidden="true" loading="lazy"></div>'%(logo_uri(lg),e['inst'],dk)
def edu_row(e,i):
    delay=' style="transition-delay:%.2fs"'%min(i*0.05,0.25)
    return ('<div class="edu-row reveal"'+delay+'>'+edu_cap(e)+
            '<div class="edu-main"><p class="edu-deg">'+e['deg']+'</p><p class="edu-inst">'+e['inst']+'</p></div>'
            '<div class="edu-meta"><span class="edu-year">'+e['year']+'</span><span class="edu-note">'+e['note']+'</span></div></div>')
edu_html="\n".join(edu_row(e,i) for i,e in enumerate(edu))

interests=["Traveling","Playing badminton","Gaming","Reading","Dancing","Crocheting"]
interests_html="".join('<span class="interest">{}</span>'.format(x) for x in interests)

SOCIALS=[
 ("LinkedIn","https://www.linkedin.com/in/muskan-goyal-981b71207","linkedin"),
 ("GitHub","https://github.com/muskan132","github"),
 ("Kaggle","https://www.kaggle.com/muskangoyal132","kaggle"),
 ("Email","mailto:muskangoyal4000@gmail.com","mail"),
]
def social_links(big=False):
    cls="social-link big" if big else "social-link"
    out=""
    for label,url,ic in SOCIALS:
        lab='<span>'+label+'</span>' if big else ''
        out+='<a class="'+cls+'" href="'+url+'" target="_blank" rel="noopener" aria-label="'+label+'">'+ICN[ic]+lab+'</a>'
    return out
contact_socials=social_links(big=True)
footer_socials=social_links(big=False)

MODAL=('<div class="modal-overlay" id="projModal" aria-hidden="true"><div class="modal-panel" role="dialog" aria-modal="true">'
       '<button class="modal-close" id="modalClose" aria-label="Close">&times;</button><div class="modal-body" id="modalBody"></div></div></div>')

CSS=open('styles_src.css').read()
NAVJS=open('nav_src.js').read()
def nav(prefix):
    L=lambda h,t: '<a href="{}{}">{}</a>'.format(prefix,h,t)
    return ('<nav class="nav" id="nav"><div class="nav-inner">'
            '<a class="brand" href="index.html">Muskan Goyal<span class="dot">.</span></a>'
            '<div class="nav-links">'+L("#experience","Experience")+L("#projects","Projects")+L("#research","Research")
            +L("#achievements","Achievements")+L("#leadership","Education")+L("#contact","Contact")+
            '</div><div class="nav-actions">'
            '<button class="icon-btn has-tip" id="magicBtn" aria-label="Turn on plain-language mode" aria-pressed="false" data-tip="Too much jargon? Turn the magic on &#10024;"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="m21.64 3.64-1.28-1.28a1.21 1.21 0 0 0-1.72 0L2.36 18.64a1.21 1.21 0 0 0 0 1.72l1.28 1.28a1.2 1.2 0 0 0 1.72 0L21.64 5.36a1.2 1.2 0 0 0 0-1.72Z"/><path d="m14 7 3 3"/><path d="M5 6v4"/><path d="M19 14v4"/><path d="M10 2v2"/><path d="M7 8H3"/><path d="M21 16h-4"/><path d="M11 3H9"/></svg></button>'
            '<button class="icon-btn" id="themeToggle" aria-label="Toggle theme"></button>'
            '<a class="nav-resume" href="assets/Muskan-Goyal-Resume.pdf" target="_blank" rel="noopener">Resume</a>'
            '<button class="icon-btn hamburger" id="hamburger" aria-label="Open menu" aria-expanded="false"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M3 6h18M3 12h18M3 18h18"/></svg></button>'
            '</div></div><div class="mobile-menu" id="mobileMenu">'
            +L("#experience","Experience")+L("#projects","Projects")+L("#research","Research")
            +L("#achievements","Achievements")+L("#leadership","Education")+L("#contact","Contact")
            +'<a href="assets/Muskan-Goyal-Resume.pdf" target="_blank" rel="noopener" style="color:var(--accent);">Resume &darr;</a></div></nav>')
SITE_URL="https://muskan-goyal.netlify.app"
DESC="The personal portfolio of Muskan Goyal — AI Product Manager and engineer-turned-PM. Muskan Goyal blends AI/ML, analytics, and an IIM Indore MBA across the full product lifecycle, from strategy to launch."
HEAD='''<!DOCTYPE html><html lang="en" data-theme="light"><head>
<meta charset="UTF-8"/>
<meta name="viewport" content="width=device-width, initial-scale=1.0"/>
<title>__TITLE__</title>
<meta name="description" content="__DESC__"/>
<meta name="keywords" content="Muskan Goyal, Muskan Goyal portfolio, Muskan Goyal product manager, AI Product Manager, Product Manager, AI/ML, machine learning, IIM Indore, DJ Sanghvi, product management portfolio, Mumbai product manager"/>
<meta name="author" content="Muskan Goyal"/>
<meta name="robots" content="index, follow"/>
<meta name="theme-color" content="#F7F2EB" media="(prefers-color-scheme: light)"/>
<meta name="theme-color" content="#18101F" media="(prefers-color-scheme: dark)"/>
<link rel="canonical" href="__CANON__"/>
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml"/>
<link rel="apple-touch-icon" href="assets/favicon.svg"/>
<meta property="og:type" content="website"/>
<meta property="og:site_name" content="Muskan Goyal"/>
<meta property="og:title" content="__TITLE__"/>
<meta property="og:description" content="__DESC__"/>
<meta property="og:url" content="__CANON__"/>
<meta property="og:image" content="__SITEURL__/assets/og-image.png"/>
<meta name="twitter:card" content="summary_large_image"/>
<meta name="twitter:title" content="__TITLE__"/>
<meta name="twitter:description" content="__DESC__"/>
<meta name="twitter:image" content="__SITEURL__/assets/og-image.png"/>
<link rel="preconnect" href="https://fonts.googleapis.com"/><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin/>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,400;0,9..144,500;0,9..144,600;1,9..144,400&family=Inter:wght@400;500&family=Space+Mono&family=Fredoka:wght@500;600&display=swap" rel="stylesheet"/>
<script type="application/ld+json">{"@context":"https://schema.org","@graph":[{"@type":"Person","@id":"__SITEURL__/#person","name":"Muskan Goyal","alternateName":"Muskan","jobTitle":"AI Product Manager","description":"AI Product Manager and engineer-turned-PM based in Mumbai, India, working across the full product lifecycle from strategy to launch.","url":"__SITEURL__","image":"__SITEURL__/assets/og-image.png","email":"mailto:muskangoyal4000@gmail.com","address":{"@type":"PostalAddress","addressLocality":"Mumbai","addressRegion":"Maharashtra","addressCountry":"IN"},"worksFor":{"@type":"Organization","name":"Jio Financial Services"},"alumniOf":[{"@type":"CollegeOrUniversity","name":"Indian Institute of Management Indore"},{"@type":"CollegeOrUniversity","name":"Dwarkadas J. Sanghvi College of Engineering"}],"knowsAbout":["Product Management","Artificial Intelligence","Machine Learning","Data Analytics","Natural Language Processing","Go-to-Market Strategy","Generative AI"],"sameAs":["https://www.linkedin.com/in/muskan-goyal-981b71207","https://github.com/muskan132","https://www.kaggle.com/muskangoyal132"]},{"@type":"WebSite","@id":"__SITEURL__/#website","url":"__SITEURL__","name":"Muskan Goyal — Portfolio","description":"The personal portfolio of Muskan Goyal, AI Product Manager.","inLanguage":"en","publisher":{"@id":"__SITEURL__/#person"}},{"@type":"ProfilePage","@id":"__SITEURL__/#profilepage","url":"__SITEURL__","name":"Muskan Goyal — AI Product Manager","about":{"@id":"__SITEURL__/#person"},"isPartOf":{"@id":"__SITEURL__/#website"}}]}</script>
<style>__CSS__</style></head>'''

FLOATUI=('<div class="magic-stars" aria-hidden="true"></div>'
         '<button class="float-wand" id="floatWand" aria-label="Magic wand — transform the section titles" aria-pressed="false" title="Pick up the wand, then tap a glowing title">'+r'''<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="m21.64 3.64-1.28-1.28a1.21 1.21 0 0 0-1.72 0L2.36 18.64a1.21 1.21 0 0 0 0 1.72l1.28 1.28a1.2 1.2 0 0 0 1.72 0L21.64 5.36a1.2 1.2 0 0 0 0-1.72Z"/><path d="m14 7 3 3"/><path d="M5 6v4"/><path d="M19 14v4"/><path d="M10 2v2"/><path d="M7 8H3"/><path d="M21 16h-4"/><path d="M11 3H9"/></svg>'''+'</button>'
'<span class="fw-hint" id="fwHint">Now tap a glowing title &#10024;</span>'
'<div class="magic-bar" id="magicBar" role="status"><span class="mb-ico">'+r'''<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="m21.64 3.64-1.28-1.28a1.21 1.21 0 0 0-1.72 0L2.36 18.64a1.21 1.21 0 0 0 0 1.72l1.28 1.28a1.2 1.2 0 0 0 1.72 0L21.64 5.36a1.2 1.2 0 0 0 0-1.72Z"/><path d="m14 7 3 3"/><path d="M5 6v4"/><path d="M19 14v4"/><path d="M10 2v2"/><path d="M7 8H3"/><path d="M21 16h-4"/><path d="M11 3H9"/></svg>'''+'</span>'
'<span class="mb-txt">Magic mode &mdash; plain words, a little wonder.</span>'
'<button class="mb-off" id="magicOff">Turn it off</button></div>')

index_html = HEAD.replace('__TITLE__','Muskan Goyal — AI Product Manager').replace('__DESC__',DESC).replace('__CANON__',SITE_URL+'/').replace('__SITEURL__',SITE_URL).replace('__CSS__',CSS) + '<body>' + nav("") + '''
<main id="top">
  <section class="hero sec-cream"><div class="wrap"><div class="hero-grid">
    <div class="hero-text">
      <div class="tagline-rotator"><span class="eyebrow" id="rotator">AI Product Manager</span></div>
      <h1 class="display magicable">Muskan Goyal</h1>
      <p class="lead" data-magic="<strong style='color:var(--ink);font-weight:600;'>I take an idea from &lsquo;should we even build this?&rsquo; all the way to &lsquo;it&rsquo;s live.&rsquo;</strong><br>I handle the techie side (coding, AI) and the business side &mdash; is it worth it, what are competitors doing, how do we launch &mdash; and I love owning the whole thing, start to finish."><strong style="color:var(--ink); font-weight:600;">From problem to launch &mdash; and everything in between.</strong><br>AI/ML and code are my tools; an MBA is my lens. I work across the whole lifecycle: cost-benefit analysis, competitor benchmarking, building, deployment, and go-to-market.</p>
      <div class="hero-cta"><a class="btn btn-primary" href="#projects">View work</a><a class="btn btn-secondary" href="assets/Muskan-Goyal-Resume.pdf" target="_blank" rel="noopener">Resume</a><a class="textlink" href="#meet">Meet me &rarr;</a></div>
      <p class="hero-stats-label">A few quick numbers</p>
      <div class="hero-stats">__HSTATS__</div>
    </div>
    <div class="hero-photo"><div class="backing"></div>
      <img class="hero-img-desktop" src="__HERO__" alt="Muskan Goyal"/>
      <img class="hero-img-mobile" src="__AV__" alt="Muskan Goyal"/>
    </div>
  </div></div></section>
  <section class="sec-cream" id="experience"><div class="wrap">
    <p class="eyebrow" style="color:var(--primary);">Experience</p>
    <h2 class="section-title magicable">A path into product</h2>
    <p class="section-intro" data-magic="I began in data and research jobs, then slowly moved into product &mdash; taking charge of more of the &lsquo;why are we building this, and how do we ship it&rsquo; at each step. Tap any role to read more.">From data and research roles into product &mdash; a steady move toward owning the whole problem. Tap any role for the deeper story.</p>
    <div class="timeline tl-track"><span class="tl-fill"></span>__HOME_TL__</div>
    <div class="tl-cta"><a class="btn btn-secondary" href="experience.html">View full experience &rarr;</a></div>
  </div></section>
  <section class="sec-clay" id="projects"><div class="wrap">
    <p class="eyebrow">Projects</p>
    <h2 class="section-title magicable">Work I&rsquo;m proud of</h2>
    <p class="section-intro" data-magic="A few things I&rsquo;m proud of building &mdash; across business strategy, AI, product, and data. Tap a card to see what it was and what came of it.">A few highlights across strategy, AI/ML, product, and analytics. Tap a card for details.</p>
    <div class="proj2-grid">__FEATURED_PROJECTS__</div>
    <div class="tl-cta"><a class="btn btn-secondary" href="projects.html">View all projects &rarr;</a></div>
  </div></section>
  <section class="sec-cream" id="research"><div class="wrap">
    <p class="eyebrow" style="color:var(--accent);">Research</p>
    <h2 class="section-title magicable">Published papers</h2>
    <p class="section-intro" data-magic="Four research papers I helped write and publish &mdash; about teaching computers to understand language and spot patterns in data.">Four peer-reviewed papers across AI, NLP, and data.</p>
    <div class="papers-grid">__PAPERS__</div>
  </div></section>
  <section class="sec-clay" id="achievements"><div class="wrap">
    <p class="eyebrow">Achievements</p>
    <h2 class="section-title magicable">Highlights &amp; awards</h2>
    <div class="stats-row">__STATS__</div>
    <div class="awards-grid">__AWARDS__</div>
  </div></section>
  <section class="sec-lavender" id="leadership"><div class="wrap">
    <p class="eyebrow" style="color:var(--primary);">Education &amp; Leadership</p>
    <h2 class="section-title magicable">What shaped me</h2>
    <p class="section-intro" data-magic="Where I studied, plus the clubs and teams I helped lead in college.">Where I studied &mdash; alongside the teams, products, and communities I&rsquo;ve built.</p>
    <h3 class="sub-head magicable">Education</h3>
    <div class="edu-list">__EDU__</div>
    <h3 class="sub-head magicable" style="margin-top:48px;">Leadership</h3>
    <div class="lead-grid">__LEADERS__</div>
  </div></section>
  <section class="sec-clay" id="meet"><div class="wrap"><div class="meet-grid">
    <div class="meet-photo-wrap"><div class="meet-backing"></div><img class="meet-photo" src="__MEET__" alt="Muskan Goyal"/></div>
    <div class="meet-text">
      <p class="eyebrow" style="color:var(--accent);">Meet me</p>
      <h2 class="section-title magicable">The human behind the work</h2>
      <p class="meet-bio" data-magic="I&rsquo;m Muskan. I started out writing code and building AI models &mdash; and even published some research &mdash; but I kept asking the bigger question: <em>why</em> are we building this in the first place? That question took me from engineering school to business school (IIM Indore), with stops at IIT-Bombay, Morgan Stanley, and JP Morgan, and into product management at Jio. Along the way I built an app that hundreds of students use and won a few national product contests. What I love most is taking a problem and seeing it all the way through &mdash; from the first idea to launch day.">I'm Muskan. I started out writing code and training machine-learning models &mdash; and even published a few research papers along the way &mdash; but I kept gravitating toward the bigger question of <em>why</em> we build what we build. That pull took me from engineering at DJ Sanghvi to an MBA at IIM Indore, with stops at IIT-Bombay, Morgan Stanley, and JP Morgan (where my team won Code for Good), and into product management at Jio. Somewhere in there I shipped a campus app used by hundreds of students and won a handful of national product competitions. What I love most is owning a problem end-to-end &mdash; from the first strategy call to the launch and the story we tell about it.</p>
      <p class="meet-sub">Off the clock, you'll usually find me&hellip;</p>
      <div class="interests">__INTERESTS__</div>
      <div class="meet-cta"><a class="btn btn-primary" href="#contact">Get in touch</a><a class="btn btn-secondary" href="assets/Muskan-Goyal-Resume.pdf" target="_blank" rel="noopener">Resume</a></div>
    </div>
  </div></div></section>
  <section class="sec-contact" id="contact"><div class="wrap"><div class="contact-grid">
    <div class="contact-left">
      <p class="eyebrow" style="color:var(--c-accent-light);">Let's work together</p>
      <h2 class="contact-title magicable">Have a problem worth solving?</h2>
      <p class="contact-lead" data-magic="A job, a project together, or just a chat about AI and product &mdash; I&rsquo;d love to hear from you.">Whether it's a product role, a collaboration, or just a conversation about AI and product &mdash; I'd love to hear from you.</p>
      <div class="contact-socials">__CONTACT_SOCIALS__</div>
    </div>
    <form class="cform" name="contact" method="POST" data-netlify="true" netlify-honeypot="bot-field" action="/thank-you.html">
      <input type="hidden" name="form-name" value="contact"/>
      <p class="cf-hp"><label>Leave blank: <input name="bot-field"/></label></p>
      <div class="cf-row"><input type="text" name="name" placeholder="Your name" required/></div>
      <div class="cf-row"><input type="email" name="email" placeholder="Your email" required/></div>
      <div class="cf-row"><textarea name="message" rows="4" placeholder="Your message" required></textarea></div>
      <button type="submit" class="btn cf-btn">Send message</button>
      <p class="cf-status" id="cfStatus" role="status" aria-live="polite"></p>
    </form>
  </div></div></section>
</main>
<footer class="footer"><div class="wrap footer-inner">
  <div class="footer-brand"><span class="brand">Muskan Goyal<span class="dot">.</span></span><p>AI Product Manager &middot; Mumbai</p></div>
  <div class="footer-nav"><a href="#experience">Experience</a><a href="#projects">Projects</a><a href="#research">Research</a><a href="#leadership">Education</a><a href="#meet">Meet me</a><a href="#contact">Contact</a></div>
  <div class="footer-social">__FOOTER_SOCIALS__</div>
</div><div class="wrap footer-copy">&copy; 2025 Muskan Goyal &middot; Built from scratch.</div></footer>
__MODAL__
__FLOATUI__<script>(function(){__NAVJS__})();</script></body></html>'''
index_html = (index_html.replace('__HERO__',HERO).replace('__AV__',AV).replace('__HOME_TL__',home_timeline)
              .replace('__FEATURED_PROJECTS__',featured_html).replace('__PAPERS__',papers_html)
              .replace('__STATS__',stats_html).replace('__HSTATS__',hstats_html).replace('__AWARDS__',awards_html)
              .replace('__LEADERS__',leaders_html).replace('__EDU__',edu_html)
              .replace('__MEET__',MEET).replace('__INTERESTS__',interests_html)
              .replace('__CONTACT_SOCIALS__',contact_socials).replace('__FOOTER_SOCIALS__',footer_socials)
              .replace('__MODAL__',MODAL).replace('__FLOATUI__',FLOATUI).replace('__NAVJS__',NAVJS))
open('index.html','w').write(index_html)

exp_html = HEAD.replace('__TITLE__','Experience — Muskan Goyal').replace('__DESC__','The full career journey of Muskan Goyal — from first internship to Product Manager at Jio, across Morgan Stanley, IIT Bombay and more.').replace('__CANON__',SITE_URL+'/experience.html').replace('__SITEURL__',SITE_URL).replace('__CSS__',CSS) + '<body>' + nav("index.html") + '''
<main id="top">
  <section class="page-head sec-cream"><div class="wrap">
    <a class="textlink" href="index.html" style="display:inline-block; margin-bottom:18px;">&larr; Back to home</a>
    <p class="eyebrow" style="color:var(--primary);">Experience</p>
    <h1 class="display magicable" style="font-size:clamp(34px,6vw,52px);">The full journey</h1>
    <p class="section-intro" data-magic="Every job I&rsquo;ve had so far &mdash; full-time and internships &mdash; from my very first one to what I do now. Tap any card to read more.">Every role so far &mdash; full-time and internships &mdash; from my very first project trainee role to product today. Tap any card to expand it.</p>
  </div></section>
  <section class="sec-cream" style="padding-top:8px;"><div class="wrap"><div class="tl2 tl-track"><span class="tl-fill"></span>__ALT_TL__</div></div></section>
</main>
__FLOATUI__<script>(function(){__NAVJS__})();</script></body></html>'''
exp_html = exp_html.replace('__ALT_TL__',alt_timeline).replace('__FLOATUI__',FLOATUI).replace('__NAVJS__',NAVJS)
open('experience.html','w').write(exp_html)

proj_page = HEAD.replace('__TITLE__','Projects — Muskan Goyal').replace('__DESC__','Projects by Muskan Goyal across strategy, AI/ML, product and analytics — from MBA simulations to a multilingual speech model.').replace('__CANON__',SITE_URL+'/projects.html').replace('__SITEURL__',SITE_URL).replace('__CSS__',CSS) + '<body>' + nav("index.html") + '''
<main id="top">
  <section class="page-head sec-blush"><div class="wrap">
    <a class="textlink" href="index.html" style="display:inline-block; margin-bottom:18px;">&larr; Back to home</a>
    <p class="eyebrow">Projects</p>
    <h1 class="display magicable" style="font-size:clamp(34px,6vw,52px);">Things I've built</h1>
    <p class="section-intro" data-magic="Everything I&rsquo;ve built &mdash; strategy, AI, product, and data work &mdash; from business-school simulations to working apps. Pick a topic to filter, and tap any card to learn more.">A mix of strategy, AI/ML, product, and analytics work &mdash; from MBA simulations to research models and full applications. Filter by what you're curious about, and tap any card for details.</p>
    <div class="proj-filters">
      <button class="pf active" data-filter="all">All</button>
      <button class="pf" data-filter="Strategy">Strategy</button>
      <button class="pf" data-filter="AI/ML">AI/ML</button>
      <button class="pf" data-filter="Product">Product</button>
      <button class="pf" data-filter="Analytics">Analytics</button>
    </div>
  </div></section>
  <section class="sec-blush" style="padding-top:8px;"><div class="wrap"><div class="proj2-grid">__ALL_PROJECTS__</div></div></section>
</main>
__MODAL__
__FLOATUI__<script>(function(){__NAVJS__})();</script></body></html>'''
proj_page = proj_page.replace('__ALL_PROJECTS__',all_html).replace('__MODAL__',MODAL).replace('__FLOATUI__',FLOATUI).replace('__NAVJS__',NAVJS)
open('projects.html','w').write(proj_page)
print('index',round(len(index_html)/1024,1),'| experience',round(len(exp_html)/1024,1),'| projects',round(len(proj_page)/1024,1))

# ---- CP7: generate robots.txt + sitemap.xml from SITE_URL ----
_ai=["GPTBot","ChatGPT-User","OAI-SearchBot","ClaudeBot","Claude-Web","anthropic-ai","PerplexityBot","Perplexity-User","Google-Extended","Applebot-Extended","Bingbot","Amazonbot","CCBot"]
_rb="# Muskan Goyal — portfolio\n# AI assistants & search engines welcome. Summary for LLMs: /llms.txt\nUser-agent: *\nAllow: /\n\n"
for _ua in _ai: _rb+="User-agent: %s\nAllow: /\n"%_ua
_rb+="\nSitemap: %s/sitemap.xml\n"%SITE_URL
open('robots.txt','w').write(_rb)
_pages=[('/',('1.0')),('/experience.html','0.8'),('/projects.html','0.8')]
_sm=['<?xml version="1.0" encoding="UTF-8"?>','<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for _p,_pr in _pages:
    _sm.append('  <url><loc>%s%s</loc><changefreq>monthly</changefreq><priority>%s</priority></url>'%(SITE_URL,_p,_pr))
_sm.append('</urlset>')
open('sitemap.xml','w').write("\n".join(_sm))
print("robots.txt + sitemap.xml generated for", SITE_URL)


# ============ THANK-YOU PAGE (Netlify form success) + sparkle game ============
TY_GAME_JS = '''(function(){
  var canvas=document.getElementById('game'); if(!canvas) return;
  var ctx=canvas.getContext('2d'), stage=document.getElementById('stage');
  var overlay=document.getElementById('overlay'), goBtn=document.getElementById('goBtn'), goBig=document.getElementById('goBig'), goSmall=document.getElementById('goSmall');
  var scoreEl=document.getElementById('score'), timeEl=document.getElementById('time'), bestEl=document.getElementById('best');
  var W=0,H=0,dpr=Math.min(window.devicePixelRatio||1,2);
  function resize(){ var r=stage.getBoundingClientRect(); W=r.width; H=r.height; canvas.width=W*dpr; canvas.height=H*dpr; ctx.setTransform(dpr,0,0,dpr,0,0); }
  window.addEventListener('resize',resize);
  var running=false, score=0, timeLeft=30, last=0, spawnT=0, elapsed=0;
  var sparkles=[], bursts=[], catcherX=0, catcherW=88;
  var best=0; try{ best=parseInt(localStorage.getItem('sparkleBest')||'0',10)||0; }catch(e){}
  if(bestEl) bestEl.textContent=best;
  var keyLeft=false,keyRight=false;
  function moveTo(cx){ var r=canvas.getBoundingClientRect(); catcherX=Math.max(catcherW/2, Math.min(W-catcherW/2, cx-r.left)); }
  stage.addEventListener('mousemove',function(e){ if(running) moveTo(e.clientX); });
  stage.addEventListener('touchmove',function(e){ if(running){ moveTo(e.touches[0].clientX); e.preventDefault(); } },{passive:false});
  window.addEventListener('keydown',function(e){ if(e.key==='ArrowLeft'||e.key==='a')keyLeft=true; if(e.key==='ArrowRight'||e.key==='d')keyRight=true; });
  window.addEventListener('keyup',function(e){ if(e.key==='ArrowLeft'||e.key==='a')keyLeft=false; if(e.key==='ArrowRight'||e.key==='d')keyRight=false; });
  function spawn(){ var g=Math.random()<0.14; sparkles.push({x:18+Math.random()*(W-36),y:-14,r:g?11:8,v:95+Math.random()*70+elapsed*7,gold:g,rot:Math.random()*6.28,vr:(Math.random()-0.5)*5}); }
  function star(cx,cy,r,rot,fill){ ctx.save(); ctx.translate(cx,cy); ctx.rotate(rot); ctx.beginPath(); for(var i=0;i<8;i++){ var ang=Math.PI/4*i, rad=(i%2===0)?r:r*0.42; ctx.lineTo(Math.cos(ang)*rad, Math.sin(ang)*rad);} ctx.closePath(); ctx.fillStyle=fill; ctx.shadowColor=fill; ctx.shadowBlur=12; ctx.fill(); ctx.restore(); }
  function drawCatcher(){ var y=H-20; ctx.save(); var g=ctx.createLinearGradient(catcherX-catcherW/2,0,catcherX+catcherW/2,0); g.addColorStop(0,'#5B8DEF'); g.addColorStop(.5,'#C44FE0'); g.addColorStop(1,'#ED6FA8'); ctx.strokeStyle=g; ctx.lineWidth=7; ctx.lineCap='round'; ctx.shadowColor='rgba(196,79,224,.7)'; ctx.shadowBlur=16; ctx.beginPath(); ctx.arc(catcherX,y+10,catcherW/2,Math.PI*1.12,Math.PI*-0.12); ctx.stroke(); ctx.restore(); }
  function burst(x,y,gold){ for(var i=0;i<9;i++){ var a=Math.random()*6.28, sp=70+Math.random()*100; bursts.push({x:x,y:y,vx:Math.cos(a)*sp,vy:Math.sin(a)*sp,r:3+Math.random()*3,rot:Math.random()*6,life:.5,max:.5,fill:gold?'#FFD66B':'#ffffff'}); } }
  function reset(){ score=0; timeLeft=30; sparkles=[]; bursts=[]; elapsed=0; spawnT=0; catcherX=W/2; scoreEl.textContent='0'; timeEl.textContent='30'; }
  function start(){ resize(); reset(); running=true; overlay.classList.add('hidden'); last=performance.now(); requestAnimationFrame(loop); }
  function end(){ running=false; var isBest=score>best&&score>0; if(isBest){ best=score; try{localStorage.setItem('sparkleBest',String(best));}catch(e){} if(bestEl)bestEl.textContent=best; } goBig.textContent='Time! You caught '+score+' \\u2728'; goSmall.textContent=isBest?'A new personal best! \\u2b50 Another go?':'Your best is '+best+'. Another go?'; goBtn.textContent='Play again'; overlay.classList.remove('hidden'); }
  function loop(now){ if(!running) return; var dt=Math.min((now-last)/1000,0.05); last=now; elapsed+=dt; timeLeft-=dt; if(timeLeft<=0){ timeLeft=0; timeEl.textContent='0'; ctx.clearRect(0,0,W,H); drawCatcher(); end(); return;} timeEl.textContent=Math.ceil(timeLeft);
    if(keyLeft) catcherX=Math.max(catcherW/2,catcherX-380*dt); if(keyRight) catcherX=Math.min(W-catcherW/2,catcherX+380*dt);
    spawnT-=dt; var interval=Math.max(0.30,0.82-elapsed*0.02); if(spawnT<=0){ spawn(); spawnT=interval; }
    ctx.clearRect(0,0,W,H); var cy=H-20;
    for(var i=sparkles.length-1;i>=0;i--){ var s=sparkles[i]; s.y+=s.v*dt; s.rot+=s.vr*dt;
      if(s.y>=cy-14 && s.y<=cy+16 && Math.abs(s.x-catcherX)<=catcherW/2+7){ score+=s.gold?5:1; scoreEl.textContent=score; burst(s.x,s.y,s.gold); sparkles.splice(i,1); continue; }
      if(s.y>H+22){ sparkles.splice(i,1); continue; }
      star(s.x,s.y,s.r,s.rot,s.gold?'#FFD66B':'#EAD6FF');
    }
    for(var b=bursts.length-1;b>=0;b--){ var p=bursts[b]; p.life-=dt; if(p.life<=0){bursts.splice(b,1);continue;} p.x+=p.vx*dt; p.y+=p.vy*dt; ctx.globalAlpha=Math.max(0,p.life/p.max); star(p.x,p.y,p.r,p.rot,p.fill); ctx.globalAlpha=1; }
    drawCatcher(); requestAnimationFrame(loop);
  }
  goBtn.addEventListener('click',start);
  resize();
})();'''

TY_THEME='''<script>try{var t=localStorage.getItem('theme');if(t)document.documentElement.setAttribute('data-theme',t);else if(window.matchMedia&&matchMedia('(prefers-color-scheme: dark)').matches)document.documentElement.setAttribute('data-theme','dark');}catch(e){}</script>'''

TY_BODY = TY_THEME + '''
<header class="ty-top"><div class="wrap ty-top-inner">
  <a class="brand" href="index.html">Muskan Goyal<span class="dot">.</span></a>
  <a class="textlink" href="index.html">&larr; Back home</a>
</div></header>
<main class="ty-main"><div class="wrap">
  <div class="ty-card">
    <div class="ty-check"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M20 6 9 17l-5-5"/></svg></div>
    <h1 class="ty-title">Message sent!</h1>
    <p class="ty-sub">Thanks for reaching out &mdash; your message just landed in my inbox, and I&rsquo;ll get back to you as soon as I can.</p>
  </div>
  <div class="ty-game-wrap">
    <div class="ty-game-head">
      <p class="eyebrow" style="color:var(--accent);">While you&rsquo;re here</p>
      <h2 class="ty-game-title">Catch the sparkles &#10024;</h2>
      <p class="ty-game-desc">A little game, because I love them. Steer the wand and catch the falling sparkles &mdash; gold ones are worth five. How many in 30 seconds?</p>
    </div>
    <div class="game-stage" id="stage">
      <canvas id="game"></canvas>
      <div class="game-hud"><span id="score">0</span> caught &middot; <span id="time">30</span>s</div>
      <div class="game-overlay" id="overlay"><div class="go-inner">
        <p class="go-big" id="goBig">Ready?</p>
        <p class="go-small" id="goSmall">Move your mouse or finger (or use &larr; &rarr;) to steer the wand. Catch as many sparkles as you can!</p>
        <button class="btn btn-primary" id="goBtn">Start</button>
      </div></div>
    </div>
    <p class="ty-best">Best: <span id="best">0</span></p>
  </div>
</div></main>
<script>''' + TY_GAME_JS + '''</script>'''

ty_html = (HEAD.replace('__TITLE__','Thank you — Muskan Goyal')
               .replace('__DESC__','Your message has been sent to Muskan Goyal.')
               .replace('__CANON__',SITE_URL+'/thank-you.html')
               .replace('__SITEURL__',SITE_URL)
               .replace('content="index, follow"','content="noindex, follow"')
               .replace('__CSS__',CSS) + '<body>' + TY_BODY + '</body></html>')
open('thank-you.html','w').write(ty_html)
print('thank-you.html written:', round(len(ty_html)/1024,1),'kb')

# ---- llms.txt : concise, factual summary for LLMs / AI search ----
LLMS="""# Muskan Goyal — AI Product Manager

> Muskan Goyal is an AI Product Manager based in Mumbai, India. An engineer-turned-product-manager, she combines AI/ML and software engineering with an MBA from IIM Indore, and works across the full product lifecycle: strategy, cost-benefit analysis, building, deployment, and go-to-market. This is her official personal portfolio.

## About
- Name: Muskan Goyal
- Title: AI Product Manager at Jio Financial Services (since June 2025)
- Location: Mumbai, Maharashtra, India
- Education: MBA, Indian Institute of Management Indore (2025); B.Tech in Information Technology, Dwarkadas J. Sanghvi College of Engineering (2023, CGPA 9.01/10)
- Focus: AI Product Management, Product Strategy, Machine Learning, Data Analytics, NLP, Generative AI, Go-to-Market

## Experience (selected)
- Product Manager, Jio Financial Services (2025-present): owns the monthly release across 6+ teams; shipped product pages, an AI-powered support chatbot, and a developer documentation portal.
- Associate Summer Intern, Morgan Stanley (2024): automated risk reporting in Python, cutting manual effort by ~91%.
- Research Assistant, IIT Bombay (2022-2023): cancer-nuclei segmentation using U-Net + Hover-Net (~95% accuracy).
- Earlier roles at L&T Infotech, IIFT Delhi, CACR, L&T Electrical & Automation, and Winsoft Technology.

## Projects (selected)
- Strategic Corporate Strategy Marketplace Simulation (MBA): 8-quarter business simulation; grew EPS by 210%.
- Multilingual Transformation of Native Indian Languages: transformer model across 10+ Indian languages.
- User Review Analysis: NLP + BiLSTM on Amazon reviews.

## Research
- 4 peer-reviewed papers in AI, NLP, and data, published in IEEE Xplore and other Scopus-indexed journals.

## Links
- Portfolio (home): __U__/
- Experience: __U__/experience.html
- Projects: __U__/projects.html
- LinkedIn: https://www.linkedin.com/in/muskan-goyal-981b71207
- GitHub: https://github.com/muskan132
- Kaggle: https://www.kaggle.com/muskangoyal132

## Contact
Via the contact form on the portfolio, or email muskangoyal4000@gmail.com.
""".replace("__U__",SITE_URL)
open('llms.txt','w').write(LLMS)
print("llms.txt generated")
