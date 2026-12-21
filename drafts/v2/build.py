# Builds the v2 draft pages from shared header/footer. Run: python3 build.py
import os
D=os.path.dirname(os.path.abspath(__file__)); A=os.environ.get("ASSETS","../../assets/")
THEME=os.environ.get("THEME","a"); OUT=os.environ.get("OUT",D); HOME=os.environ.get("HOME_NAME","index.html")
FONTS={"a":"family=Bricolage+Grotesque:opsz,wdth,wght@12..96,75..100,400..800&family=Plus+Jakarta+Sans:wght@400..800",
"b":"family=Big+Shoulders+Display:wght@700..900&family=Inter:wght@400..800",
"c":"family=Instrument+Serif:ital@0;1&family=Inter:wght@400..700",
"d":"family=Manrope:wght@400..800",
"e":"family=Anton&family=Barlow:wght@400;500;600;700&family=Barlow+Condensed:wght@600;700",
"m1":"family=Fraunces:opsz,wght@9..144,400..700&family=DM+Sans:opsz,wght@9..40,400..700",
"m2":"family=Inter:opsz,wght@14..32,400..700&family=Inter+Tight:wght@500..700",
"m3":"family=Archivo:wdth,wght@62..125,400..900&family=Inter:opsz,wght@14..32,400..700",
"m4":"family=Fraunces:opsz,wght@9..144,400..700&family=DM+Sans:opsz,wght@9..40,400..700",
"m5":"family=Fraunces:opsz,wght@9..144,400..700&family=DM+Sans:opsz,wght@9..40,400..700",
"m6":"family=Fraunces:opsz,wght@9..144,400..700&family=DM+Sans:opsz,wght@9..40,400..700",
"m9":"family=Fraunces:opsz,wght@9..144,400..700&family=DM+Sans:opsz,wght@9..40,400..700",
"m8":"family=Fraunces:opsz,wght@9..144,400..700&family=DM+Sans:opsz,wght@9..40,400..700",
"m7":"family=Fraunces:opsz,wght@9..144,400..700&family=DM+Sans:opsz,wght@9..40,400..700",
"f":"family=Fraunces:opsz,wght,SOFT@9..144,400..800,100&family=DM+Sans:opsz,wght@9..40,400..700"}
CSS=os.environ.get("CSSDIR","")
LIVE=os.environ.get("LIVE")=="1"
BEACON="<!-- Cloudflare Web Analytics --><script type='module' src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{\"token\": \"a49367b64d8b47aeb90f3d710503b3de\"}'></script><!-- End Cloudflare Web Analytics -->"
DESC={"index.html":"The Second Serve collects used tennis balls from facilities in Southwest Michigan for free and ships them to RecycleBalls to be recycled.",
"about.html":"Why The Second Serve exists and how we keep tennis balls out of landfills in Southwest Michigan.",
"donate.html":"Donate to The Second Serve to keep tennis ball collection free for facilities in Southwest Michigan.",
"founders.html":"The two Portage Central students who founded The Second Serve.",
"our-work.html":"Photos from The Second Serve pickups and shipments, plus our shipping records.",
"partner.html":"Start a free tennis ball pickup program or get a collection bin at your facility in Michigan.",
"proof.html":"Shipping labels and RecycleBalls receipts for every box The Second Serve has sent.",
"sponsors.html":"Sponsor The Second Serve to cover shipping costs so tennis facilities can recycle balls for free."}
LTITLE={"index.html":"The Second Serve | Tennis Ball Recycling in Southwest Michigan","partner.html":"Partner with us | The Second Serve","proof.html":"Labels and receipts | The Second Serve"}
def HEAD(f,t):
    if not LIVE: return f"<title>{t} | The Second Serve (draft v2)</title>"
    csp="default-src 'self'; img-src 'self' data:; style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; font-src https://fonts.gstatic.com; script-src 'self' https://static.cloudflareinsights.com; connect-src 'self' https://cloudflareinsights.com; base-uri 'self'; form-action 'self' https://hcb.hackclub.com"
    return (f'<title>{LTITLE.get(f,t+" | The Second Serve")}</title>\n<meta name="description" content="{DESC[f]}">\n<meta name="theme-color" content="#1E382B">\n<meta name="referrer" content="strict-origin-when-cross-origin">\n'
      f'<meta http-equiv="Content-Security-Policy" content="{csp}">\n<link rel="icon" href="favicon.ico" sizes="any"><link rel="icon" type="image/svg+xml" href="assets/favicon.svg"><link rel="icon" type="image/png" sizes="32x32" href="assets/favicon-32.png"><link rel="apple-touch-icon" href="assets/apple-touch-icon.png">')
