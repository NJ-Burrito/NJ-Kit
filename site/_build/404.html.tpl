<!doctype html>
<html lang="en" dir="ltr">
<head>
<meta charset="utf-8">
{CSP}
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="dark">
<meta name="referrer" content="strict-origin-when-cross-origin">
<meta name="robots" content="noindex">
<title>Page not found | NJ-Kit</title>
<meta name="description" content="No page exists at this path. NJ-Kit is a free kit of skills for Claude Code.">
<link rel="icon" href="{BASE}assets/icons/favicon.ico" sizes="any">
<link rel="icon" type="image/png" href="{BASE}assets/icons/icon-192.png" sizes="192x192">
<link rel="apple-touch-icon" href="{BASE}assets/icons/apple-touch-icon.png">
<style>
/* NJ-Kit 404: the box, open and empty. Every URL is absolute: GitHub Pages serves this file for any missing path, at any depth. */
@font-face{font-family:"NJ Sans";font-style:normal;font-weight:200 900;font-display:swap;src:url("{BASE}assets/fonts/nj-sans.woff2") format("woff2")}
:root{--studio:#ffca42;--ink:#1d1a22;--mute:#4a3208;--lime:#b4dc34;--cream:#fffaf0;--r:10px;--sans:"NJ Sans",system-ui,sans-serif;color-scheme:light}
*,*::before,*::after{box-sizing:border-box}
html{-webkit-text-size-adjust:100%;touch-action:manipulation}
body{margin:0;min-height:100vh;display:flex;flex-direction:column;background:var(--studio);color:var(--ink);font:500 1.125rem/1.6 var(--sans);-webkit-font-smoothing:antialiased}
html[lang=ar] body{line-height:1.8}
html[lang=en] [data-l=ar],html[lang=ar] [data-l=en]{display:none}
a{color:inherit;text-underline-offset:4px}
:focus-visible{outline:3px solid var(--ink);box-shadow:0 0 0 6px var(--cream)}
.wrap{width:100%;max-width:1200px;margin:0 auto;padding:0 clamp(20px,4vw,48px)}
.nav .wrap{display:flex;align-items:center;gap:16px;height:64px}
.brand{display:flex;align-items:center;gap:10px;text-decoration:none;font-weight:900;font-size:1.5rem;letter-spacing:-.02em;white-space:nowrap}
.lang{margin-inline-start:auto;display:none;align-items:center;min-height:44px;border:1px solid rgba(29,26,34,.45);border-radius:var(--r);padding:9px 14px;font-weight:700;line-height:1;text-decoration:none}
.lang:hover{border-color:var(--ink)}
html.js[lang=en] .lang[data-l=en],html.js[lang=ar] .lang[data-l=ar]{display:inline-flex}
main{flex:1;display:flex;align-items:center;padding:24px 0 64px}
main .wrap{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:24px clamp(24px,5vw,72px);align-items:center}
main img{width:100%;height:auto;border-radius:var(--r)}
h1{margin:0;font-weight:900;font-size:clamp(2.4rem,5.4vw,4.4rem);line-height:1.02;letter-spacing:-.025em}
html[lang=ar] h1{line-height:1.3;letter-spacing:0}
.lede{margin:14px 0 0;color:var(--mute);max-width:44ch}
.lede bdi{color:var(--ink);font-weight:700;overflow-wrap:anywhere}
.go{display:flex;flex-wrap:wrap;gap:12px;margin:26px 0 0;padding:0;list-style:none}
.go a{display:inline-flex;align-items:center;min-height:52px;padding:0 22px;border-radius:var(--r);background:var(--cream);font-weight:800;text-decoration:none}
.go a:hover{background:var(--ink);color:var(--cream)}
.go .main{background:var(--lime);box-shadow:inset 0 3px #cdec5e,inset 0 -5px #86b016,0 5px 0 var(--ink)}
@media (max-width:760px){main{align-items:flex-start}main .wrap{grid-template-columns:minmax(0,1fr)}}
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
addEventListener("DOMContentLoaded",function(){document.querySelectorAll(".path").forEach(function(e){e.textContent=s})})})();
</script>
</head>
<body>
<header class="nav">
<div class="wrap">
<a class="brand" href="{BASE}" aria-label="NJ-Kit"><img src="{BASE}assets/nj-kit-96.png" width="46" height="46" alt=""><span dir="ltr">NJ-Kit</span></a>
<a class="lang" id="to-ar" data-l="en" href="#ar" hreflang="ar" lang="ar">العربية</a>
<a class="lang" id="to-en" data-l="ar" href="#en" hreflang="en" lang="en">English</a>
</div>
</header>
<main>
<div class="wrap">
<img src="{BASE}assets/empty.webp" width="960" height="720" alt="">
<div>
<h1><span data-l="en">This box is empty.</span><span data-l="ar">هذا الصندوق فارغ.</span></h1>
<p class="lede"><span data-l="en">There is no page at <bdi class="path" dir="ltr">this address</bdi>. The full one is on the home page.</span><span data-l="ar">لا توجد صفحة على العنوان <bdi class="path" dir="ltr">المطلوب</bdi>. الصندوق الممتلئ في الصفحة الرئيسية.</span></p>
<ul class="go" data-l="en"><li><a class="main" href="{BASE}">Open the full box</a></li><li><a href="{BASE}#skills">See the skills</a></li></ul>
<ul class="go" data-l="ar"><li><a class="main" href="{BASE}ar/">افتح الصندوق الممتلئ</a></li><li><a href="{BASE}ar/#skills">شاهد المهارات</a></li></ul>
</div>
</div>
</main>
</body>
</html>
