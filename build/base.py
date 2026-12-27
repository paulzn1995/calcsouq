# Shared layout pieces for the CalcSouq site generator.
import json, html, hashlib

SITE_NAME = "CalcSouq"
TAGLINE = "Free online calculators and tools"

CSS = r"""/*
VOICE: a practical, trustworthy utility, like a bank's or Wise's calculator pages: plain words, exact numbers, no decoration for its own sake.
IDEA: a well-run souq stall of tools: everything findable from one search box, each tool a clean worksheet with its sources.
PICTURE: on each tool page, the result card with one large number and an itemised breakdown.
COLOUR and TYPE: warm white #f7f7f5 / graphite #0f1012, ink #15171a, one gold brand colour #f5c300 used sparingly; Inter throughout, tabular numbers.
LAYOUT: sticky header with search, compact tool grid with icons, worksheet + result, sources, FAQ, related.
*/
:root{color-scheme:light dark;
--bg:light-dark(#f7f7f5,#0f1012);--surface:light-dark(#ffffff,#17181b);--soft:light-dark(#f1f1ee,#1d1f23);
--ink:light-dark(#15171a,#f2f2f0);--mute:light-dark(#5f6368,#a3a6ad);--line:light-dark(#e4e4e0,#2a2c31);
--gold:#f5c300;--gold-ink:light-dark(#7a5f00,#f5c300);--champ:var(--gold-ink);--panel:var(--soft);--ab:var(--soft);
--up:light-dark(#0a7a3e,#3fcf82);--dn:light-dark(#c2261d,#ff6b62);--focus:light-dark(#1a56db,#7aa2ff);
--shadow:light-dark(0 1px 2px rgba(16,24,40,.04),0 1px 2px rgba(0,0,0,.4));--body:"Inter",system-ui,-apple-system,"Segoe UI",sans-serif}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}
html{scroll-padding-top:80px}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.6 var(--body);overflow-x:clip;-webkit-font-smoothing:antialiased}
h1,h2,h3{font-family:var(--body);letter-spacing:-.02em;text-wrap:balance;color:var(--ink)}
h1{font-size:clamp(28px,4.4vw,40px);line-height:1.12;font-weight:700;margin:6px 0 10px}
h2{font-size:23px;line-height:1.25;font-weight:700;margin:40px 0 10px}
h3{font-size:18px;font-weight:650;margin:24px 0 6px}
a{color:var(--focus);text-underline-offset:3px}
.wrap{max-width:1120px;margin:0 auto;padding:0 max(4vw,16px)}
header.top{position:sticky;top:0;z-index:20;background:color-mix(in srgb,var(--surface) 92%,transparent);backdrop-filter:saturate(1.4) blur(10px);border-bottom:1px solid var(--line)}
header.top .wrap{display:flex;align-items:center;gap:14px 20px;min-height:64px;flex-wrap:wrap;padding-block:8px}
.logo{display:flex;align-items:center;gap:10px;color:var(--ink);text-decoration:none;font-weight:750;font-size:19px;letter-spacing:-.02em}
.logo i{display:grid;place-items:center;width:32px;height:32px;border-radius:9px;background:var(--gold);color:#15171a;font:800 18px/1 var(--body);font-style:normal}
.logo small{display:none}
.search{position:relative;flex:1 1 280px;max-width:460px}
.search input{width:100%;min-height:42px;padding:8px 14px 8px 38px;border-radius:10px;border:1px solid var(--line);background:var(--soft);color:var(--ink);font:15px var(--body)}
.search input:focus{outline:2px solid var(--focus);outline-offset:0;background:var(--surface)}
.search svg{position:absolute;left:12px;top:50%;width:16px;height:16px;transform:translateY(-50%);color:var(--mute)}
.results{position:absolute;left:0;right:0;top:calc(100% + 6px);background:var(--surface);border:1px solid var(--line);border-radius:12px;box-shadow:0 12px 32px -12px rgba(0,0,0,.25);padding:6px;display:none;max-height:60vh;overflow:auto}
.results.open{display:block}
.results a{display:block;padding:9px 10px;border-radius:8px;color:var(--ink);text-decoration:none;font-size:15px}
.results a small{display:block;color:var(--mute);font-size:13px}
.results a:hover,.results a.sel{background:var(--soft)}
.results p{margin:8px 10px;color:var(--mute);font-size:14px}
header nav{display:flex;gap:4px;margin-left:auto}
header nav a{color:var(--ink);text-decoration:none;font-weight:550;font-size:15px;padding:8px 12px;border-radius:8px}
header nav a:hover{background:var(--soft)}
.crumbs{font-size:13.5px;color:var(--mute);padding-top:22px}.crumbs a{color:var(--mute)}
.lede{color:var(--mute);font-size:17px;max-width:64ch;margin:0 0 8px}
.meta{display:flex;flex-wrap:wrap;gap:6px 16px;font-size:13.5px;color:var(--mute);margin:0 0 22px}
.meta a{color:var(--mute);display:inline-block;padding:10px 3px;margin:-10px -3px}
.tool{display:grid;grid-template-columns:minmax(0,1.05fr) minmax(0,.95fr);background:var(--surface);border:1px solid var(--line);border-radius:16px;overflow:hidden;box-shadow:var(--shadow)}
.inputs{padding:24px;display:grid;gap:16px;align-content:start}
.result{padding:24px;background:var(--soft);border-left:1px solid var(--line)}
label{display:block;font-size:14px;font-weight:600;margin-bottom:6px}
[hidden]{display:none!important}
.pct-row{display:flex;flex-wrap:wrap;align-items:center;gap:8px;padding:12px;border:1px solid var(--line);border-radius:12px;background:var(--surface)}
.pct-row input,.pct-row select{width:96px;flex:0 0 auto}.pct-row b{font-weight:600;font-size:14.5px}
@media(max-width:480px){.pct-row{padding:10px;gap:6px}.pct-row input{width:72px;padding-left:10px;padding-right:8px}.pct-row select{width:82px;padding-left:10px}}
@media(max-width:380px){.pct-row input{width:62px}.pct-row select{width:84px;padding:10px 2px 10px 8px}}
.pct-row output{flex:1 1 100%;font:700 20px/1.2 var(--body);font-variant-numeric:tabular-nums;color:var(--ink)}
.pdf-list{list-style:none;margin:0;padding:0;display:grid;gap:8px}.pdf-list:empty{display:none}
.pdf-list li{display:flex;align-items:center;gap:10px;padding:6px;border:1px solid var(--line);border-radius:10px;background:var(--surface)}
.pdf-list img{width:44px;height:44px;object-fit:cover;border-radius:6px;flex:none}.pdf-list span{flex:1;font-size:14px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.pdf-list button{flex:none;width:34px;height:34px;border:1px solid var(--line);border-radius:8px;background:var(--soft);color:var(--ink);cursor:pointer;font-size:15px}
.bmi-bar{position:relative;height:10px;border-radius:6px;margin:10px 0 4px;background:linear-gradient(90deg,#7fb3ff 0 14%,#3fbf7f 14% 40%,#f5c300 40% 60%,#ef6b5b 60%)}
.bmi-bar i{position:absolute;top:-4px;width:4px;height:18px;border-radius:2px;background:var(--ink);transform:translateX(-50%);transition:left .4s cubic-bezier(.2,.7,.2,1)}
.hint{font-size:13px;color:var(--mute);margin-top:5px;line-height:1.45}
.pick-btn{position:relative;overflow:hidden}.pick-btn input{position:absolute;inset:0;width:100%;height:100%;opacity:0;cursor:pointer;font-size:0}
.photo-pick{display:flex;align-items:center;gap:12px;flex-wrap:wrap;margin:0 0 16px;position:relative}.photo-pick .hint{margin:0;min-width:0;overflow-wrap:anywhere}
.crop-wrap{display:flex;justify-content:center;margin:16px 0 0;padding:14px;background:var(--soft);border:1px solid var(--line);border-radius:12px}
#pv{display:block;cursor:pointer;width:auto;height:auto;max-width:100%;max-height:58vh;touch-action:none;cursor:grab;background:#fff;box-shadow:0 1px 4px rgba(0,0,0,.18)}
.photo-actions{display:flex;gap:10px;flex-wrap:wrap;margin:14px 0}.photo-band{margin:4px 0 16px}.photo-band .row2{margin-top:10px}
.chk{display:flex;align-items:center;gap:10px;font-weight:600;font-size:15px;cursor:pointer}.chk input{width:20px;height:20px;accent-color:var(--gold)}
input[type=range]{width:100%;accent-color:var(--gold)}
input,select{width:100%;font:16px var(--body);min-height:46px;padding:10px 12px;border:1px solid light-dark(#cfcfca,#3a3d43);border-radius:10px;background:var(--surface);color:var(--ink)}
input:focus,select:focus{outline:2px solid var(--focus);outline-offset:0;border-color:transparent}
button:focus-visible,a:focus-visible{outline:2px solid var(--focus);outline-offset:2px}
.row2{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:12px}
.row3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px}
.seg{display:flex;gap:0;padding:3px;background:var(--soft);border:1px solid var(--line);border-radius:11px}
.seg button{flex:1 1 0;font:600 14.5px var(--body);min-height:40px;padding:0 10px;border:0;background:transparent;color:var(--mute);border-radius:8px;cursor:pointer}
.seg button[aria-pressed=true]{background:var(--surface);color:var(--ink);box-shadow:0 1px 3px rgba(0,0,0,.12)}
.check{display:flex;gap:10px;align-items:center;font-size:14.5px;font-weight:500}.check input{width:20px;min-height:20px;accent-color:var(--gold)}
.big{font:750 clamp(32px,5vw,46px)/1.1 var(--body);letter-spacing:-.025em;margin:6px 0 4px;font-variant-numeric:tabular-nums;overflow-wrap:anywhere}
.big.pop{animation:pop .35s ease-out}
@keyframes pop{from{opacity:.4}to{opacity:1}}
.big-label{font-size:13px;font-weight:600;color:var(--mute)}
.lines{margin:16px 0 0;padding:0;list-style:none;border-top:1px solid var(--line)}
.lines li{display:flex;justify-content:space-between;gap:12px;padding:9px 0;border-bottom:1px solid var(--line);font-size:14.5px}
.lines li b{font-weight:650;font-variant-numeric:tabular-nums;white-space:nowrap}
.lines li.total{border-bottom:0;font-size:16px}.lines li.total b{font-size:17px}
.formula{font-size:13px;color:var(--mute);margin-top:12px}
.warn{font-size:14px;color:var(--dn);margin-top:8px}
.up{color:var(--up)}.dn{color:var(--dn)}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:8px;min-height:42px;padding:0 16px;border-radius:10px;border:1px solid var(--line);background:var(--surface);color:var(--ink);font:600 14.5px var(--body);cursor:pointer;text-decoration:none}
.btn.primary{background:var(--gold);border-color:var(--gold);color:#15171a}
.fig{position:relative;height:240px;margin-top:14px}.fig svg{position:absolute;inset:0;width:100%;height:100%}
.bars{display:grid;gap:8px;margin-top:14px}
.bars div{display:grid;grid-template-columns:7.5em minmax(0,1fr) auto;gap:10px;align-items:center;font-size:13.5px}
.bars i{display:block;height:10px;border-radius:5px;background:var(--gold)}
.bars b{font-weight:600;font-variant-numeric:tabular-nums;white-space:nowrap}
article{max-width:72ch}
article p,article li{line-height:1.7}
.sources{margin-top:28px;padding:16px 18px;border:1px solid var(--line);border-radius:12px;background:var(--surface);font-size:14px}
.sources b{display:block;margin-bottom:4px}.sources ul{margin:0;padding-left:18px}
table{width:100%;border-collapse:collapse;font-variant-numeric:tabular-nums;font-size:14.5px}
th{text-align:left;font-weight:600;color:var(--mute);border-bottom:1px solid var(--line);padding:8px 6px;font-size:13px}
td{border-bottom:1px solid var(--line);padding:9px 6px}td.n,th.n{text-align:right;white-space:nowrap}
.faq details{border-bottom:1px solid var(--line);padding:0}
.faq summary{cursor:pointer;font-weight:600;list-style:none;display:flex;justify-content:space-between;align-items:center;gap:12px;padding:12px 0;min-height:44px}
.faq summary::after{content:"+";color:var(--mute);font-size:20px;line-height:1}
.faq details[open] summary::after{content:"–"}
.faq details p{margin:0 0 14px;color:var(--mute)}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:10px}
.card{display:flex;gap:12px;align-items:flex-start;background:var(--surface);border:1px solid var(--line);border-radius:12px;padding:14px;text-decoration:none;color:var(--ink);transition:border-color .2s,box-shadow .2s}
.card:hover{border-color:light-dark(#c9c9c3,#44474e);box-shadow:0 4px 14px -8px rgba(0,0,0,.2)}
.card .ic{flex:none;display:grid;place-items:center;width:38px;height:38px;border-radius:10px;background:var(--soft);color:var(--gold-ink)}
.card .ic svg{width:20px;height:20px}
.card b{display:block;font-size:15.5px;font-weight:650;line-height:1.3;margin-bottom:2px}.card span{font-size:13.5px;color:var(--mute);line-height:1.4}
.tag{display:inline-block;font-size:11.5px;font-weight:700;color:#15171a;background:var(--gold);border-radius:6px;padding:1px 6px;margin-left:6px;vertical-align:2px}
.group-title{font-size:19px;font-weight:700;margin:34px 0 12px}
.hero{padding:40px 0 10px}
.hero h1{font-size:clamp(30px,5vw,44px)}
.hero .search{max-width:620px;margin-top:18px}.hero .search input{min-height:54px;font-size:17px;border-radius:12px;padding-left:44px;background:var(--surface)}
.hero .search svg{left:15px;width:18px;height:18px}
.chips{display:flex;flex-wrap:wrap;gap:8px;margin-top:14px}
.chips a{font-size:14px;padding:6px 12px;border-radius:999px;border:1px solid var(--line);background:var(--surface);color:var(--ink);text-decoration:none}
.related{margin-top:44px}.related ul{padding-left:20px}
.stall{margin:32px 0;border:1px dashed var(--line);border-radius:12px;padding:10px 14px 14px;background:transparent}
.stall-in{display:block}
.stall-label{font-size:11.5px;letter-spacing:.02em;color:var(--mute);margin-bottom:6px}
.stall-body{min-height:70px;display:grid;place-items:center}
.stall:has(ins[data-ad-status=unfilled]){display:none}
.house{display:grid;gap:2px;text-align:center;padding:6px}
.house b{font-weight:650;font-size:15px}.house span{font-size:13.5px;color:var(--mute)}
.share{display:flex;flex-wrap:wrap;align-items:center;gap:8px;margin:14px 0 0}
.share>span{font-size:13.5px;color:var(--mute);margin-right:4px}
.share a,.share button{display:inline-flex;align-items:center;gap:7px;min-height:40px;padding:0 14px;border-radius:10px;border:1px solid var(--line);background:var(--surface);color:var(--ink);font:600 14px var(--body);text-decoration:none;cursor:pointer}
.share .wa{background:#25d366;border-color:#25d366;color:#07301a}
.share svg{width:17px;height:17px}
.fb{display:flex;flex-wrap:wrap;align-items:center;gap:8px;margin-top:22px;font-size:14px;color:var(--mute)}
.install{display:none}.install.show{display:flex}
footer.site{margin-top:64px;padding:28px 0 40px;color:var(--mute);font-size:14px;border-top:1px solid var(--line);background:var(--surface)}
footer.site nav{display:flex;flex-wrap:wrap;gap:4px 18px;margin-bottom:10px}footer.site a{color:var(--mute)}
.scroll{overflow-x:auto}
@media(max-width:760px){.tool{grid-template-columns:minmax(0,1fr)}.result{border-left:0;border-top:1px solid var(--line)}header nav{display:none}.search{order:3;flex-basis:100%;max-width:none}}
@media(max-width:600px){table{font-size:13px}.stack thead{display:none}.stack tr{display:grid;padding-block:10px}.stack td{display:flow-root;border:0;padding:3px 0;padding-inline-start:8em;text-align:start;white-space:normal}.stack td::before{content:attr(data-l);float:inline-start;width:7.5em;margin-inline-start:-8em;color:var(--mute)}.stack td:empty{display:none}.row3{grid-template-columns:minmax(0,1fr) minmax(0,1fr)}}
@media(max-width:420px){.row2{grid-template-columns:minmax(0,1fr)}}
@media print{header.top,footer.site,.stall,.share,.fb,.related,.faq,.install{display:none!important}.tool{box-shadow:none}body{background:#fff}}

/* ---- Motion & ambience ---- */
@view-transition{navigation:auto}
::view-transition-old(root){animation:vt-out .22s ease both}::view-transition-new(root){animation:vt-in .32s cubic-bezier(.2,.7,.2,1) both}
@keyframes vt-out{to{opacity:0;transform:translateY(-6px)}}@keyframes vt-in{from{opacity:0;transform:translateY(8px)}}
body::before,body::after{content:"";position:fixed;z-index:-1;pointer-events:none;border-radius:50%;will-change:transform}
body::before{width:72vmax;height:72vmax;left:-22vmax;top:-30vmax;background:radial-gradient(closest-side,light-dark(rgba(245,195,0,.30),rgba(245,195,0,.13)),transparent 72%);animation:drift-a 38s ease-in-out infinite alternate}
body::after{width:64vmax;height:64vmax;right:-24vmax;top:8vmax;background:radial-gradient(closest-side,light-dark(rgba(120,150,255,.22),rgba(110,140,255,.13)),transparent 72%);animation:drift-b 46s ease-in-out infinite alternate}
@keyframes drift-a{0%{transform:translate3d(0,0,0) scale(1)}50%{transform:translate3d(14vmax,8vmax,0) scale(1.12)}100%{transform:translate3d(4vmax,18vmax,0) scale(.95)}}
@keyframes drift-b{0%{transform:translate3d(0,0,0) scale(1)}50%{transform:translate3d(-12vmax,14vmax,0) scale(.92)}100%{transform:translate3d(-4vmax,-6vmax,0) scale(1.1)}}
.hero{position:relative}
.hero::before{content:"";position:absolute;inset:-40px 0 0;z-index:-1;pointer-events:none;background-image:radial-gradient(light-dark(rgba(21,23,26,.10),rgba(255,255,255,.08)) 1px,transparent 1.4px);background-size:22px 22px;-webkit-mask-image:radial-gradient(ellipse 60% 70% at 30% 30%,#000 10%,transparent 70%);mask-image:radial-gradient(ellipse 60% 70% at 30% 30%,#000 10%,transparent 70%);animation:grid-pan 60s linear infinite}
@keyframes grid-pan{to{background-position:220px 110px}}
.hero h1,.hero .lede,.hero .search,.hero .chips{animation:rise .7s cubic-bezier(.2,.7,.2,1) both}
.hero .lede{animation-delay:.08s}.hero .search{animation-delay:.16s}.hero .chips{animation-delay:.24s}
@keyframes rise{from{opacity:0;transform:translateY(14px)}}
.hero h1 em{font-style:normal;background:linear-gradient(90deg,var(--ink) 0%,var(--gold-ink) 45%,var(--ink) 90%);background-size:220% 100%;-webkit-background-clip:text;background-clip:text;color:transparent;animation:sheen 7s ease-in-out infinite}
@keyframes sheen{0%,100%{background-position:100% 0}50%{background-position:0 0}}
html.js .rv{opacity:0;transform:translateY(16px);transition:opacity .6s cubic-bezier(.2,.7,.2,1),transform .6s cubic-bezier(.2,.7,.2,1);transition-delay:var(--d,0s)}
html.js .rv.in{opacity:1;transform:none}
.card{transition:transform .25s cubic-bezier(.2,.7,.2,1),border-color .25s,box-shadow .25s,background .25s}
.card:hover{transform:translateY(-3px);border-color:light-dark(rgba(245,195,0,.65),rgba(245,195,0,.45));box-shadow:0 14px 30px -18px rgba(16,24,40,.35),0 0 0 3px light-dark(rgba(245,195,0,.12),rgba(245,195,0,.08))}
.card .ic{transition:background .25s,color .25s,transform .35s cubic-bezier(.2,.7,.2,1)}
.card:hover .ic{background:var(--gold);color:#15171a;transform:rotate(-6deg) scale(1.06)}
.btn{transition:transform .18s,box-shadow .2s,background .2s,border-color .2s;position:relative;overflow:hidden}
.btn:hover{transform:translateY(-1px);box-shadow:0 6px 16px -10px rgba(16,24,40,.45)}.btn:active{transform:translateY(0) scale(.98)}
.btn.primary::after{content:"";position:absolute;inset:0;background:linear-gradient(110deg,transparent 30%,rgba(255,255,255,.55) 50%,transparent 70%);transform:translateX(-120%);transition:transform .7s ease}
.btn.primary:hover::after{transform:translateX(120%)}
.chips a{transition:transform .2s,border-color .2s,background .2s}.chips a:hover{transform:translateY(-2px);border-color:var(--gold)}
.tool{transition:box-shadow .35s,border-color .35s}
.tool:focus-within{border-color:light-dark(rgba(245,195,0,.6),rgba(245,195,0,.4));box-shadow:0 18px 40px -26px rgba(16,24,40,.45),0 0 0 4px light-dark(rgba(245,195,0,.10),rgba(245,195,0,.07))}
.result{position:relative}.result::before{content:"";position:absolute;left:0;right:0;top:0;height:3px;background:linear-gradient(90deg,transparent,var(--gold),transparent);opacity:.8}
input,select{transition:border-color .2s,box-shadow .2s,background .2s}
header.top{transition:box-shadow .3s,background .3s}header.top.scrolled{box-shadow:0 8px 24px -18px rgba(16,24,40,.5)}
details{transition:background .2s}details[open] summary~*{animation:rise .35s cubic-bezier(.2,.7,.2,1) both}

/* ---- Add to home screen guide ---- */
.a2hs{position:fixed;inset:0;z-index:100;background:rgba(10,12,16,.55);display:flex;align-items:flex-end;justify-content:center;padding:16px;animation:rise .25s ease both}
.a2hs-in{position:relative;width:100%;max-width:440px;background:var(--surface);color:var(--ink);border-radius:20px;padding:22px 22px 18px;box-shadow:0 30px 60px -20px rgba(0,0,0,.5)}
.a2hs-in .t{display:block;font-size:19px;margin:0 30px 10px 0}
.a2hs-in ol{margin:0;padding-left:22px;display:grid;gap:10px;font-size:16px;line-height:1.45}
.a2hs-in .x{position:absolute;right:12px;top:10px;border:0;background:none;font-size:26px;color:var(--mute);cursor:pointer;padding:4px 10px}
.a2hs-in .arrow{text-align:center;font-size:34px;color:var(--gold-ink);margin-top:10px;animation:fl 1.4s ease-in-out infinite}
@media(min-width:700px){.a2hs{align-items:center}}

/* ---- Language switcher ---- */
.lang{position:relative}
.lang summary{list-style:none;display:flex;align-items:center;gap:7px;cursor:pointer;padding:7px 12px;border:1px solid var(--line);border-radius:999px;font-weight:600;font-size:14px;color:var(--ink);background:var(--surface);user-select:none}
.lang summary::-webkit-details-marker{display:none}
.lang summary{min-height:40px}
.tool details>summary{cursor:pointer;padding:11px 0;font-weight:600}
.lang summary svg{width:17px;height:17px;color:var(--gold-ink)}
.lang summary:hover,.lang[open] summary{border-color:var(--gold)}
.lang-menu{position:absolute;right:0;top:calc(100% + 8px);z-index:50;min-width:170px;padding:6px;background:var(--surface);border:1px solid var(--line);border-radius:12px;box-shadow:0 18px 40px -20px rgba(16,24,40,.45);display:grid}
.lang-menu a{padding:9px 12px;border-radius:8px;color:var(--ink);text-decoration:none;font-weight:550}
.lang-menu a:hover{background:var(--soft)}.lang-menu a[aria-current]{background:light-dark(rgba(245,195,0,.16),rgba(245,195,0,.12));font-weight:700}
@media(max-width:760px){.lang{margin-left:auto}.lang summary{padding:6px 10px;font-size:13px}}
.langbar{background:light-dark(#fff7d6,#2a2610);border-bottom:1px solid light-dark(rgba(245,195,0,.5),rgba(245,195,0,.25));font-size:15px}
.langbar .wrap{display:flex;align-items:center;gap:10px 14px;flex-wrap:wrap;padding-block:9px}
.langbar a.go{font-weight:700;color:var(--ink);background:var(--gold);padding:6px 14px;border-radius:999px;text-decoration:none}
.langbar button{margin-left:auto;background:none;border:0;font-size:20px;line-height:1;color:var(--mute);cursor:pointer;padding:4px 8px}
.langrow{display:flex;align-items:center;flex-wrap:wrap;gap:8px;margin-top:18px;font-size:14px;color:var(--mute)}
.langrow svg{width:18px;height:18px;color:var(--gold-ink)}
.langrow a{padding:6px 14px;border-radius:999px;border:1px solid var(--line);background:var(--surface);color:var(--ink);text-decoration:none;font-weight:600;font-size:15px;transition:transform .2s,border-color .2s}
.langrow a:hover{transform:translateY(-2px);border-color:var(--gold)}

/* ---- Desktop layout: wider page, two-column hero with animated art ---- */
@media(min-width:1280px){.wrap{max-width:1320px}}
@media(min-width:1600px){.wrap{max-width:1440px}.grid{grid-template-columns:repeat(4,minmax(0,1fr))}}
.hero-art{display:none}
@media(min-width:1000px){
 .hero.split{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,.85fr);gap:40px;align-items:center;padding:56px 0 28px}
 .hero.split .hero-art{display:block;position:relative;width:100%;max-width:520px;justify-self:end;aspect-ratio:46/40;animation:rise .9s .2s cubic-bezier(.2,.7,.2,1) both}
 .hero.split .hero-art svg{width:100%;height:100%;overflow:visible;filter:drop-shadow(0 18px 22px rgba(16,24,40,.16))}
 .hero.split h1{font-size:clamp(40px,3.6vw,56px);line-height:1.06}
}
.hero-art .pl{transition:transform .5s cubic-bezier(.2,.7,.2,1);transform-box:fill-box}
.hero-art .f1{animation:fl 7s ease-in-out infinite}.hero-art .f2{animation:fl 8.5s -2s ease-in-out infinite}.hero-art .f3{animation:fl 6.2s -4s ease-in-out infinite}.hero-art .f4{animation:fl 9s -1s ease-in-out infinite}
@keyframes fl{0%,100%{transform:translateY(0)}50%{transform:translateY(-12px)}}
.hero-art .draw{stroke-dasharray:420;stroke-dashoffset:420;animation:draw 5s 1s ease-in-out infinite}
@keyframes draw{0%{stroke-dashoffset:420}45%,80%{stroke-dashoffset:0}100%{stroke-dashoffset:-420}}
.hero-art .bar{transform-box:fill-box;transform-origin:bottom;animation:bar 4s ease-in-out infinite}
.hero-art .bar:nth-of-type(2){animation-delay:-.8s}.hero-art .bar:nth-of-type(3){animation-delay:-1.6s}.hero-art .bar:nth-of-type(4){animation-delay:-2.4s}
@keyframes bar{0%,100%{transform:scaleY(.55)}50%{transform:scaleY(1)}}
.hero-art .coin{transform-box:fill-box;transform-origin:center;animation:coin 3.2s ease-in-out infinite}
@keyframes coin{0%,100%{transform:translateY(0) scaleX(1)}40%{transform:translateY(-26px) scaleX(.2)}60%{transform:translateY(-26px) scaleX(1)}}
.hero-art .pulse{transform-box:fill-box;transform-origin:center;animation:pulse 3s ease-in-out infinite}
@keyframes pulse{0%,100%{transform:scale(1)}50%{transform:scale(1.08)}}
.hero-art .spin{transform-box:view-box;transform-origin:230px 200px;animation:spin 40s linear infinite}
@keyframes spin{to{transform:rotate(360deg)}}
.hero-art .blink{animation:blink 1.1s steps(1) infinite}@keyframes blink{50%{opacity:0}}
.hero-art .key{transition:fill .2s}.hero-art .key.on{fill:var(--gold)}
.bgfx{position:fixed;inset:0;z-index:-1;pointer-events:none;overflow:hidden}
.bgfx span{position:absolute;bottom:-60px;font:600 var(--s,28px)/1 Inter,system-ui,sans-serif;color:light-dark(rgba(21,23,26,.07),rgba(255,255,255,.06));animation:up var(--t,60s) linear infinite;animation-delay:var(--dl,0s)}
@keyframes up{to{transform:translate3d(var(--x,0),-115vh,0) rotate(var(--r,40deg))}}



/* ---- Social links ---- */
.social{display:flex;flex-wrap:wrap;gap:8px}
.social a{display:inline-flex;align-items:center;gap:8px;padding:8px 14px;border-radius:999px;border:1px solid var(--line);background:var(--surface);color:var(--ink)!important;text-decoration:none;font-weight:650;font-size:14px;transition:transform .2s,border-color .2s,box-shadow .2s}
.social a svg{width:18px;height:18px}
.social a.ig svg{color:#d6297a}.social a.yt svg{color:#e5251b}
.social a:hover{transform:translateY(-2px);border-color:var(--gold);box-shadow:0 8px 18px -12px rgba(16,24,40,.45)}
.follow{display:flex;align-items:center;flex-wrap:wrap;gap:10px 14px;margin:6px 0 14px}.follow>span{font-weight:650;color:var(--ink)}
.hero .social{margin-top:16px;animation:rise .7s .32s cubic-bezier(.2,.7,.2,1) both}
/* ---- Premium first screen ---- */
.ticker{position:relative;overflow:hidden;margin:26px 0 4px;border-block:1px solid var(--line);background:light-dark(rgba(255,255,255,.55),rgba(255,255,255,.03));-webkit-mask-image:linear-gradient(90deg,transparent,#000 8%,#000 92%,transparent);mask-image:linear-gradient(90deg,transparent,#000 8%,#000 92%,transparent)}
.ticker .tk{display:flex;width:max-content;gap:0;animation:tk 32s linear infinite}
.ticker span{display:inline-flex;align-items:center;gap:10px;padding:12px 26px;font-weight:650;font-size:15px;white-space:nowrap;color:var(--ink)}
.ticker span::before{content:"";width:8px;height:8px;border-radius:50%;background:var(--gold);box-shadow:0 0 0 4px light-dark(rgba(245,195,0,.18),rgba(245,195,0,.12))}
@keyframes tk{to{transform:translateX(-50%)}}
.hero.split::after{content:"";position:absolute;z-index:-1;pointer-events:none;inset:10px -20px 0;border-radius:32px;background:linear-gradient(135deg,light-dark(rgba(255,255,255,.75),rgba(255,255,255,.04)),light-dark(rgba(255,247,214,.55),rgba(245,195,0,.05)));border:1px solid light-dark(rgba(245,195,0,.25),rgba(245,195,0,.12));box-shadow:0 30px 60px -40px rgba(16,24,40,.35)}
@media(max-width:999px){
 .hero.split{display:flex;flex-direction:column;padding:22px 0 8px}
 .hero.split::after{inset:4px -10px 0;height:auto;border-radius:24px}
 .hero.split .hero-art{display:block;order:-1;width:min(78vw,300px);aspect-ratio:46/40;margin:2px auto 6px;animation:rise .8s cubic-bezier(.2,.7,.2,1) both}
 .hero.split .hero-art svg{width:100%;height:100%;overflow:visible;filter:drop-shadow(0 14px 18px rgba(16,24,40,.18))}
 .hero.split .hero-art{width:min(56vw,300px)} /* phones: smaller art so the search box sits higher on the first screen */
 .hero.split .hero-txt{padding:0 6px}
 .hero.split h1{font-size:clamp(28px,7.4vw,38px);line-height:1.1;text-align:center}
 .hero.split .lede{text-align:center}
 .hero.split .chips,.hero.split .social,.hero.split .langrow{justify-content:center}
 .card:active{transform:scale(.97);border-color:var(--gold)}
 .bgfx span{color:light-dark(rgba(21,23,26,.06),rgba(255,255,255,.05))}
}
@media(max-width:899px){.bgfx{display:block}}
@media(prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
@media(prefers-reduced-motion:reduce){html.js .rv{opacity:1;transform:none}::view-transition-old(root),::view-transition-new(root){animation:none}}

/* ---- Winter theme: December to February only (built by site.js) ---- */
.snow,.snowpile{position:fixed;left:0;width:100%;pointer-events:none}
.snow{top:0;height:100%;z-index:-1}
.snowpile{bottom:0;height:200px;z-index:15;transition:opacity .4s}
.snow-btn{border:1px solid var(--line);background:var(--surface);color:var(--ink);border-radius:999px;padding:7px 14px;font:600 13px/1.3 var(--body);cursor:pointer;margin:12px 8px 0 0}
.snow-chip{position:fixed;left:50%;bottom:92px;transform:translateX(-50%);z-index:16;margin:0;padding:10px 16px;white-space:nowrap;box-shadow:0 10px 26px -12px rgba(16,24,40,.55)}
footer.site{padding-bottom:84px}
@media print{.snow,.snowpile,.snow-btn{display:none!important}}
"""