ARW='<span class="arrow" aria-hidden="true"><svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 8h10M9 4l4 4-4 4"/></svg></span>'
BRAND=f'The Sec<img src="{A}ball.svg" alt="" width="19" height="19">nd Serve'
NAV=[("about.html","About"),("index.html#how","How it works"),("our-work.html","Our work"),("founders.html","Founders"),("sponsors.html","Sponsors")]
def page(fname,title,body,cur=None):
    JS=os.environ.get("JSDIR",CSS)
    SCRIPT=(f'<script src="{JS}prog.js"></script>' if THEME in ("m7","m8","m9") else "")+f'<script src="{JS}fx.js"></script>'
    if LIVE: SCRIPT+=BEACON
    if THEME in ("m7","m8","m9") and '<ol class="steps">' in body:
        import re as _re
        prog=f'''<div class="how-grid">
 <div class="how-media" aria-hidden="true"><div class="how-frame">
  <img src="{A}bin-front.jpg" alt="" class="is-active" data-step-img="0" style="object-position:center 70%">
  <img src="{A}packing.jpg" alt="" data-step-img="1">
  <img src="{A}boxes.jpg" alt="" data-step-img="2">
 </div></div>
 <div class="steps-wrap"><span class="rail" aria-hidden="true"><span class="fill" data-fill></span></span>
 <ol class="psteps">
  <li class="pstep is-active" data-step="0"><span class="pnum">Step 1</span><h3>Collect</h3><p>Players drop dead balls in our bins, or we pick them up from the club for free.</p><img class="pstep-photo" src="{A}bin-front.jpg" alt="A Second Serve bin on the court"></li>
  <li class="pstep" data-step="1"><span class="pnum">Step 2</span><h3>Pack &amp; ship</h3><p>We count every ball, pack 250 to a box and ship it to RecycleBalls by UPS.</p><img class="pstep-photo" src="{A}packing.jpg" alt="Packing a box of 250 balls"></li>
  <li class="pstep" data-step="2"><span class="pnum">Step 3</span><h3>Recycle</h3><p>The felt comes off and the rubber is ground into playgrounds, horse arena footing and new courts.</p><img class="pstep-photo" src="{A}boxes.jpg" alt="Boxes of collected balls"></li>
 </ol></div>
</div>'''
        body=_re.sub(r'<ol class="steps">.*?</ol>',lambda m:prog,body,flags=_re.S)
        stats='''<dl class="hero-stats"><div><dt>Balls recycled</dt><dd>1,150</dd></div><div><dt>Partner sites</dt><dd>4</dd></div><div><dt>Money raised</dt><dd>$380</dd></div></dl>'''
        body=body.replace('<div class="strip-wrap">',stats+'<div class="strip-wrap">',1)
    if THEME=="m9" and '<section class="hero wrap">' in body:
        import re as _re
        h9=f'''<section class="hero wrap h9">
 <div class="h9-copy">
  <span class="kicker"><span class="dot"></span>Free tennis ball recycling in Michigan</span>
  <h1 class="display h-xl">Every ball gets a <span class="hl">second serve.</span></h1>
  <p class="lede">We collect used balls from courts and clubs for free, and ship every one to be recycled.</p>
  <div class="acts"><a class="btn btn-dark" href="partner.html">Partner your facility {ARW}</a><a class="btn btn-line" href="donate.html">Donate</a></div>
  <div class="h9-partners" data-ground><span>Bins at</span><ul><li>Maple YMCA</li><li>Portage YMCA</li><li>Portage Central HS</li><li>Kalamazoo Country Club</li></ul></div>
 </div>
 <div class="h9-media">
  <figure class="h9-photo"><img src="{A}hero-1400.jpg" alt="Founders Aayush and Ryan with two boxes of collected tennis balls"></figure>
  <figure class="h9-inset"><img src="{A}packing.jpg" alt="Packing a box of 250 balls"><figcaption>250 balls a box</figcaption></figure>
  <dl class="hero-stats h9-stats"><div class="s1"><dt>Balls recycled</dt><dd>1,150</dd></div><div class="s2"><dt>Partner sites</dt><dd>4</dd></div><div class="s3"><dt>Money raised</dt><dd>$380</dd></div></dl>
 </div>
</section>'''
        body=_re.sub(r'<section class="hero wrap">.*?</section>',lambda m:h9,body,count=1,flags=_re.S)
    HV=os.environ.get("HV","")
    if THEME=="m9" and HV and '<section class="hero wrap' in body:
        import re as _re
        P='<div class="hv-partners"><span>Bins at</span><ul><li>Maple YMCA</li><li>Portage YMCA</li><li>Portage Central HS</li><li>Kalamazoo Country Club</li></ul></div>'
        BTN=f'<div class="acts"><a class="btn btn-dark" href="partner.html">Partner your facility {ARW}</a><a class="btn btn-line" href="donate.html">Donate</a></div>'
        H1='<h1 class="display h-xl">Every ball gets a <span class="hl">second serve.</span></h1>'
        if HV=="a":
            hv=f'''<section class="hero wrap hv hv-a"><div class="hva-top"><span class="kicker"><span class="dot"></span>Free tennis ball recycling in Michigan</span>{H1}</div>
 <div class="hva-big" data-ground><dl class="hero-stats"><div class="s1"><dt>balls recycled so far</dt><dd>1,150</dd></div><div><dt>partner sites</dt><dd>4</dd></div><div><dt>raised</dt><dd>$380</dd></div></dl>
 <div class="hva-side"><p class="lede">We collect used balls from courts and clubs for free, and ship every one to be recycled.</p>{BTN}</div></div>
 <div class="hva-row"><figure><img src="{A}hero-1400.jpg" alt="Founders Aayush and Ryan with boxes of balls"></figure><figure><img src="{A}packing.jpg" alt="Packing a box of 250 balls"></figure><figure><img src="{A}boxes.jpg" alt="Boxes of collected balls"></figure></div></section>'''
        elif HV=="b":
            hv=f'''<section class="hero hv hv-b"><div class="hvb-panel"><span class="kicker"><span class="dot"></span>Free tennis ball recycling in Michigan</span>{H1}<p class="lede">We collect used balls from courts and clubs for free, and ship every one to be recycled.</p>{BTN}
 <dl class="hero-stats" data-ground><div><dt>Balls recycled</dt><dd>1,150</dd></div><div><dt>Partner sites</dt><dd>4</dd></div><div><dt>Raised</dt><dd>$380</dd></div></dl></div>
 <figure class="hvb-photo"><img src="{A}hero-1400.jpg" alt="Founders Aayush and Ryan with boxes of balls"><figcaption>Founders Aayush &amp; Ryan, pickup day</figcaption></figure></section>'''
        elif HV=="e":
            hv=f'''<section class="hero wrap hv hv-e"><figure class="hve-bg" aria-hidden="true"><img src="{A}bin-front.jpg" alt=""></figure>
 <div class="hve-copy"><span class="kicker"><span class="dot"></span>Free tennis ball recycling in Michigan</span>{H1}<p class="lede">We collect used balls from courts and clubs for free, and ship every one to be recycled.</p>{BTN}</div>
 <dl class="hero-stats" data-ground><div class="s1"><dd>1,150</dd><dt>balls recycled so far</dt></div><div class="s2"><dd>4</dd><dt>partner sites</dt></div><div class="s3"><dd>$380</dd><dt>raised</dt></div></dl></section>'''
        elif HV=="d":
            hv=f'''<section class="hero wrap hv hv-d"><div class="hvd-copy"><span class="kicker"><span class="dot"></span>Free tennis ball recycling in Michigan</span>{H1}<p class="lede">We collect used balls from courts and clubs for free, and ship every one to be recycled.</p>{BTN}<div data-ground class="hvd-ground"></div></div>
 <figure class="hvd-photo"><img src="{A}bin-court.jpg" alt="A Second Serve collection bin next to the net on an indoor court">
 <dl class="hero-stats"><div class="s1"><dd>1,150</dd><dt>balls recycled so far</dt></div><div class="s2"><dd>4</dd><dt>partner sites</dt></div><div class="s3"><dd>$380</dd><dt>raised</dt></div></dl>
 <figcaption>Our bin at the net</figcaption></figure></section>'''
        else:
            hv=f'''<section class="hero wrap hv hv-c"><div class="hvc-top"><span class="kicker"><span class="dot"></span>Free tennis ball recycling in Michigan</span>{H1}<p class="lede">We collect used balls from courts and clubs for free, and ship every one to be recycled.</p>{BTN}</div>
 <div class="hvc-card" data-ground><figure><img src="{A}hero-1400.jpg" alt="Founders Aayush and Ryan with boxes of balls"></figure>
 <dl class="hero-stats"><div><dt>Balls recycled</dt><dd>1,150</dd></div><div><dt>Partner sites</dt><dd>4</dd></div><div><dt>Raised</dt><dd>$380</dd></div></dl></div>{P}</section>'''
        body=_re.sub(r'<section class="hero wrap.*?</section>',lambda m:hv,body,count=1,flags=_re.S)
    if THEME=="m8":
        body=body.replace('<section class="hero wrap">',f'<section class="hero wrap"><figure class="hero-bg" aria-hidden="true"><img src="{A}hero-1400.jpg" alt=""></figure>',1)
        body=body.replace('<section class="sec wrap problem" aria-labelledby="pb">',f'<section class="sec wrap problem" aria-labelledby="pb"><figure class="pb-bg" aria-hidden="true"><img src="{A}Balls2.jpg" alt=""></figure>',1)
        reel="".join(f'<img src="{A}{f}" alt="" loading="lazy">' for f in ["hero-1400.jpg","bin-court.jpg","Balls1.jpg","packing.jpg","boxes.jpg","Balls2.jpg"])
        body=body.replace('<section class="sec wrap" aria-labelledby="q-t"',f'<section class="reel" aria-label="Photos from our pickups"><div class="reel-track">{reel}{reel}</div></section>\n<section class="sec wrap" aria-labelledby="q-t"',1)
    if THEME.startswith("m"):
        CSSLINKS=f'<link rel="stylesheet" href="{CSS}modern.css">'+(f'<link rel="stylesheet" href="{CSS}tone-1.css">' if THEME in ("m4","m5","m6","m7","m8","m9") else "")+(f'<link rel="stylesheet" href="{CSS}tone-5.css">' if THEME in ("m7","m8","m9") else "")+(f'<link rel="stylesheet" href="{CSS}tone-7.css">' if THEME in ("m8","m9") else "")+f'<link rel="stylesheet" href="{CSS}tone-{THEME[1]}.css">'+(f'<link rel="stylesheet" href="{CSS}hero-{os.environ["HV"]}.css">' if os.environ.get("HV") else "")
        body=body.replace(f'sec<img class="ballo" src="{A}ball.svg" alt="o">nd','second').replace('balls<br>recycled','balls recycled')
    else:
        CSSLINKS=f'<link rel="stylesheet" href="{CSS}v2.css">'+("" if THEME=="a" else f'<link rel="stylesheet" href="{CSS}theme-{THEME}.css">')
    nav="".join(f'<a href="{h}"{" aria-current=\"page\"" if h==cur else ""}>{t}</a>' for h,t in NAV)
    return f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1">
{HEAD(fname,title)}
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?{FONTS[THEME]}&display=swap">
{CSSLINKS}</head><body>
<a class="skip" href="#main">Skip to content</a>
<div class="hdr-band"><header class="wrap hdr">
 <a class="brand" href="index.html" aria-label="The Second Serve home">{BRAND}</a>
 <nav class="nav" aria-label="Primary">{nav}</nav>
 <div class="hdr-acts"><a class="btn btn-line btn-sm" href="donate.html">Donate</a><a class="btn btn-dark btn-sm" href="partner.html">Partner with us</a><button class="menu" type="button" aria-label="Open menu" aria-expanded="false"><i></i><i></i></button></div>
