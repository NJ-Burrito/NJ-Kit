<!doctype html>
<html lang="en" dir="ltr">
<head>
<meta charset="utf-8">
{CSP}
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="dark light">
<meta name="referrer" content="strict-origin-when-cross-origin">
<meta name="robots" content="noindex">
<title>Page not found | NJ-Kit</title>
<meta name="description" content="No page exists at this path. NJ-Kit is a free Claude Code plugin: a working method and skills that end in a PASS or FAIL script.">
<link rel="icon" href="{BASE}assets/icons/favicon.ico" sizes="48x48">
<link rel="icon" type="image/svg+xml" href="{BASE}assets/icons/favicon.svg" sizes="any">
<link rel="apple-touch-icon" href="{BASE}assets/icons/apple-touch-icon.png">
<style>
/* NJ-Kit 404: the page is one failed gate run, in the site's own tokens (index.html "gate readout"). Every URL is absolute: GitHub Pages serves this file for any missing path, at any depth. */
@font-face{font-family:"Thmanyah Sans";font-style:normal;font-weight:400;font-display:swap;src:url("{BASE}assets/fonts/thmanyah-sans-400.woff2") format("woff2")}
@font-face{font-family:"Thmanyah Sans";font-style:normal;font-weight:700;font-display:swap;src:url("{BASE}assets/fonts/thmanyah-sans-700.woff2") format("woff2")}
@font-face{font-family:"Thmanyah Serif Display";font-style:normal;font-weight:700;font-display:swap;src:url("{BASE}assets/fonts/thmanyah-serif-display-700.woff2") format("woff2")}
:root{--bg:#0e1311;--bg2:#121815;--raise:#1c2420;--line:rgba(214,232,222,.10);--line2:rgba(214,232,222,.20);--text:#e6ece8;--mute:#9aa7a0;--faint:#87948d;--acc:#c2ea4e;--acc-text:#c2ea4e;--on-acc:#0e1311;--fail:#e8705a;--r:4px;--ease:cubic-bezier(.22,1,.36,1);--sans:"Thmanyah Sans",system-ui,sans-serif;--display:"Thmanyah Serif Display","Thmanyah Sans",serif;--mono:ui-monospace,"Cascadia Mono",Consolas,monospace}
@media (prefers-color-scheme:light){:root{--bg:#eef1ea;--bg2:#e6eae1;--raise:#ffffff;--line:rgba(18,26,22,.10);--line2:rgba(18,26,22,.20);--text:#121a16;--mute:#4e5a54;--faint:#58635d;--acc-text:#476600;--fail:#b63d27}}
*,*::before,*::after{box-sizing:border-box}
html{-webkit-text-size-adjust:100%;touch-action:manipulation}
body{margin:0;min-height:100vh;background:var(--bg);color:var(--text);font:400 1.0625rem/1.6 var(--sans);-webkit-font-smoothing:antialiased}
html[lang=ar] body{line-height:1.8}
html[lang=en] [data-l=ar],html[lang=ar] [data-l=en]{display:none}
a{color:inherit;text-underline-offset:4px}
:focus-visible{outline:2px solid var(--acc);outline-offset:3px;border-radius:var(--r)}
.wrap{max-width:760px;margin:0 auto;padding:0 clamp(20px,4vw,32px)}
.nav{border-bottom:1px solid var(--line)}
.nav .wrap{display:flex;align-items:center;gap:16px;height:64px}
.brand{display:flex;align-items:center;min-height:44px;gap:10px;text-decoration:none;font-weight:700;font-size:1.125rem}
.mark{width:26px;height:26px;border-radius:var(--r);background:var(--acc);color:var(--on-acc);display:grid;place-items:center}
.mark svg{width:17px;height:17px;fill:none;stroke:currentColor;stroke-width:3;stroke-linecap:round;stroke-linejoin:round}
.lang{margin-inline-start:auto;display:none;align-items:center;min-height:44px;min-width:44px;justify-content:center;border:1px solid var(--line2);color:var(--text);border-radius:var(--r);padding:9px 14px;font:700 .9rem/1 var(--sans);text-decoration:none}
.lang:hover{border-color:var(--text)}
html.js[lang=en] .lang[data-l=en],html.js[lang=ar] .lang[data-l=ar]{display:inline-flex}
main.wrap{padding-top:clamp(40px,8vw,88px);padding-bottom:64px}
h1{margin:0;font:700 clamp(2rem,5vw,3rem)/1.1 var(--display);letter-spacing:-.02em}
html[lang=ar] h1{line-height:1.35;letter-spacing:0}
.lede{margin:14px 0 0;color:var(--mute);max-width:52ch}
.run{margin:clamp(28px,5vw,44px) 0 0;border:1px solid var(--line2);border-radius:var(--r);background:var(--bg2);overflow:hidden}
.bar{display:flex;align-items:center;justify-content:space-between;gap:12px;padding:12px 16px;border-bottom:1px solid var(--line);color:var(--mute);font-size:.9rem}
.bar b{color:var(--text);font-family:var(--mono);font-weight:400}
.bar .exit{font-family:var(--mono);color:var(--fail)}
ol,ul{list-style:none;margin:0;padding:0}
.log{padding:6px 16px 10px;font:400 .95rem/1.5 var(--mono);direction:ltr;text-align:left}
html[lang=ar] .log{font-family:var(--sans);direction:rtl;text-align:right}
.ln{display:grid;grid-template-columns:7rem 1fr auto;gap:12px;align-items:center;padding:8px 0;border-bottom:1px dashed var(--line)}
.ln:last-child{border-bottom:0}
.who{color:var(--faint)}
.cmd{display:block;direction:ltr;text-align:left;font-family:var(--mono);overflow-wrap:anywhere}
.cmd .p{color:var(--acc-text)}
.ln.c{grid-template-columns:1fr}
.res{font:700 .85rem/1 var(--display);letter-spacing:.06em;padding:6px 9px;border-radius:var(--r);direction:ltr;color:var(--fail);border:1px solid color-mix(in srgb,var(--fail) 55%,transparent)}
.next{border-top:1px solid var(--line)}
.next a{display:grid;grid-template-columns:7rem 1fr auto;gap:12px;align-items:center;min-height:48px;padding:10px 16px;text-decoration:none;border-bottom:1px solid var(--line);transition:background-color 150ms var(--ease)}
.next li:last-child a{border-bottom:0}
.next a:hover{background:var(--raise)}
.next a:focus-visible{outline-offset:-2px}
.next .t{text-decoration:underline;text-decoration-color:var(--line2);text-underline-offset:4px;font-weight:700}
.next a:hover .t{text-decoration-color:var(--acc)}
.next .to{direction:ltr;font:400 .85rem/1.3 var(--mono);color:var(--mute);overflow-wrap:anywhere;text-align:end}
.next .who{font:400 .95rem/1.4 var(--mono)}
html[lang=ar] .next .who{font-family:var(--sans)}
@media (max-width:560px){.ln{grid-template-columns:1fr auto}.ln .who{grid-column:1/-1;font-size:.85rem;margin-bottom:-6px}.next a{grid-template-columns:5.5rem 1fr}.next .to{display:none}}
@media (prefers-reduced-motion:no-preference){.ln,.next li{animation:in 250ms var(--ease) both}.ln:nth-child(2){animation-delay:120ms}.ln:nth-child(3){animation-delay:260ms}.next li:nth-child(3n+1){animation-delay:420ms}.next li:nth-child(3n+2){animation-delay:500ms}.next li:nth-child(3n){animation-delay:580ms}@keyframes in{from{opacity:0;transform:translateY(6px)}}}
</style>
<script>
(function(){var d=document.documentElement,p=location.pathname,s=p,T={en:"Page not found | NJ-Kit",ar:"الصفحة غير موجودة | NJ-Kit"};
d.classList.add("js");
try{s=decodeURIComponent(p)}catch(e){s=p}
if(s.length>160)s=s.slice(0,160)+"…";
function lang(){var h=location.hash;return h==="#en"?"en":h==="#ar"?"ar":/(^|\/)ar(\/|$)/.test(p)?"ar":"en"}
function set(){var l=lang(),sw=document.activeElement&&document.activeElement.classList.contains("lang");d.lang=l;d.dir=l==="ar"?"rtl":"ltr";document.title=T[l];
 if(sw)document.getElementById(l==="ar"?"to-en":"to-ar").focus()}
addEventListener("hashchange",set);set();
addEventListener("DOMContentLoaded",function(){document.getElementById("path").textContent=s})})();
</script>
</head>
<body>
<header class="nav">
<div class="wrap">
<a class="brand" href="{BASE}" aria-label="NJ-Kit"><span class="mark"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20 6 9 17l-5-5"/></svg></span><span dir="ltr">NJ-Kit</span></a>
<a class="lang" id="to-ar" data-l="en" href="#ar" hreflang="ar" lang="ar">العربية</a>
<a class="lang" id="to-en" data-l="ar" href="#en" hreflang="en" lang="en">English</a>
</div>
</header>
<main class="wrap">
<h1><span data-l="en">This page didn't pass the gate.</span><span data-l="ar">هذه الصفحة لم تجتز البوابة.</span></h1>
<p class="lede"><span data-l="en">No page exists at this path. On FAIL, make one fix, then run the gate again.</span><span data-l="ar">لا توجد صفحة في هذا المسار. عند الفشل يُجرى إصلاح واحد ثم يُعاد الفحص.</span></p>
<figure class="run">
<div class="bar"><b>page_exists.py</b><span class="exit" dir="ltr">exit 1</span></div>
<ol class="log">
<li class="ln c"><span class="cmd"><span class="p">$</span> python page_exists.py <bdi id="path" dir="ltr">this path</bdi></span></li>
<li class="ln"><span class="who"><span data-l="en">status</span><span data-l="ar">الحالة</span></span><span><span data-l="en">GitHub Pages answered 404</span><span data-l="ar">ردّت GitHub Pages بالحالة <bdi dir="ltr">404</bdi></span></span><span></span></li>
<li class="ln"><span class="who"><span data-l="en">check</span><span data-l="ar">الفحص</span></span><span><span data-l="en">a page exists at this path</span><span data-l="ar">توجد صفحة في هذا المسار</span></span><span class="res">FAIL</span></li>
</ol>
<nav class="next" aria-label="Next steps">
<ul>
<li data-l="en"><a href="{BASE}"><span class="who">home</span><span class="t">Back to the NJ-Kit page</span><span class="to">/NJ-Kit/</span></a></li>
<li data-l="en"><a href="{BASE}#skills"><span class="who">skills</span><span class="t">See the skills and their gates</span><span class="to">/NJ-Kit/#skills</span></a></li>
<li data-l="en"><a href="https://github.com/NJ-Burrito/NJ-Kit" rel="noopener"><span class="who">source</span><span class="t">Read the source on GitHub</span><span class="to">github.com/NJ-Burrito/NJ-Kit</span></a></li>
<li data-l="ar"><a href="{BASE}ar/"><span class="who">الرئيسية</span><span class="t">عودة إلى صفحة NJ-Kit</span><span class="to">/NJ-Kit/ar/</span></a></li>
<li data-l="ar"><a href="{BASE}ar/#skills"><span class="who">المهارات</span><span class="t">تصفّح المهارات وفحص كل واحدة</span><span class="to">/NJ-Kit/ar/#skills</span></a></li>
<li data-l="ar"><a href="https://github.com/NJ-Burrito/NJ-Kit" rel="noopener"><span class="who">المصدر</span><span class="t">اقرأ المصدر على GitHub</span><span class="to">github.com/NJ-Burrito/NJ-Kit</span></a></li>
</ul>
</nav>
</figure>
</main>
</body>
</html>