JS = r"""// Shared helpers: formatting, remembered inputs, year.
(() => {
  document.documentElement.classList.add('js');
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const h = document.querySelector('header.top');
  const onScroll = () => h && h.classList.toggle('scrolled', scrollY > 8);
  addEventListener('scroll', onScroll, { passive: true }); onScroll();
  if (!reduce) {
  // Desktop ambience: drifting math symbols and parallax hero art
  {
    const fx = document.createElement('div'); fx.className = 'bgfx'; fx.setAttribute('aria-hidden', 'true');
    const sy = ['%', '+', '÷', '×', '=', '∑', '$', '€', '₹', '¥', '£', '√', 'π', '%', '+', '−', '∞', '¢'];
    (innerWidth < 900 ? sy.slice(0, 9) : sy).forEach((c, i) => { const e = document.createElement('span'); e.textContent = c;
      e.style.cssText = `left:${(i * 53 + 7) % 100}vw;--s:${18 + (i * 7) % 26}px;--t:${45 + (i * 11) % 40}s;--dl:-${(i * 13) % 60}s;--x:${((i % 5) - 2) * 6}vw;--r:${((i % 7) - 3) * 30}deg`;
      fx.appendChild(e); });
    document.body.appendChild(fx);
    const art = document.querySelector('.hero-art');
    if (art) {
      const ls = [...art.querySelectorAll('.pl')];
      addEventListener('pointermove', e => { const x = e.clientX / innerWidth - .5, y = e.clientY / innerHeight - .5;
        ls.forEach(l => { const d = +l.dataset.d || 10; l.style.transform = `translate(${x * d}px,${y * d}px)`; }); }, { passive: true });
      const keys = [...art.querySelectorAll('.key')]; let k = 0;
      setInterval(() => { keys.forEach(x => x.classList.remove('on')); if (keys.length) keys[(k = (k * 7 + 3) % keys.length)].classList.add('on'); }, 650);
    }
  }
  }
  if (reduce || !('IntersectionObserver' in window)) return;
  const els = [...document.querySelectorAll('main .grid > *, main .tool, main .group-title, main article > h2, main article > h3, main .faq, main .stall, main .related > h2, main .install, main .share')];
  els.forEach(el => { el.classList.add('rv'); const g = el.parentElement; if (g && g.classList.contains('grid')) el.style.setProperty('--d', (([...g.children].indexOf(el) % 3) * 0.07) + 's'); });
  const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }), { rootMargin: '0px 0px -8% 0px', threshold: 0.05 });
  els.forEach(el => { const r = el.getBoundingClientRect(); if (r.top < innerHeight) el.classList.add('in'); else io.observe(el); });
})();
(() => {
  document.addEventListener('click', e => { document.querySelectorAll('details.lang[open]').forEach(d => { if (!d.contains(e.target)) d.removeAttribute('open'); }); });
  const L = document.documentElement.lang;
  const M = { hi: ['यह पेज हिन्दी में भी उपलब्ध है।', 'हिन्दी में खोलें'], zh: ['本页面有中文版。', '切换到中文'], ru: ['Эта страница есть на русском языке.', 'Открыть на русском'], ml: ['ഈ പേജ് മലയാളത്തിലും ലഭ്യമാണ്.', 'മലയാളത്തിൽ തുറക്കുക'] };
  let seen = '';
  try { seen = localStorage.getItem('calcsouq:langbar') || ''; } catch (e) {}
  const pref = (navigator.languages || [navigator.language || '']).map(x => String(x).slice(0, 2).toLowerCase());
  const c = pref.find(x => M[x]);
  if (!c || c === L || seen === c || (L !== 'en' && pref[0] === L)) return;
  const alt = document.querySelector(`link[rel="alternate"][hreflang="${c}"]`);
  const href = alt ? new URL(alt.href).pathname : '/' + c + '/';
  const bar = document.createElement('div'); bar.className = 'langbar'; bar.lang = c;
  bar.innerHTML = `<div class="wrap"><span>🌐 ${M[c][0]}</span><a class="go" href="${href}">${M[c][1]} →</a><button type="button" aria-label="Close">×</button></div>`;
  bar.querySelector('button').onclick = () => { bar.remove(); try { localStorage.setItem('calcsouq:langbar', c); } catch (e) {} };
  const h = document.querySelector('header.top'); if (h) h.after(bar);
})();
window.F = (n, d = 2) => (Number.isFinite(n) ? n : 0).toLocaleString('en-IN', { minimumFractionDigits: d, maximumFractionDigits: d });
window.FX = (n, d = 2) => (Number.isFinite(n) ? n : 0).toLocaleString('en-US', { minimumFractionDigits: d, maximumFractionDigits: d });
window.$ = id => document.getElementById(id);
window.V = id => parseFloat(String($(id).value).replace(/,/g, '')) || 0;
(() => {
  const key = 'calcsouq:' + location.pathname;
  let saved = {};
  try { saved = JSON.parse(localStorage.getItem(key) || '{}'); } catch (e) {}
  document.querySelectorAll('.inputs input, .inputs select').forEach(el => {
    if (el.id && saved[el.id] != null) { if (el.type === 'checkbox') el.checked = saved[el.id]; else el.value = saved[el.id]; }
    el.addEventListener('input', () => {
      saved[el.id] = el.type === 'checkbox' ? el.checked : el.value;
      try { localStorage.setItem(key, JSON.stringify(saved)); } catch (e) {}
    });
  });
  window.seg = (groupId, onChange) => {
    const g = $(groupId), btns = [...g.querySelectorAll('button')];
    let v = saved[groupId] || btns.find(b => b.getAttribute('aria-pressed') === 'true').dataset.v;
    const set = val => { v = val; btns.forEach(b => b.setAttribute('aria-pressed', b.dataset.v === v)); saved[groupId] = v; try { localStorage.setItem(key, JSON.stringify(saved)); } catch (e) {} onChange(v); };
    btns.forEach(b => b.addEventListener('click', () => set(b.dataset.v)));
    btns.forEach(b => b.setAttribute('aria-pressed', b.dataset.v === v));
    return () => v;
  };
  document.querySelectorAll('.yr').forEach(e => e.textContent = new Date().getFullYear());
  // result numbers glide in when they change
  const bigObs = new MutationObserver(ms => ms.forEach(m => { const el = m.target.nodeType === 1 ? m.target.closest('.big') : m.target.parentElement && m.target.parentElement.closest('.big'); if (el) { el.classList.remove('pop'); void el.offsetWidth; el.classList.add('pop'); } }));
  document.querySelectorAll('.big').forEach(b => bigObs.observe(b, { childList: true, characterData: true, subtree: true }));
  // label table cells for the stacked phone layout
  const label = () => document.querySelectorAll('.stack').forEach(t => { const h = [...t.querySelectorAll('thead th')].map(x => x.textContent); t.querySelectorAll('tbody tr').forEach(r => [...r.cells].forEach((c, i) => c.dataset.l = h[i] || '')); });
  label(); const stackObs = new MutationObserver(label); document.querySelectorAll('.stack tbody').forEach(b => stackObs.observe(b, { childList: true }));
  // share bar: WhatsApp, native share, copy link
  const shareText = () => { const h = document.querySelector('h1'), b = document.querySelector('.big'), l = document.querySelector('.big-label');
    return (b && b.textContent.trim() && b.textContent.trim() !== '—' ? `${h ? h.textContent.trim() : 'CalcSouq'}: ${l ? l.textContent.trim() + ' ' : ''}${b.textContent.trim()}. Try yours: ` : `${document.title}: `) + location.origin + location.pathname; };
  const wa = document.querySelector('.share .wa');
  const syncWa = () => { if (wa) wa.href = 'https://wa.me/?text=' + encodeURIComponent(shareText()); };
  syncWa(); const waObs = new MutationObserver(syncWa); document.querySelectorAll('.big').forEach(b => waObs.observe(b, { childList: true, characterData: true, subtree: true }));
  const nat = document.querySelector('.share .native');
  if (nat) { if (!navigator.share) nat.hidden = true; nat.addEventListener('click', () => navigator.share({ title: document.title, text: shareText(), url: location.href }).catch(() => {})); }
  const cp = document.querySelector('.share .copy');
  if (cp) cp.addEventListener('click', () => { (navigator.clipboard ? navigator.clipboard.writeText(location.href) : Promise.reject()).then(() => { cp.lastChild.textContent = 'Link copied'; setTimeout(() => cp.lastChild.textContent = 'Copy link', 1800); }).catch(() => { cp.lastChild.textContent = location.href; }); });
  // installable app
  if ('serviceWorker' in navigator && location.protocol === 'https:') navigator.serviceWorker.register('/sw.js').catch(() => {});
  let deferred; const ib = document.querySelector('.install');
  const ua = navigator.userAgent;
  const isIOS = /iphone|ipad|ipod/i.test(ua) || (navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1);
  const standalone = navigator.standalone || matchMedia('(display-mode: standalone)').matches;
  const inApp = /FBAN|FBAV|Instagram|Line\/|Twitter|LinkedInApp|Snapchat|musical_ly|TikTok|GSA\//i.test(ua);
  const otherIOS = /CriOS|FxiOS|EdgiOS/i.test(ua);
  const SHARE = '<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true" style="vertical-align:-5px"><path d="M12 3v12M7.5 7.5 12 3l4.5 4.5M5 11v8a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2v-8" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>';
  function sheet() {
    let steps, title = 'Add CalcSouq to your home screen';
    if (isIOS && inApp) steps = ['Tap <b>•••</b> or <b>⋯</b> at the top right of this screen.', 'Choose <b>Open in browser</b> (or <b>Open in Safari</b>).', 'In Safari, tap ' + SHARE + ' <b>Share</b>, then <b>Add to Home Screen</b>.'];
    else if (isIOS && otherIOS) steps = ['Tap ' + SHARE + ' <b>Share</b> in the address bar.', 'Tap <b>Add to Home Screen</b>. (If you don’t see it, open this page in Safari.)', 'Tap <b>Add</b>.'];
    else if (isIOS) steps = ['Tap ' + SHARE + ' <b>Share</b> at the bottom of Safari (top right on iPad).', 'Scroll down and tap <b>Add to Home Screen</b>.', 'Tap <b>Add</b>. CalcSouq now opens like an app.'];
    else steps = ['Open your browser menu <b>⋮</b>.', 'Tap <b>Install app</b> or <b>Add to Home screen</b>.', 'Confirm. CalcSouq now opens like an app.'];
    const bg = document.createElement('div'); bg.className = 'a2hs';
    bg.innerHTML = `<div class="a2hs-in" role="dialog" aria-modal="true" aria-label="${title}"><button type="button" class="x" aria-label="Close">×</button><b class="t">${title}</b><ol>${steps.map(x => `<li>${x}</li>`).join('')}</ol>${isIOS && !inApp && !otherIOS && !/ipad/i.test(ua) && navigator.maxTouchPoints > 0 ? '<div class="arrow">↓</div>' : ''}</div>`;
    const close = () => bg.remove(); bg.addEventListener('click', e => { if (e.target === bg || e.target.classList.contains('x')) close(); });
    document.body.appendChild(bg);
  }
  window.addEventListener('beforeinstallprompt', e => { e.preventDefault(); deferred = e; if (ib && !standalone) ib.classList.add('show'); });
  if (ib) {
    if (standalone) ib.classList.remove('show');
    else if (isIOS) { ib.classList.add('show'); const b = ib.querySelector('button'); b.hidden = false; b.textContent = 'How to add'; }
    ib.querySelector('button').addEventListener('click', () => { if (deferred) { deferred.prompt(); deferred.userChoice.finally(() => { deferred = null; ib.classList.remove('show'); }); } else sheet(); });
  }
  // site search (index built at deploy time)
  let IDX = null; const esc = x => String(x).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const load = () => IDX ? Promise.resolve(IDX) : fetch('/search-index.json').then(r => r.json()).then(j => (IDX = j));
  document.querySelectorAll('.search').forEach(box => {
    const inp = box.querySelector('input'), res = box.querySelector('.results'); let sel = 0;
    const run = () => load().then(ix => {
      const q = inp.value.trim().toLowerCase(); if (!q) { res.classList.remove('open'); return; }
      const ws = q.split(/\s+/);
      // rank: word-start match in the title > inside the title > word-start in keywords > anywhere; prefer pages in the current language
      const L = (document.documentElement.lang || 'en').slice(0, 2), other = /^\/(hi|zh|ru|ml)\//;
      const ws0 = ws.map(w => new RegExp('(^|[^a-z0-9])' + w.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')));
      const hits = ix.map(it => { const t = it.t.toLowerCase(), hay = (it.t + ' ' + it.k + ' ' + it.d).toLowerCase(); let sc = 0;
          for (let i = 0; i < ws.length; i++) { const w = ws[i]; if (!hay.includes(w)) return null; sc += ws0[i].test(t) ? 6 : t.includes(w) ? 2 : ws0[i].test(hay) ? 2 : 1; }
          const inLang = L === 'en' ? !other.test(it.u) : it.u.startsWith('/' + L + '/');
          return [sc + (it.c === 'Calculator' ? 1 : 0) + (inLang ? 2 : 0), it]; })
        .filter(Boolean).sort((a, b) => b[0] - a[0]).slice(0, 8).map(x => x[1]);
      sel = 0;
      res.innerHTML = hits.length ? hits.map((h, i) => `<a href="${h.u}"${i ? '' : ' class="sel"'}>${esc(h.t)}<small>${h.c} · ${esc(h.d)}</small></a>`).join('') : '<p>No matches. Try "gratuity", "gold", "EMI" or "lot size".</p>';
      res.classList.add('open');
    }).catch(() => {});
    inp.addEventListener('input', run);
    inp.addEventListener('focus', () => { load().catch(() => {}); if (inp.value) run(); });
    inp.addEventListener('keydown', e => {
      const as = [...res.querySelectorAll('a')];
      if ((e.key === 'ArrowDown' || e.key === 'ArrowUp') && as.length) { e.preventDefault(); as[sel] && as[sel].classList.remove('sel'); sel = (sel + (e.key === 'ArrowDown' ? 1 : -1) + as.length) % as.length; as[sel].classList.add('sel'); }
      if (e.key === 'Enter' && as[sel]) { e.preventDefault(); location.href = as[sel].href; }
      if (e.key === 'Escape') res.classList.remove('open');
    });
    document.addEventListener('click', e => { if (!box.contains(e.target)) res.classList.remove('open'); });
  });
  document.querySelectorAll('.print').forEach(b => b.addEventListener('click', () => { try { window.print(); } catch (e) {} }));
  document.querySelectorAll('.fb button').forEach(b => b.addEventListener('click', () => { b.parentElement.innerHTML = 'Thanks for the feedback. Spotted a mistake? Email contact@calcsouq.com.'; }));
})();
// Winter theme, December to February: snow falls, piles up at the bottom of the screen, and slides when the
// phone is tilted or shaken, or when the page is swiped. Off switch in the footer.
(() => {
  if (![11, 0, 1].includes(new Date().getMonth())) return;
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  const KEY = 'calcsouq:snow', get = (st, k) => { try { return window[st].getItem(k); } catch (e) { return null; } }, set = (st, k, v) => { try { window[st].setItem(k, v); } catch (e) {} };
  let on = get('localStorage', KEY) !== 'off', S = null;
  const DM = window.DeviceMotionEvent, ios = /iP(hone|ad|od)/.test(navigator.userAgent) || (/Mac/.test(navigator.platform) && navigator.maxTouchPoints > 1),
    ask = ios && DM && typeof DM.requestPermission === 'function'; // iPhone: tilt needs a tap and a yes. Android does not ask
  const clamp = (v, a, b) => Math.max(a, Math.min(b, v));

  function Snow() {
    const mk = c => { const e = document.createElement('canvas'); e.className = c; e.setAttribute('aria-hidden', 'true'); document.body.appendChild(e); return e; };
    const back = mk('snow'), front = mk('snowpile'), g = back.getContext('2d'), f = front.getContext('2d'), BH = 200, DX = 5;
    let W = 0, H = 0, N = 0, h, u, flakes = [], bits = [], grains = [], dark = false, last = 0, raf = 0, dead = false, frame = 0;
    let tilt = 0, target = 0, push = 0, CAP = 30;
    const flake = y => { const z = Math.random(); return { x: Math.random() * W, y: y === undefined ? Math.random() * H : y, z, r: 1.2 + z * 2.8, v: 34 + z * 62, p: Math.random() * 6.3 }; };
    const mean = () => { let t = 0; for (let i = 0; i < N; i++) t += h[i]; return t / N; };
    const size = () => {
      const w = document.documentElement.clientWidth, hh = innerHeight; if (w === W && hh === H) return;
      const d = Math.min(devicePixelRatio || 1, 2), grew = w !== W, m = N ? mean() : clamp(parseFloat(get('sessionStorage', 'calcsouq:pile')) || 7, 0, 34);
      W = w; H = hh; back.width = W * d; back.height = H * d; front.width = W * d; front.height = BH * d;
      g.setTransform(d, 0, 0, d, 0, 0); f.setTransform(d, 0, 0, d, 0, 0);
      if (!grew) return;
      N = Math.ceil(W / DX); h = new Float32Array(N); u = new Float32Array(N + 1); CAP = W < 700 ? 30 : 36;
      const a = Math.random() * 6; for (let i = 0; i < N; i++) h[i] = Math.max(1, m * (1 + .28 * Math.sin(i / 9 + a) + .16 * Math.sin(i / 3.7 + 2 * a)));
      flakes = Array.from({ length: Math.round(clamp(W * H / 4200, 70, 190)) }, () => flake());
      grains = Array.from({ length: Math.round(W / 6) }, () => ({ x: Math.random() * W, q: Math.random(), s: .6 + Math.random() * 1.1 }));
    };
    const add = (x, m) => { const i = clamp(Math.floor(x / DX), 0, N - 1); h[i] += m * .5; h[Math.max(0, i - 1)] += m * .25; h[Math.min(N - 1, i + 1)] += m * .25; };
    // The pile stays put while the phone is level. Tilted, it breaks loose, slides downhill and pours off the edge of the screen.
    const slide = dt => {
      const G = 2600, F = tilt + push, hold = Math.abs(F) > .1 ? .03 : .3;
      for (let i = 1; i < N; i++) {
        const drive = F - (h[i] - h[i - 1]) / DX;
        if (Math.abs(u[i]) < 6 && Math.abs(drive) < hold) { u[i] = 0; continue; }
        u[i] = clamp((u[i] + G * (drive - (u[i] ? Math.sign(u[i]) : Math.sign(drive)) * hold * .45) * dt) * (1 - 4.2 * dt), -520, 520);
      }
      u[N] = F > .1 ? Math.min(560, Math.max(u[N - 1] * 1.3, F * 700)) : 0; u[0] = F < -.1 ? Math.max(-560, Math.min(u[1] * 1.3, F * 700)) : 0; // open edges
      h[N - 1] -= Math.min(h[N - 1] * .45, u[N] * h[N - 1] * dt / DX); h[0] -= Math.min(h[0] * .45, -u[0] * h[0] * dt / DX);
      for (let i = 1; i < N; i++) { const from = u[i] > 0 ? i - 1 : i, to = u[i] > 0 ? i : i - 1, q = Math.min(h[from] * .45, Math.abs(u[i]) * h[from] * dt / DX); h[from] -= q; h[to] += q; }
    };
    const toss = (amount, vx) => { // a jolt throws loose snow off the top
      const n = Math.min(26, Math.round(amount * 26));
      for (let k = 0; k < n && bits.length < 160; k++) { const x = Math.random() * W, i = clamp(Math.floor(x / DX), 0, N - 1); if (h[i] < 5) continue;
        const m = Math.min(h[i] * .3, 1.6); h[i] -= m; bits.push({ x, y: H - h[i], vx: vx + (Math.random() - .5) * 120, vy: -(70 + Math.random() * 210) * (.5 + amount * .6), r: 1 + Math.random() * 2, m }); }
    };
    const dot = (c, x, y, r) => { c.beginPath(); c.arc(x, y, r, 0, 6.3); c.fill(); };
    const step = t => {
      if (dead) return; raf = requestAnimationFrame(step);
      const dt = Math.min(.12, (t - last) / 1000 || 0); last = t; frame++; // real time, even on a slow phone
      if (frame % 60 === 1) {
        dark = +getComputedStyle(document.body).backgroundColor.match(/\d+/)[0] < 100;
        const ad = [...document.querySelectorAll('ins.adsbygoogle')].some(e => { const r = e.getBoundingClientRect(); return r.height > 20 && r.bottom > H - 90 && r.top < H; });
        front.style.opacity = ad ? 0 : 1; // never cover an advert
        set('sessionStorage', 'calcsouq:pile', mean().toFixed(1));
      }
      tilt += (target - tilt) * Math.min(1, dt * 9); push *= Math.exp(-dt * 5);
      const sub = Math.max(1, Math.ceil(dt / .008)); for (let k = 0; k < sub; k++) slide(dt / sub);
      const m = mean(); if (m > CAP) { const k = CAP / m; for (let i = 0; i < N; i++) h[i] *= k; }
      g.clearRect(0, 0, W, H); f.clearRect(0, 0, W, BH);
      const col = dark ? '232,240,255' : '136,168,214', wind = Math.sin(t / 7000) * 16 + (tilt + push) * 240, top = H - BH;
      for (const q of flakes) {
        q.y += q.v * dt; q.x += (Math.sin(t / 1300 + q.p) * 14 + wind) * (.4 + q.z * .6) * dt;
        if (q.x < -6) q.x = W + 5; else if (q.x > W + 6) q.x = -5;
        if (q.y >= H - h[clamp(Math.floor(q.x / DX), 0, N - 1)]) { add(q.x, q.r * q.r * .75); Object.assign(q, flake(-8)); continue; }
        const c = q.y > top ? f : g; c.fillStyle = `rgba(${col},${.4 + q.z * .5})`; dot(c, q.x, c === f ? q.y - top : q.y, q.r);
      }
      const y = i => BH - Math.min(BH - 4, (h[Math.max(0, i - 1)] + 2 * h[i] + h[Math.min(N - 1, i + 1)]) / 4);
      const line = () => { f.moveTo(0, y(0)); for (let i = 0; i < N - 1; i++) f.quadraticCurveTo((i + .5) * DX, y(i), (i + 1) * DX, (y(i) + y(i + 1)) / 2); f.lineTo(W, y(N - 1)); };
      const gr = f.createLinearGradient(0, BH - 80, 0, BH); gr.addColorStop(0, '#ffffff'); gr.addColorStop(1, dark ? '#b4c8e6' : '#d6e3f5');
      f.save(); f.shadowColor = dark ? 'rgba(170,200,255,.35)' : 'rgba(60,95,150,.42)'; f.shadowBlur = 7; f.shadowOffsetY = -1;
      f.beginPath(); line(); f.lineTo(W, BH + 9); f.lineTo(0, BH + 9); f.closePath(); f.fillStyle = gr; f.fill(); f.restore();
      f.fillStyle = 'rgba(120,152,200,.4)'; // grains ride with the snow, so you can see it move
      for (const a of grains) { const i = clamp(Math.floor(a.x / DX), 0, N - 1); a.x += u[i] * dt; if (a.x < 0 || a.x > W) a.x = Math.random() * W; if (h[i] > 6) dot(f, a.x, BH - h[i] * (.12 + a.q * .68), a.s); }
      bits = bits.filter(b => { b.vy += 620 * dt; b.x += b.vx * dt; b.y += b.vy * dt; if (b.x < 0 || b.x > W) return false; const i = clamp(Math.floor(b.x / DX), 0, N - 1);
        if (b.vy > 0 && b.y >= H - h[i]) { add(b.x, b.m); return false; }
        f.fillStyle = dark ? 'rgba(255,255,255,.95)' : 'rgba(150,180,222,.95)'; dot(f, b.x, b.y - top, b.r); return true; });
    };
    // Phone tilt and shake: sideways pull of gravity along the screen (iPhone reports the opposite sign)
    let prev = 0;
    const motion = e => { const a = e.accelerationIncludingGravity; if (!a || a.x === null) return;
      const s = ios ? 1 : -1, o = ((screen.orientation && screen.orientation.angle) || 0) * Math.PI / 180, x = s * (a.x * Math.cos(o) - a.y * Math.sin(o)) / 9.81;
      target = Math.abs(x) < .13 ? 0 : // a hand is never perfectly level
        clamp(x * 2, -1, 1);
      if (Math.abs(x - prev) > .55) toss(Math.min(1, Math.abs(x - prev)), x * 160); prev = x; };
    // Swiping: sideways finger movement pushes the snow, a fast scroll shakes it
    let tx = null, sy = scrollY, st = 0;
    const move = e => { const p = e.touches ? e.touches[0] : e; if (!e.touches && e.clientY < H - 110) { tx = null; return; } if (tx !== null) push = clamp(push + (p.clientX - tx) / 90, -1.1, 1.1); tx = p.clientX; };
    const up = () => { tx = null; };
    const scroll = () => { const n = performance.now(), d = scrollY - sy, v = d / Math.max(16, n - st); sy = scrollY; st = n;
      if (Math.abs(v) > .5) { toss(Math.min(1, Math.abs(v) / 5), 0); push = clamp(push + (Math.sin(n / 260) >= 0 ? 1 : -1) * Math.min(.22, Math.abs(v) / 14), -1.1, 1.1); } };
    const L = [['resize', size], ['devicemotion', motion], ['touchmove', move], ['touchend', up], ['mousemove', move], ['scroll', scroll]];
    size(); L.forEach(([n, fn]) => addEventListener(n, fn, { passive: true })); raf = requestAnimationFrame(step);
    this.stop = () => { dead = true; cancelAnimationFrame(raf); L.forEach(([n, fn]) => removeEventListener(n, fn)); back.remove(); front.remove(); };
    this.profile = () => Array.from(h);
  }

  const start = () => { if (!S) { S = new Snow(); window.__snow = S; } }, stop = () => { if (S) { S.stop(); S = null; } };
  let chip = null, tiltBtn = null;
  const allow = () => DM.requestPermission().then(r => { set('sessionStorage', 'calcsouq:tilt', r); if (r === 'granted') { if (chip) chip.remove(); if (tiltBtn) tiltBtn.remove(); } else if (chip) chip.remove(); }).catch(() => {});
  const btn = (cls, text, fn) => { const b = document.createElement('button'); b.type = 'button'; b.className = 'snow-btn ' + cls; b.textContent = text; b.addEventListener('click', fn); return b; };
  const foot = document.querySelector('footer.site .wrap');
  if (foot) {
    const lab = () => on ? '❄ Turn snow off' : '❄ Turn snow on';
    const b = btn('snow-toggle', lab(), () => { on = !on; set('localStorage', KEY, on ? 'on' : 'off'); on ? start() : stop(); if (chip) chip.remove(); b.textContent = lab(); });
    foot.appendChild(b);
    if (ask) { tiltBtn = btn('', 'Tilt phone to slide the snow', allow); foot.appendChild(tiltBtn); }
  }
  if (!on) return;
  start();
  if (ask) {
    const t = get('sessionStorage', 'calcsouq:tilt');
    if (t === 'granted') addEventListener('touchend', allow, { once: true }); // already agreed: re-arm on this page
    else if (!t) { chip = btn('snow-chip', '❄ Tap, then tilt your phone', allow); document.body.appendChild(chip); setTimeout(() => chip.remove(), 15000); }
  }
})();
"""