</header></div>
<main id="main">
{body}
</main>
<footer class="foot on-dark"><div class="wrap">
 <div class="foot-grid">
  <div><a class="brand" href="index.html">{BRAND}</a><p>Free tennis ball recycling in Southwest Michigan. Recycling partner: <a style="display:inline;color:var(--ball)" href="https://www.recycleballs.org/">RecycleBalls</a>.</p></div>
  <div><h2>Learn</h2><a href="about.html">About</a><a href="founders.html">Founders</a><a href="our-work.html">Our work</a></div>
  <div><h2>Get involved</h2><a href="partner.html">Partner with us</a><a href="sponsors.html">Sponsors</a><a href="donate.html">Donate</a></div>
  <div><h2>Contact</h2><a href="mailto:thesecondservemichigan@gmail.com">Email us</a><a href="https://www.instagram.com/the_secondserve/">Instagram</a><a href="https://www.tiktok.com/@the_secondserve">TikTok</a></div>
 </div>
 <div class="foot-word" aria-hidden="true">Second Serve</div>
 <div class="foot-bottom"><span>Founded August 2026 in Portage, Michigan.</span><span>Every ball gets a second serve.</span></div>
</div></footer>
{SCRIPT}</body></html>'''

CTA=f'''<section class="cta on-dark"><div class="wrap cta-in">
 <h2 class="display h-lg">Run a tennis <em>facility?</em></h2>
 <div class="acts"><a class="btn btn-ball" href="partner.html">Partner with us {ARW}</a><a class="btn btn-line" href="sms:+12693654194">Text (269) 365-4194</a></div>
</div></section>'''
NUMS='''<section class="numbers" aria-label="Our numbers so far"><div class="wrap num-row">
 <div class="num"><b>1,150</b><span>balls recycled</span></div>
 <div class="num"><b>4</b><span>partner facilities</span></div>
 <div class="num"><b>$380</b><span>money raised</span></div>
</div></section>'''
if THEME in ("d","m2","m7","m8","m9"):
    NUMS=f'''<section class="impact" aria-labelledby="imp-t"><div class="wrap">
 <div class="imp-head"><div><span class="kicker"><span class="dot"></span>Impact report · updated Dec 2026</span><h2 id="imp-t" class="display h-md" style="margin-top:12px">What we’ve kept out of landfills</h2></div><a class="link" href="proof.html">See labels and receipts {ARW}</a></div>
 <div class="imp-grid">
  <div class="kpi big"><span class="k-l">Balls recycled</span><b>1,150</b><span class="k-s">since August 2026</span></div>
  <div class="kpi"><span class="k-l">Partner sites</span><b>4</b><span class="k-s">YMCAs, a school and a club</span></div>
  <div class="kpi"><span class="k-l">Money raised</span><b>$380</b><span class="k-s">Pays for boxes and labels</span></div>
  <div class="kpi map"><span class="k-l">Where the bins are</span>
   <svg viewBox="0 0 320 220" role="img" aria-label="Sketch map: two sites in Kalamazoo, two in Portage">
    <rect x="0" y="0" width="320" height="220" rx="10" fill="#EEF3E2"/>
    <path d="M20 70 C90 40 200 60 300 40" stroke="#cfd9bf" stroke-width="10" fill="none"/>
    <path d="M150 0 L165 220" stroke="#dfe6d2" stroke-width="6"/>
    <ellipse cx="120" cy="68" rx="96" ry="44" fill="#DCE8C6"/><text x="40" y="30" font-size="12" font-weight="700" fill="#1E382B">KALAMAZOO</text>
    <ellipse cx="190" cy="165" rx="92" ry="42" fill="#DCE8C6"/><text x="236" y="212" font-size="12" font-weight="700" fill="#1E382B">PORTAGE</text>
    <g font-size="11" font-weight="700" text-anchor="middle"><g><circle cx="78" cy="72" r="11" fill="#1E382B"/><text x="78" y="76" fill="#C3E536">1</text></g>
    <g><circle cx="168" cy="92" r="11" fill="#1E382B"/><text x="168" y="96" fill="#C3E536">4</text></g>
    <g><circle cx="150" cy="160" r="11" fill="#1E382B"/><text x="150" y="164" fill="#C3E536">2</text></g>
    <g><circle cx="214" cy="150" r="11" fill="#1E382B"/><text x="214" y="154" fill="#C3E536">3</text></g></g>
   </svg>
   <ol class="pins"><li>Maple YMCA</li><li>Portage YMCA</li><li>Portage Central HS</li><li>Kalamazoo Country Club</li></ol>
   <span class="k-s">Sketch, not to scale.</span></div>
 </div>