VER = hashlib.md5((CSS + JS).encode()).hexdigest()[:8]

NAV = [("Calculators", "/#calculators"), ("Guides", "/guides/"), ("About", "/about/")]
LANG_UI = [("en", "English", "/"), ("hi", "हिन्दी", "/hi/"), ("zh", "中文", "/zh/"), ("ru", "Русский", "/ru/"), ("ml", "മലയാളം", "/ml/")]
LOCALE = {"en": "en_GB", "hi": "hi_IN", "zh": "zh_CN", "ru": "ru_RU", "ml": "ml_IN"}
GLOBE = '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M3 12h18M12 3c2.6 2.6 3.8 5.6 3.8 9s-1.2 6.4-3.8 9c-2.6-2.6-3.8-5.6-3.8-9S9.4 5.6 12 3z" fill="none" stroke="currentColor" stroke-width="1.8"/></svg>'

def lang_switch(lang, alts):
    m = {l: p for l, p in (alts or []) if l != "x-default"}
    cur = dict((c, n) for c, n, _ in LANG_UI).get(lang, "English")
    items = "".join(f'<a href="{m.get(c, h)}" lang="{c}" hreflang="{c}"' + (' aria-current="true"' if c == lang else '') + f'>{n}</a>' for c, n, h in LANG_UI)
    return f'<details class="lang"><summary title="Language / भाषा / 语言 / Язык">{GLOBE}<span>{cur}</span></summary><div class="lang-menu">{items}</div></details>'