</div></section>'''
def phero(kicker,h1,lede,photo=None,alt=""):
    if THEME.startswith("m"): h1=h1.replace("<br>"," ")
    ph=f'<figure class="phero-photo"><img src="{A}{photo}" alt="{alt}"></figure>' if photo else ""
    inner=f'<div><span class="kicker"><span class="dot"></span>{kicker}</span><h1 class="display h-xl">{h1}</h1><p class="lede">{lede}</p></div>'
    return f'<section class="phero wrap">{"<div class=phero-grid>"+inner+ph+"</div>" if photo else inner}</section>'

home=f'''<section class="hero wrap">
 <div class="hero-top"><div><span class="kicker"><span class="dot"></span>Now collecting in Southwest Michigan</span>
 <h1 class="display h-xl">Every ball gets a <span class="hl">sec<img class="ballo" src="{A}ball.svg" alt="o">nd serve.</span></h1></div>
 <div class="hero-side"><p class="lede"><b>Free pickup</b> of used tennis balls from courts and clubs. We ship them to be recycled into playgrounds and new courts.</p>
 <div class="acts"><a class="btn btn-dark" href="partner.html">Partner your facility {ARW}</a><a class="btn btn-line" href="donate.html">Donate</a></div></div></div>
 <div class="strip-wrap"><div class="sticker" aria-hidden="true"><b>1,150</b><span>balls<br>recycled</span></div>
 <div class="strip">
  <figure class="ph"><img src="{A}hero-1400.jpg" alt="Aayush and Ryan with two boxes of collected tennis balls" style="object-position:center 62%"><span class="tag">Founders Aayush &amp; Ryan</span></figure>
  <figure class="ph"><img src="{A}bin-court.jpg" alt="A Second Serve bin next to the net on an indoor court"><span class="tag">Bins on the court</span></figure>
  <figure class="ph"><img src="{A}boxes.jpg" alt="Boxes packed with used tennis balls" style="object-position:center 40%"><span class="tag">250 balls a box</span></figure>
 </div></div>
</section>
{NUMS}
<section class="sec wrap problem" aria-labelledby="pb">
 <span class="kicker"><span class="dot"></span>Why it matters</span>
 <p class="giant" aria-hidden="true">400<small> years</small></p>
 <div class="problem-row"><h2 id="pb" class="big" style="font:700 clamp(1.3rem,2.2vw,1.9rem)/1.25 var(--body)">That’s how long a tennis ball can sit in a landfill. Throwing one away takes two seconds. We make recycling it just as easy.</h2>
 <p class="src">Source: RecycleBalls and USTA sustainability estimates.</p></div>
</section>
<section class="sec wrap" id="how" aria-labelledby="how-t" style="padding-top:0">
 <div class="sec-head"><h2 id="how-t" class="display h-md">How it works</h2><a class="link" href="our-work.html">See our work {ARW}</a></div>
 <ol class="steps">
  <li class="step"><img src="{A}bin-front.jpg" alt="" loading="lazy" style="object-position:center 70%"><div class="step-body"><span class="step-n">1</span><h3>Collect</h3><p>Players drop dead balls in our bins, or we pick them up from the club. Free.</p></div></li>
  <li class="step"><img src="{A}packing.jpg" alt="" loading="lazy"><div class="step-body"><span class="step-n">2</span><h3>Ship</h3><p>We count them, pack 250 to a box and ship to RecycleBalls.</p></div></li>
  <li class="step"><img src="{A}boxes.jpg" alt="" loading="lazy"><div class="step-body"><span class="step-n">3</span><h3>Recycle</h3><p>The rubber becomes playgrounds, horse arena footing and new courts.</p></div></li>
 </ol>
</section>
<section class="sec wrap" aria-labelledby="roles-t" style="padding-top:0">
 <div class="sec-head"><h2 id="roles-t" class="display h-md">Pick your role</h2></div>
 <div class="roles">
  <a class="role r-court" href="partner.html"><div><h3>Facility</h3><p>Free bin and pickup. We handle shipping.</p></div><span class="go">Partner with us {ARW}</span></a>
  <a class="role r-ball" href="#where"><div><h3>Player</h3><p>Drop dead balls in a bin, not the trash.</p></div><span class="go">Find a bin {ARW}</span></a>
  <a class="role r-paper" href="sponsors.html"><div><h3>Business</h3><p>Cover boxes and labels. Get your name on the site.</p></div><span class="go">Become a sponsor {ARW}</span></a>
 </div>
</section>
<section class="wrap" id="where" aria-labelledby="where-t">
 <div class="where-grid">
  <div class="panel on-dark"><span class="kicker"><span class="dot"></span>Bins live at</span><h2 id="where-t" class="display h-md" style="margin-top:12px">Where we collect</h2>
  <ol class="places">
   <li><span class="n">01</span><strong>Maple YMCA</strong><span class="city">Kalamazoo</span></li>
   <li><span class="n">02</span><strong>Portage YMCA</strong><span class="city">Portage</span></li>
   <li><span class="n">03</span><strong>Portage Central HS</strong><span class="city">Portage</span></li>
   <li><span class="n">04</span><strong>Kalamazoo Country Club</strong><span class="city">Kalamazoo</span></li>
  </ol></div>
  <figure class="where-photo"><img src="{A}bin-court.jpg" alt="A Second Serve bin next to the net on an indoor court" loading="lazy"></figure>
 </div>
</section>
<section class="sec wrap" aria-labelledby="f-t">
 <div class="split">
  <div><span class="kicker"><span class="dot"></span>Founded August 2026</span><h2 id="f-t" class="display h-lg" style="margin-top:14px">Two players from Portage</h2><p class="lede" style="margin:20px 0 24px">Portage Central students making the sport they love more sustainable.</p><a class="link" href="founders.html">Meet the founders {ARW}</a></div>
  <div class="founders">
   <figure class="fcard"><img src="{A}aayush-800.jpg" alt="Aayush Paul" loading="lazy"><figcaption><strong>Aayush Paul</strong><span class="chip">Media &amp; shipping</span></figcaption></figure>
   <figure class="fcard"><img src="{A}ryan-800.jpg" alt="Ryan Fan" loading="lazy"><figcaption><strong>Ryan Fan</strong><span class="chip">Finance &amp; ops</span></figcaption></figure>
  </div>
 </div>
</section>
<section class="sec wrap" aria-labelledby="q-t" style="padding-top:0">
 <div class="split" style="align-items:start">
  <h2 id="q-t" class="display h-lg">Questions</h2>
  <div class="faq">
   <details open><summary>Does it cost my facility anything?<span class="pm" aria-hidden="true">+</span></summary><p>No. Pickup and shipping are free. Donations and sponsors pay for boxes and labels.</p></details>
   <details><summary>What happens to the balls?<span class="pm" aria-hidden="true">+</span></summary><p>RecycleBalls removes the felt and grinds the rubber into playground surfaces, horse arena footing and new courts.</p></details>
   <details><summary>Where do you collect?<span class="pm" aria-hidden="true">+</span></summary><p>Southwest Michigan for now, expanding across the state. If you’re in Michigan, reach out.</p></details>
  </div>
 </div>