SEARCH = ('<div class="search" role="search"><svg viewBox="0 0 24 24" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" d="M10.5 18a7.5 7.5 0 1 1 0-15 7.5 7.5 0 0 1 0 15zM16 16l5 5"/></svg>'
          '<input type="search" class="q" placeholder="Search calculators and guides" aria-label="Search calculators and guides" autocomplete="off"><div class="results" role="listbox"></div></div>')


def head(cfg, title, desc, path, keywords, jsonld, lang="en", alts=None, noindex=False):
    url = cfg["url"].rstrip("/") + path
    hl = "".join(f'<link rel="alternate" hreflang="{l}" href="{cfg["url"].rstrip("/") + p}">\n' for l, p in (alts or []))
    ads = ""
    if cfg["adsense"] and not noindex:
        ads = ('<meta name="google-adsense-account" content="%s">\n'
               '<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=%s" crossorigin="anonymous"></script>\n'
               % (cfg["adsense"], cfg["adsense"]))
    gsc = '<meta name="google-site-verification" content="%s">\n' % cfg["gsc"] if cfg.get("gsc") else ""
    gsc += '<meta name="yandex-verification" content="%s">\n' % cfg["yandex"] if cfg.get("yandex") else ""
    gsc += '<meta name="msvalidate.01" content="%s">\n' % cfg["bing"] if cfg.get("bing") else ""
    gsc += '<meta name="baidu-site-verification" content="%s">\n' % cfg["baidu"] if cfg.get("baidu") else ""
    for j in jsonld:
        if isinstance(j, dict) and j.get("@type") in ("WebApplication", "WebSite", "Article", "FAQPage"): j.setdefault("inLanguage", lang)
    ld = "".join('<script type="application/ld+json">%s</script>\n' % json.dumps(j, ensure_ascii=False) for j in jsonld)
    e = html.escape
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="keywords" content="{e(keywords)}">
<link rel="canonical" href="{e(url)}">
{hl}<meta name="robots" content="{"noindex,follow" if noindex else "index,follow,max-image-preview:large"}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{SITE_NAME}">
<meta property="og:locale" content="{LOCALE.get(lang, "en_GB")}">{"".join(f'<meta property="og:locale:alternate" content="{LOCALE[l]}">' for l, _ in (alts or []) if l in LOCALE and l != lang)}
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{e(url)}">
<meta property="og:image" content="{cfg["url"].rstrip("/")}/og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#ffffff">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="manifest" href="/manifest.webmanifest">
<link rel="apple-touch-icon" href="/icon-192.png">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="CalcSouq">
{gsc}{ads}<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="preload" as="style" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet" media="print" onload="this.media='all'">
<noscript><link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet"></noscript>
<link rel="stylesheet" href="/assets/site.css?v={VER}">
{ld}</head>
<body>
<header class="top"><div class="wrap">
<a class="logo" href="/" aria-label="CalcSouq home"><i>C</i>CalcSouq</a>
{SEARCH}
<nav aria-label="Main">{''.join(f'<a href="{h}">{n}</a>' for n, h in NAV)}</nav>
{lang_switch(lang, alts)}
</div></header>
"""


AD = {"client": "", "slot": ""}

_n = [0]

def ad(label="Advertisement"):
    _n[0] += 1
    if AD["client"] and AD["slot"]:
        body = (f'<ins class="adsbygoogle" style="display:block;width:100%" data-ad-client="{AD["client"]}" data-ad-slot="{AD["slot"]}" '
                'data-ad-format="auto" data-full-width-responsive="true"></ins><script>(adsbygoogle=window.adsbygoogle||[]).push({});</script>')
    else:
        return ""  # no approved ad unit yet: show nothing rather than an empty "Advertisement" box
    return f'<aside class="stall" aria-label="Advertisement"><div class="stall-in"><div class="stall-label">{label}</div><div class="stall-body">{body}</div></div></aside>'


IG_URL = "https://www.instagram.com/calcsouq/"
YT_URL = "https://www.youtube.com/@calcsouq"
_IG = '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="12" cy="12" r="4.2" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="17.4" cy="6.6" r="1.3" fill="currentColor"/></svg>'
_YT = '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="2" y="5" width="20" height="14" rx="4.5" fill="none" stroke="currentColor" stroke-width="2"/><path d="M10 9l5.2 3L10 15z" fill="currentColor"/></svg>'
SOCIAL = (f'<div class="social"><a class="ig" href="{IG_URL}" target="_blank" rel="noopener me">{_IG}<span>Instagram</span></a>'
          f'<a class="yt" href="{YT_URL}" target="_blank" rel="noopener me">{_YT}<span>YouTube</span></a></div>')


def foot(extra_js=""):
    return f"""<footer class="site"><div class="wrap">