</section>
{CTA}'''

about=phero("About us",'Less trash.<br>More <span class="hl">tennis.</span>',"A student-run project making the sport we love more sustainable.","hero-1400.jpg","Aayush and Ryan with two boxes of collected tennis balls")+f'''
{NUMS}
<section class="sec wrap"><div class="split">
 <div><span class="kicker"><span class="dot"></span>Our mission</span><h2 class="display h-md" style="margin-top:14px">We saw the piles. So we started picking them up.</h2></div>
 <div style="display:grid;gap:16px"><p class="lede">At local parks we kept seeing hundreds of dead balls outside the fences or in the trash. A ball can take 400+ years to break down.</p><p class="lede">So we collect them for free and ship them to RecycleBalls. Southwest Michigan first, then the whole state.</p><a class="link" href="index.html#how">See how it works {ARW}</a></div>
</div></section>
<section class="sec wrap" style="padding-top:0"><div class="sec-head"><h2 class="display h-md">Follow along</h2></div>
 <div class="socials"><a class="social" href="https://www.instagram.com/the_secondserve/"><div><small>Instagram</small><strong>@the_secondserve</strong></div>{ARW}</a><a class="social" href="https://www.tiktok.com/@the_secondserve"><div><small>TikTok</small><strong>@the_secondserve</strong></div>{ARW}</a></div>
</section>
{CTA}'''

ourwork=phero("Our work",'Every ball, <span class="hl">by hand.</span>',"Photos from our pickups and shipments, plus proof of everything we’ve sent to RecycleBalls.")+f'''
{NUMS}
<section class="sec wrap"><div class="gallery">
 <figure class="ph"><img src="{A}hero-1400.jpg" alt="The founders with boxes of collected balls" loading="lazy"></figure>
 <figure class="ph"><img src="{A}Balls1.jpg" alt="Boxes full of tennis balls seen from above" loading="lazy"></figure>
 <figure class="ph"><img src="{A}Balls2.jpg" alt="Boxes of tennis balls being sorted" loading="lazy"></figure>
 <figure class="ph"><img src="{A}packing.jpg" alt="Taping up a box marked 250 balls" loading="lazy"></figure>
 <figure class="ph"><img src="{A}boxes.jpg" alt="Five open boxes packed with used tennis balls" loading="lazy"></figure>
</div></section>
<section class="sec wrap" style="padding-top:0"><div class="split">
 <div><span class="kicker"><span class="dot"></span>On the court</span><h2 class="display h-lg" style="margin-top:14px">Our bins sit right by the net.</h2><p class="lede" style="margin-top:20px">Done with a ball? Drop it in. It gets recycled instead of trashed.</p></div>
 <div class="founders"><figure class="fcard"><img src="{A}bin-court.jpg" alt="A Second Serve bin next to the net" loading="lazy"></figure><figure class="fcard"><img src="{A}bin-front.jpg" alt="Front of a Second Serve bin" loading="lazy"></figure></div>
</div></section>
<section class="sec wrap" style="padding-top:0"><div class="sec-head"><h2 class="display h-md">Proof of recycling</h2><a class="btn btn-dark" href="proof.html">Labels and receipts {ARW}</a></div>
 <dl class="facts" style="margin:0">
  <div class="fact"><dt>Balls recycled</dt><dd>1,150</dd></div>
  <div class="fact"><dt>Facilities</dt><dd>4 partners</dd></div>
  <div class="fact"><dt>Raised</dt><dd>$380</dd></div>
 </dl>
</section>
{CTA}'''

founders=phero("The founders",'Two players.<br>One <span class="hl">mission.</span>',"Portage Central High School students who started The Second Serve in August 2026.")+f'''
<section class="wrap" style="padding-bottom:var(--sec)"><div class="founders">
 <figure class="fcard"><img src="{A}aayush-800.jpg" alt="Aayush Paul"><figcaption><div><strong>Aayush Paul</strong><p style="color:var(--muted);font-size:.95rem;margin-top:6px">Runs media and outreach. Collects, counts and ships the balls.</p></div><span class="chip">Co-founder</span></figcaption></figure>
 <figure class="fcard"><img src="{A}ryan-800.jpg" alt="Ryan Fan"><figcaption><div><strong>Ryan Fan</strong><p style="color:var(--muted);font-size:.95rem;margin-top:6px">Runs finance and operations so pickup and shipping stay efficient.</p></div><span class="chip">Co-founder</span></figcaption></figure>
</div></section>
{CTA}'''

sponsors=phero("Sponsors",'Put your name<br>on <span class="hl">every box.</span>',"Sponsors cover packing and shipping, so facilities never pay a thing.")+f'''
<section class="sec wrap" style="padding-top:0"><div class="split" style="align-items:start">
 <div><h2 class="display h-md">What you pay for</h2>
  <ul class="pays"><li><img src="{A}ball.svg" alt="">Shipping labels to RecycleBalls</li><li><img src="{A}ball.svg" alt="">Heavy-duty boxes and packing</li><li><img src="{A}ball.svg" alt="">Bins for new facilities</li></ul></div>
 <div class="empty"><span class="kicker"><span class="dot"></span>Spot open</span><h3 class="display h-md">Be our first sponsor</h3><p class="lede">Your business’s name goes right here, seen by every facility, player and donor.</p>
  <div class="acts"><a class="btn btn-dark" href="mailto:thesecondservemichigan@gmail.com?subject=Sponsoring%20The%20Second%20Serve">Email us {ARW}</a><a class="btn btn-line" href="sms:+12693654194">Text (269) 365-4194</a></div></div>