<nav aria-label="Footer"><a href="/#calculators">All calculators</a><a href="/guides/">Guides</a><a href="/templates/">Templates</a><a href="/hi/" lang="hi">हिन्दी</a><a href="/zh/" lang="zh">中文</a><a href="/ru/" lang="ru">Русский</a><a href="/ml/" lang="ml">മലയാളം</a><a href="/about/">About</a><a href="/privacy/">Privacy policy</a><a href="/terms/">Terms</a><a href="/contact/">Contact</a></nav>
<div class="follow"><span>Follow CalcSouq</span>{SOCIAL}</div>
<p>© <span class="yr">2026</span> {SITE_NAME}. Results are estimates for general information, not legal, tax or investment advice. Found a mistake? Email contact@calcsouq.com.</p>
<p class="credit">Developed by paulzn &amp; co</p>
</div></footer>
<script src="/assets/site.js?v={VER}"></script>
{extra_js}
</body>
</html>
"""


def faq_ld(faqs):
    return {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}


def crumbs_ld(cfg, name, path):
    u = cfg["url"].rstrip("/")
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": u + "/"},
        {"@type": "ListItem", "position": 2, "name": name, "item": u + path}]}


def app_ld(cfg, name, desc, path):
    return {"@context": "https://schema.org", "@type": "WebApplication", "name": name, "description": desc,
            "url": cfg["url"].rstrip("/") + path, "applicationCategory": "FinanceApplication",
            "operatingSystem": "Any", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}}


AUTHOR = "Paulson Jose"  # name only, at his request: do not add job title, employer or experience

def article_ld(cfg, title, desc, path):
    return {"@context": "https://schema.org", "@type": "Article", "headline": title[:110], "description": desc,
            "mainEntityOfPage": cfg["url"].rstrip("/") + path, "datePublished": "@@PUB@@", "dateModified": "@@MOD:%Y-%m-%d@@",
            "author": {"@type": "Person", "name": AUTHOR, "url": cfg["url"].rstrip("/") + "/about/"}, "publisher": {"@type": "Organization", "name": SITE_NAME}}


WA_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.1l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8s-.4-.1-.6.1-.7.8-.8 1-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.2-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.1 5.1 0 0 0 1.1 2.7 11.7 11.7 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6a2.7 2.7 0 0 0 1.8-1.2 2.2 2.2 0 0 0 .1-1.3c0-.1-.2-.2-.4-.3z"/></svg>'

def share_bar():
    return ('<div class="share" aria-label="Share"><span>Share your result</span>'
            f'<a class="wa" href="https://wa.me/" rel="noopener">{WA_SVG}WhatsApp</a>'
            '<button type="button" class="native">Share</button>'
            '<button type="button" class="copy"><span hidden></span>Copy link</button>'
            '<button type="button" class="print">Print</button></div>')

def feedback():
    return '<div class="fb">Was this calculator useful? <button type="button" class="btn">Yes</button><button type="button" class="btn">No</button></div>'

ICONS = {
 "photo": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="5" width="18" height="15" rx="2"/><circle cx="12" cy="12.5" r="3.5"/><path d="M8 5l1.5-2h5L16 5"/></svg>',
 "uae": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="7" width="18" height="13" rx="2"/><path d="M8 7V5a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2M3 12h18"/></svg>',
 "trading": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M3 20h18M5 16l4-5 4 3 6-8"/><path d="M15 6h4v4"/></svg>',
 "india": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M3 11l9-7 9 7v9a1 1 0 0 1-1 1h-5v-6H9v6H4a1 1 0 0 1-1-1z"/></svg>',
 "gold": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"><path d="M4 18l2.5-6h11L20 18zM7.5 12L10 6h4l2.5 6"/></svg>',
 "money": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><rect x="2.5" y="6" width="19" height="12" rx="2"/><circle cx="12" cy="12" r="2.6"/><path d="M6 9.5v5M18 9.5v5"/></svg>',
 "guide": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M4 5a2 2 0 0 1 2-2h12v18H6a2 2 0 0 1-2-2z"/><path d="M8 7h6M8 11h6"/></svg>',
 "qr": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/><path d="M14 14h3v3M21 14v.01M14 21h3M21 18v3h-1M17 17v.01"/></svg>',
}


HERO_ART = """<div class="hero-art" aria-hidden="true"><svg viewBox="0 0 460 400" xmlns="http://www.w3.org/2000/svg">
<defs><linearGradient id="hg1" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffd84d"/><stop offset="1" stop-color="#f5c300"/></linearGradient>
</defs>
<g class="spin" opacity=".55"><circle cx="230" cy="200" r="178" fill="none" stroke="var(--line)" stroke-dasharray="2 9"/><circle cx="408" cy="200" r="5" fill="var(--gold)"/><circle cx="52" cy="200" r="4" fill="#8aa0ff"/></g>
<g class="pl" data-d="14"><g class="f2">
 <rect x="268" y="40" width="170" height="120" rx="16" fill="var(--surface)" stroke="var(--line)"/>
 <text x="286" y="66" font-size="12" font-weight="600" fill="var(--mute)" font-family="Inter,sans-serif">Savings growth</text>
 <rect class="bar" x="290" y="112" width="16" height="34" rx="3" fill="#cfd8ff"/><rect class="bar" x="314" y="100" width="16" height="46" rx="3" fill="#b4c2ff"/><rect class="bar" x="338" y="90" width="16" height="56" rx="3" fill="#97abff"/><rect class="bar" x="362" y="76" width="16" height="70" rx="3" fill="url(#hg1)"/>
 <path class="draw" d="M288 120 L320 106 L346 110 L372 86 L416 72" fill="none" stroke="var(--ink)" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>
 <circle cx="416" cy="72" r="4" fill="var(--gold)" stroke="var(--ink)" stroke-width="2"/></g></g>