</div></section>
{CTA}'''

donate=phero("Donate",'Keep pickup<br><span class="hl">free.</span>',"Every dollar goes to labels, boxes and packing supplies.")+f'''
<section class="sec wrap" style="padding-top:0"><div class="split">
 <div class="raised"><span class="kicker">Raised so far</span><b>$380</b><div class="bar" aria-hidden="true"><i></i></div><p style="font-weight:700">$353 reaches the project after HCB’s 7% fee.</p>
  <div class="acts" style="margin-top:24px"><a class="btn btn-dark" href="https://hcb.hackclub.com/donations/start/the-second-serve">Donate on HCB {ARW}</a></div>
  <p style="font-size:.9rem;margin-top:14px">You’ll finish on HCB, our fiscal sponsor.</p></div>
 <figure class="fcard" style="aspect-ratio:4/5"><img src="{A}packing.jpg" alt="Taping up a box of 250 balls for shipping"></figure>
</div></section>'''

partner=phero("Partner with us",'Your balls.<br><span class="hl">Our job.</span>',"Any tennis facility in Michigan can get free pickup or a collection bin. You give us the used balls. We do the rest.")+f'''
<section class="wrap" style="padding-bottom:var(--sec)"><div class="contacts">
 <a class="contact r-court" href="sms:+12693654194"><small>Text or call</small><strong>(269) 365-4194</strong></a>
 <a class="contact r-ball" href="mailto:thesecondservemichigan@gmail.com?subject=Partnering"><small>Email</small><strong>thesecondservemichigan @gmail.com</strong></a>
 <div class="contact r-paper"><small>Where</small><strong>SW Michigan, going statewide</strong></div>
</div></section>
<section class="wrap" style="padding-bottom:var(--sec)"><div class="panel on-dark"><h2 class="display h-md">How partnering works</h2>
 <ol class="mini-steps"><li><span class="step-n">1</span><h3>Reach out</h3><p>Tell us your facility and roughly how many balls you use.</p></li><li><span class="step-n">2</span><h3>We set up</h3><p>A pickup schedule or a bin on your court. Free.</p></li><li><span class="step-n">3</span><h3>We ship</h3><p>We collect, pack and send them to RecycleBalls.</p></li></ol>
</div></section>'''

L=[("1Z301Y359040357606",1),("1Z301Y359040376069",2),("1Z301Y359042919835",3),("1Z301Y359040049396",4)]
labels="".join(f'<li><a class="main" href="{A}proof/label-{t}.pdf">{ARW}Shipping label {n}</a><a class="sub" href="https://www.ups.com/track?tracknum={t}">Track on UPS</a></li>' for t,n in L)
R=[("2026-11-17","Nov 17, 2026"),("2026-11-23","Nov 23, 2026"),("2026-11-24","Nov 24, 2026")]
recs="".join(f'<li><a class="main" href="{A}proof/receipt-{d}.png">{ARW}Receipt {i+1}</a><span class="tagline">{t}</span></li>' for i,(d,t) in enumerate(R))
proof=phero("Proof",'Labels and<br><span class="hl">receipts.</span>',"Every box we send to RecycleBalls, with its UPS label and receipt.")+f'''
<section class="wrap" style="padding-bottom:var(--sec)"><div class="docs">
 <div class="doc-col"><h2 class="display h-sm">Shipping labels</h2><ul class="doc-list">{labels}</ul></div>
 <div class="doc-col"><h2 class="display h-sm">Receipts</h2><ul class="doc-list">{recs}</ul><p class="src" style="margin-top:16px">RecycleBalls confirmed 750 balls received as of Nov 24, 2026. The latest box’s receipt is on its way.</p></div>
</div><p style="margin-top:24px"><a class="link" href="our-work.html">Back to Our work {ARW}</a></p></section>'''

for f,t,b,c in [("index.html","Home",home,None),("about.html","About",about,"about.html"),("our-work.html","Our work",ourwork,"our-work.html"),("founders.html","Founders",founders,"founders.html"),("sponsors.html","Sponsors",sponsors,"sponsors.html"),("donate.html","Donate",donate,None),("partner.html","Partner",partner,None),("proof.html","Labels and receipts",proof,"our-work.html")]:
    html=page(f,t,b,c).replace('href="index.html',f'href="{HOME}')
    open(os.path.join(OUT,HOME if f=="index.html" else f),"w").write(html)
print("built")