<g class="pl" data-d="26"><g class="f1">
 <rect x="120" y="88" width="190" height="250" rx="22" fill="#15171a" stroke="rgba(255,255,255,.08)"/>
 <rect x="136" y="104" width="158" height="58" rx="10" fill="#22262b"/>
 <text x="282" y="128" text-anchor="end" font-size="11" fill="#9aa0a6" font-family="Inter,sans-serif">EMI per month</text>
 <text x="282" y="151" text-anchor="end" font-size="22" font-weight="700" fill="#fff" font-family="Inter,sans-serif">12,483.20<tspan class="blink" fill="var(--gold)">|</tspan></text>
 <g font-family="Inter,sans-serif" font-size="15" font-weight="600" text-anchor="middle">
  <rect class="key" x="136" y="176" width="34" height="30" rx="8" fill="#2c3137"/><rect class="key" x="177" y="176" width="34" height="30" rx="8" fill="#2c3137"/><rect class="key" x="218" y="176" width="34" height="30" rx="8" fill="#2c3137"/><rect x="259" y="176" width="35" height="30" rx="8" fill="url(#hg1)"/>
  <rect class="key" x="136" y="214" width="34" height="30" rx="8" fill="#2c3137"/><rect class="key" x="177" y="214" width="34" height="30" rx="8" fill="#2c3137"/><rect class="key" x="218" y="214" width="34" height="30" rx="8" fill="#2c3137"/><rect class="key" x="259" y="214" width="35" height="30" rx="8" fill="#2c3137"/>
  <rect class="key" x="136" y="252" width="34" height="30" rx="8" fill="#2c3137"/><rect class="key" x="177" y="252" width="34" height="30" rx="8" fill="#2c3137"/><rect class="key" x="218" y="252" width="34" height="30" rx="8" fill="#2c3137"/><rect class="key" x="259" y="252" width="35" height="30" rx="8" fill="#2c3137"/>
  <rect class="key" x="136" y="290" width="75" height="30" rx="8" fill="#2c3137"/><rect class="key" x="218" y="290" width="34" height="30" rx="8" fill="#2c3137"/><rect x="259" y="290" width="35" height="30" rx="8" fill="url(#hg1)"/>
  <g fill="#e8eaed"><text x="153" y="196">7</text><text x="194" y="196">8</text><text x="235" y="196">9</text><text x="153" y="234">4</text><text x="194" y="234">5</text><text x="235" y="234">6</text><text x="276" y="234">−</text><text x="153" y="272">1</text><text x="194" y="272">2</text><text x="235" y="272">3</text><text x="276" y="272">+</text><text x="173" y="310">0</text><text x="235" y="310">.</text></g>
  <text x="276" y="196" fill="#15171a">÷</text><text x="276" y="310" fill="#15171a">=</text></g></g></g>
<g class="pl" data-d="18"><g class="f3">
 <rect x="18" y="58" width="104" height="128" rx="14" fill="var(--surface)" stroke="var(--line)"/>
 <rect x="32" y="72" width="76" height="80" rx="6" fill="#e9eefc"/><circle cx="70" cy="102" r="15" fill="#b4c2ff"/><path d="M44 152 Q70 116 96 152 Z" fill="#b4c2ff"/>
 <text x="70" y="172" text-anchor="middle" font-size="9.5" font-weight="600" fill="var(--mute)" font-family="Inter,sans-serif">35×45 mm · 50 KB</text></g></g>
<g class="pl" data-d="10"><g class="f4">
 <ellipse cx="72" cy="330" rx="40" ry="11" fill="#d9a900"/><rect x="32" y="306" width="80" height="24" fill="#e6b400"/><ellipse cx="72" cy="306" rx="40" ry="11" fill="#d9a900"/>
 <rect x="32" y="290" width="80" height="16" fill="#e6b400"/><ellipse cx="72" cy="290" rx="40" ry="11" fill="url(#hg1)"/>
 <g class="coin"><ellipse cx="72" cy="252" rx="17" ry="17" fill="url(#hg1)" stroke="#d9a900" stroke-width="2"/><text x="72" y="258" text-anchor="middle" font-size="16" font-weight="700" fill="#8a6a00" font-family="Inter,sans-serif">$</text></g></g></g>
<g class="pl" data-d="22"><g class="f2">
 <g class="pulse"><circle cx="372" cy="258" r="40" fill="url(#hg1)"/><text x="372" y="270" text-anchor="middle" font-size="32" font-weight="800" fill="#15171a" font-family="Inter,sans-serif">%</text></g></g></g>
<g class="pl" data-d="16"><g class="f3">
 <rect x="318" y="318" width="128" height="46" rx="12" fill="var(--surface)" stroke="var(--line)"/>
 <circle cx="340" cy="341" r="10" fill="#dff5e6"/><path d="M335 341 l4 4 l7 -8" fill="none" stroke="#1a8f4a" stroke-width="2.4" stroke-linecap="round"/>
 <text x="358" y="338" font-size="10" fill="var(--mute)" font-family="Inter,sans-serif">Tax saved</text><text x="358" y="354" font-size="14" font-weight="700" fill="var(--ink)" font-family="Inter,sans-serif">+18,400</text></g></g>
</svg></div>"""
