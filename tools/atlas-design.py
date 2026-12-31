import glob, re, os
os.chdir(os.path.expanduser('~/workspace/how-llms-work'))
CSS = r'''
/* Clean guide design system: final override layer.
   Crisp, light and readable. Restrained accents, no paper texture or map motifs. */
:root{
  --atlas-paper:#FBFAF7; --atlas-ink:#171B1A;
  --atlas-vermilion:#D94F26; --atlas-vermilion-text:#A93412;
  --atlas-teal:#0E6E6E; --atlas-violet:#6256D6; --atlas-violet-text:#4F42B8;
  --atlas-amber:#C88719; --atlas-amber-text:#7C5200;
  --bg:#FBFAF7; --surface:#FFFFFF; --surface-muted:#F4F6F4;
  --text:#171B1A; --ink:#171B1A; --muted:#5D6661; --mut:#5D6661;
  --border:#E2E5DF; --line:#E2E5DF; --card:#FFFFFF;
  --coral:var(--atlas-vermilion-text); --accent:var(--atlas-vermilion-text);
  --teal:var(--atlas-teal); --violet:var(--atlas-violet-text); --amber:var(--atlas-amber-text);
  --shadow:rgba(23,27,26,.08);
  --atlas-serif:"Newsreader",Georgia,"Times New Roman",serif;
  --atlas-sans:"Atkinson Hyperlegible",system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;
  --atlas-mono:"IBM Plex Mono",ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;
}
@media (prefers-color-scheme:dark){
  :root{
    --atlas-paper:#111417; --atlas-ink:#EEF1EE;
    --bg:#111417; --surface:#191D20; --surface-muted:#20262A;
    --text:#EEF1EE; --ink:#EEF1EE; --muted:#AAB3AD; --mut:#AAB3AD;
    --border:#2E363B; --line:#2E363B; --card:#191D20;
    --coral:#FF9A72; --accent:#FF9A72; --teal:#55C7BC; --violet:#B7ABFF; --amber:#E7B95C;
    --shadow:rgba(0,0,0,.32);
  }
}
html[data-theme="light"]{
  --bg:#FBFAF7; --surface:#FFFFFF; --surface-muted:#F4F6F4; --text:#171B1A; --ink:#171B1A;
  --muted:#5D6661; --mut:#5D6661; --border:#E2E5DF; --line:#E2E5DF; --card:#FFFFFF;
  --coral:#A93412; --accent:#A93412; --teal:#0E6E6E; --violet:#4F42B8; --amber:#7C5200;
}
html[data-theme="dark"]{
  --bg:#111417; --surface:#191D20; --surface-muted:#20262A; --text:#EEF1EE; --ink:#EEF1EE;
  --muted:#AAB3AD; --mut:#AAB3AD; --border:#2E363B; --line:#2E363B; --card:#191D20;
  --coral:#FF9A72; --accent:#FF9A72; --teal:#55C7BC; --violet:#B7ABFF; --amber:#E7B95C;
}
body{
  font-family:var(--atlas-sans)!important; color:var(--text); background-color:var(--bg);
  background-image:none;
  -webkit-font-smoothing:antialiased; text-rendering:optimizeLegibility;
}
::selection{background:color-mix(in srgb,var(--atlas-amber) 30%,transparent)}
h1,.display{font-family:var(--atlas-serif)!important; letter-spacing:-.01em; text-wrap:balance; font-weight:560!important; line-height:1.04!important; font-optical-sizing:auto}
h1 em,.display em{font-style:italic}
h2,h3{font-family:var(--atlas-sans)!important; letter-spacing:-.01em; text-wrap:balance; font-weight:700!important; line-height:1.15!important}
p,li{line-height:1.65}
a{color:var(--teal); text-underline-offset:3px; text-decoration-thickness:1px}
a:hover{color:var(--coral)}
.kicker,.folio,.resource-type,.paper-year,.nav-num,.route-num,.step-time,small,.tag,.chip{
  font-family:var(--atlas-mono)!important; letter-spacing:.09em; text-transform:uppercase;
}
.kicker{color:var(--coral)!important; font-size:11px!important; font-weight:600; letter-spacing:.14em}
.kicker::before{content:none}
code,kbd,.formula,.num,.stat b,.tile b{font-family:var(--atlas-mono)!important; font-variant-numeric:tabular-nums}
.card,.panel,.box,.tile,.stat,.sysbox,.deepsec,.step-card,.checkpoint,.takeaway{
  background:var(--surface);
  border:1px solid var(--border); border-radius:12px;
  box-shadow:0 6px 20px -18px var(--shadow);
}
.card{position:relative}
/* Number tiles keep dark fills so white tile text stays readable on every sheet. */
.tile{background:#171B1A!important; color:#FFFFFF!important}
.tile:nth-child(2){background:#0E6E6E!important}
.tile:nth-child(3){background:#4F42B8!important}
.tile:nth-child(4){background:#A93412!important}
.tile b,.tile small{color:#FFFFFF!important}
.card::before{content:none}
figure{margin-inline:0}
figcaption,.caption{font-size:12.5px; line-height:1.5; color:var(--muted); border-top:1px solid var(--border); padding-top:7px}
button,.btn,.pill,.printbtn{font-family:var(--atlas-sans)!important; border-radius:999px; font-weight:650}
.btn.primary,button.primary,.primary{background:var(--atlas-ink); color:var(--atlas-paper); border-color:var(--atlas-ink)}
@media (prefers-color-scheme:dark){.btn.primary,button.primary,.primary{background:#EEF1EE;color:#111417;border-color:#EEF1EE}}
button:focus-visible,a:focus-visible,input:focus-visible,select:focus-visible,[tabindex]:focus-visible{
  outline:3px solid color-mix(in srgb,var(--atlas-amber) 70%,transparent); outline-offset:3px;
}
input[type="range"]{accent-color:var(--atlas-vermilion)}
.chip,.tag,.pill{border:1px solid currentColor; border-radius:999px; font-size:10.5px!important; font-weight:600; transform:none}
.chip.common,.chip.now,.now{color:var(--teal)} .chip.niche,.niche{color:var(--amber)}
.chip.research,.chip.res,.res{color:var(--violet)} .chip.hist,.hist{color:var(--muted)}
table{border-collapse:collapse; font-variant-numeric:tabular-nums}
th{font-family:var(--atlas-mono)!important; font-size:11px; letter-spacing:.08em; text-transform:uppercase; color:var(--muted); border-bottom:2px solid var(--text)}
td,th{border-color:var(--border)}
.opttable td.pros{border-left:3px solid var(--teal)} .opttable td.cons{border-left:3px solid var(--atlas-vermilion)}
html{scrollbar-gutter:stable}
.site-nav{background:var(--surface)!important; border:1px solid var(--border)!important; border-radius:14px!important; box-shadow:0 -48px 0 var(--bg),0 12px 30px -26px var(--shadow)}
.site-nav a{border-radius:9px; font-family:var(--atlas-sans); color:var(--text); text-decoration:none}
.site-nav a:hover{background:var(--surface-muted); color:var(--text)}
.site-nav a{font-weight:400}
.site-nav a.interlude,.site-nav a.companion{color:var(--muted); font-weight:400}
.site-nav a[aria-current="page"]{font-weight:700}
.site-nav a[aria-current="page"]{background:var(--atlas-ink)!important; color:var(--atlas-paper)!important}
.mantra span,.mantra>*{border-color:var(--text)!important; font-family:var(--atlas-serif); font-weight:600; font-size:1.12em}
.lead,.intro{font-family:var(--atlas-serif); font-size:1.18em; font-weight:450; line-height:1.55; color:color-mix(in srgb,var(--text) 90%,var(--muted))}
body #eli5 p:not(.kicker){font-family:var(--atlas-serif)!important}
hr{border:0; border-top:1px solid var(--border)}
body.atlas-page::before,body.atlas-page::after{content:none!important; display:none!important}
@media (max-width:640px){
  h1{letter-spacing:-.02em}
}
body.atlas-sheet{background-image:none}
body.atlas-sheet .top{border-bottom:2px solid var(--ink)}
body.atlas-sheet .kick::before{content:none}

/* Alignment system: one gutter, one nav geometry, no orphan rows.
   Body-prefixed selectors win over accumulated page-local fix layers. */
*{box-sizing:border-box}
body [id]{scroll-margin-top:112px!important}
body .wrap{max-width:1240px!important;margin-inline:auto!important;padding:34px 32px 80px!important}
/* Wide shell, readable prose: diagrams, tables, grids and menu use the
   full 1240px shell; running text keeps a ~72ch measure. */
body p,body li{max-width:68ch}
body .lead,body .intro{max-width:68ch}
body figcaption,body .caption,body .cap{max-width:68ch}
body td p,body th p,body .stat p,body .tile p,body .site-nav li{max-width:none}
body .sheet{margin-inline:auto}
/* One menu: 27 destinations, three rows on desktop, disclosure on phone. */
body .site-nav{display:block!important;position:sticky!important;top:0!important;z-index:60;padding:5px!important;margin:0 0 16px!important}
body .site-nav .menu-toggle{position:absolute;opacity:0;pointer-events:none}
body .site-nav .menu-button{display:none}
body .site-nav .nav-grid{display:grid;grid-template-columns:repeat(9,minmax(0,1fr));gap:2px}
body .site-nav a{display:flex!important;align-items:center!important;justify-content:center!important;gap:3px;min-width:0!important;min-height:36px!important;padding:5px 1px!important;font-size:10.5px!important;line-height:1.15!important;white-space:nowrap!important;text-align:center!important}
body .site-nav .nav-num{flex:0 0 auto;margin:0!important;font-size:9px!important;color:var(--muted)}
body .site-nav a[aria-current="page"] .nav-num{color:inherit;opacity:.75}
body .site-nav{border-top:0!important;border-radius:0 0 14px 14px!important}
body .site-nav .nav-label{flex:0 0 auto;min-width:0;overflow:visible!important;text-overflow:clip!important;white-space:nowrap!important}
body .mini-toc{top:96px!important}
/* Desktop shell is wide enough for the 27-destination menu in two rows. */
@media (min-width:1100px){
  body .site-nav .nav-grid{grid-template-columns:repeat(14,minmax(0,1fr))}
  body .site-nav .nav-grid a:last-child{grid-column:span 2}
  body .site-nav a{font-size:11px!important}
}
@media (max-width:1099px){
  body [id]{scroll-margin-top:152px!important}
  body .mini-toc{top:136px!important}
  body .site-nav .nav-grid{grid-template-columns:repeat(9,minmax(0,1fr))}
}
body .breadcrumb{display:flex;flex-wrap:wrap;align-items:center;column-gap:8px;row-gap:4px;margin:0 0 14px!important;line-height:1.45}
body .breadcrumb a,body .breadcrumb>span{padding-block:2px}
body .breadcrumb .sep{color:var(--muted)}
@media (min-width:900px){body .breadcrumb>span{white-space:nowrap}}
/* Chapter companions: two calm rows, never inline pills touching text. */
body .companion-links{display:flex;flex-direction:column;gap:10px;margin:0 0 30px;font-size:13.5px;line-height:1.25}
body .companion-primary{display:flex;flex-wrap:wrap;align-items:center;gap:10px}
body .companion-secondary{display:flex;flex-wrap:wrap;align-items:center;column-gap:20px;row-gap:8px;padding-left:2px}
body .companion-pill{display:inline-flex;align-items:center;justify-content:center;gap:6px;box-sizing:border-box;min-height:40px;margin:0;padding:8px 15px;border-radius:999px;font-weight:800;line-height:1.2;text-decoration:none;white-space:nowrap}
body .companion-solid{background:#A93412;color:#fff;box-shadow:0 4px 14px rgba(217,79,48,.22)}
body .companion-outline{border:1.5px solid var(--teal);color:var(--teal);background:transparent}
body .companion-master{min-height:36px;padding:7px 13px}
body .companion-stage{margin-left:auto;color:var(--muted);font:600 12px var(--atlas-mono);letter-spacing:.04em;text-transform:uppercase;white-space:nowrap}
body .companion-text-link{display:inline-flex;align-items:center;min-height:32px;padding-block:4px;color:var(--teal);font-weight:750;line-height:1.25;text-decoration:none}
body .companion-pill:hover,body .companion-text-link:hover{text-decoration:underline;text-underline-offset:3px}
body .companion-pill:focus-visible,body .companion-text-link:focus-visible{outline:3px solid color-mix(in srgb,var(--atlas-amber) 70%,transparent);outline-offset:3px}
@media (max-width:640px){
  body .companion-links{gap:9px;margin-bottom:24px}
  body .companion-primary{gap:8px}
  body .companion-solid{flex:1 1 100%;white-space:normal;text-align:center}
  body .companion-stage{order:3;flex-basis:100%;margin-left:0;padding-left:2px}
  body .companion-secondary{column-gap:16px}
}
body .card,.panel,.box,.tile,.stat,.sysbox,.deepsec,.step-card{min-width:0}
body .card>:first-child,.panel>:first-child{margin-top:0}
body .card>:last-child,.panel>:last-child{margin-bottom:0}
body .deep{margin-top:64px}
body img,body svg,body video,body canvas{max-width:100%}
body .optwrap,.tablewrap,.tblwrap{max-width:100%!important;overflow-x:auto!important}
body th,body td{padding:10px 12px;vertical-align:top}
body .formula,.formula-pill{white-space:normal!important;overflow-wrap:anywhere}
body .bar .word{white-space:normal!important;overflow:visible!important;text-overflow:clip!important;line-height:1.25}
body .timeline span{white-space:normal!important}
body .timeline div{min-width:0}
body .phaseflow{display:flex;flex-wrap:wrap;gap:7px;align-items:center;margin:14px 0}
body .phase{border:2px solid var(--border);border-radius:12px;padding:9px 11px;background:var(--surface);font-weight:750}
body .phase small{display:block;color:var(--muted);font-weight:600}
body button,body .btn{display:inline-flex;align-items:center;justify-content:center;gap:6px;min-height:40px;max-width:100%}
body nav.steps button{min-width:0;overflow-wrap:anywhere}
body [class*="-grid"]>*{min-width:0}
body button{overflow-wrap:anywhere}
body .pill{display:inline-flex;align-items:center;justify-content:center;gap:5px;margin:2px 4px 2px 0}
body .pills{display:flex;flex-wrap:wrap;gap:10px;align-items:center;margin:0 0 24px}
body .pills .pill{margin:0}
body .chip{margin:2px 4px 2px 0}
body .optlegend .chip{margin:0}
body .chips,body .seg,body nav.steps{display:flex;flex-wrap:wrap;gap:8px}
body .chips,body .seg{margin-block:14px}
body .card>.chips:first-child,body .card>.seg:first-child,body .panel>.chips:first-child,body .panel>.seg:first-child{margin-top:0}
body .btnrow{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin-block:14px}
body .viz{margin:16px 0 4px}body .viz h4{margin:0 0 4px}body .viz .viznote{color:var(--muted);font-size:13px;margin:0 0 10px}
body .vizrow{display:grid;grid-template-columns:118px 1fr 1fr 1fr;gap:8px;align-items:center;margin:7px 0;font-size:13px}
body .vizrow.head{color:var(--muted);font-size:11px;letter-spacing:.08em;text-transform:uppercase}
body .vizbar{height:18px;border-radius:5px;background:var(--surface-muted);position:relative;overflow:hidden}
body .vizbar i{position:absolute;inset:0 auto 0 0;border-radius:5px;background:var(--teal)}
body .vizbar.coral i{background:var(--coral)}body .vizbar.violet i{background:var(--violet)}
body .vizbar b{position:relative;z-index:1;font-size:12px;padding:1px 7px;display:block}
body .vizgrow{display:grid;grid-template-columns:64px 1fr 1fr;gap:8px;align-items:center;margin:7px 0;font-size:13px}
body .moe-experts{display:grid;grid-template-columns:repeat(4,1fr);gap:8px;margin:12px 0}
body .moe-exp{border:1.5px solid var(--border);border-radius:12px;padding:10px;background:var(--surface);opacity:.45}
body .moe-exp b{display:block}body .moe-exp span{color:var(--muted);font-size:12px}
body .moe-exp.on{opacity:1;border-color:var(--coral);box-shadow:inset 0 0 0 2px var(--coral)}
body .moe-exp.shared{opacity:1;border-color:var(--teal)}
body .moe-compare{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin:14px 0}
body .moe-block{border:1.5px solid var(--border);border-radius:14px;padding:14px;background:var(--surface)}
body .moe-block h4{margin:0 0 10px}
body .moe-stage{border:1px solid var(--border);border-radius:10px;padding:8px 10px;text-align:center;background:var(--surface-muted);font-size:13px}
body .moe-stage b{display:block}
body .moe-stage.same{border-color:var(--teal)}
body .moe-stage.diff{border-color:var(--coral);box-shadow:inset 0 0 0 1px var(--coral)}
body .moe-arrow{text-align:center;color:var(--muted);line-height:1.2;margin:3px 0}
body .moe-scorebar{height:7px;border-radius:99px;background:var(--surface-muted);overflow:hidden;margin-top:7px}
body .moe-scorebar i{display:block;height:100%;background:var(--coral);border-radius:99px}
body .moe-exp.shared .moe-scorebar i{background:var(--teal)}
body .moe-exp.off{opacity:.32}
body .moe-params{display:grid;gap:7px;margin:12px 0}
body .moe-paramrow{display:grid;grid-template-columns:118px 1fr 92px;gap:10px;align-items:center;font-size:13px}
@media(max-width:760px){body .moe-compare{grid-template-columns:1fr}body .moe-experts{grid-template-columns:repeat(3,1fr)}body .moe-paramrow{grid-template-columns:92px 1fr 76px}}
@media(max-width:640px){body .vizrow{grid-template-columns:76px 1fr 1fr 1fr}body .moe-experts{grid-template-columns:repeat(2,1fr)}}
body .tensor-legend{display:flex;flex-wrap:wrap;gap:6px 12px;align-items:center;margin:12px 0;font:600 11.5px var(--atlas-mono);color:var(--muted)}
body .tensor-key{display:inline-flex;align-items:center;gap:5px}
body .tensor-key i{width:11px;height:11px;border-radius:3px;display:inline-block;border:1px solid currentColor}
body .tensor-q{color:var(--violet)} body .tensor-k{color:var(--amber)} body .tensor-v,body .tensor-x{color:var(--teal)}
body .tensor-w,body .tensor-s{color:var(--coral)} body .tensor-o{color:var(--violet)}
body .tensor-q i{background:color-mix(in srgb,var(--violet) 24%,transparent)} body .tensor-k i{background:color-mix(in srgb,var(--amber) 28%,transparent)}
body .tensor-v i,body .tensor-x i{background:color-mix(in srgb,var(--teal) 24%,transparent)}
body .tensor-w i,body .tensor-s i{background:color-mix(in srgb,var(--coral) 20%,transparent)}
body .tensor-o i{background:color-mix(in srgb,var(--violet) 16%,transparent)}
body .tensor-shape{font-family:var(--atlas-mono);font-size:.92em;color:var(--muted);border-bottom:2px dotted currentColor;padding-bottom:1px;white-space:nowrap}
body .tensor-badge{display:inline-block;margin-left:6px;padding:1px 6px;border-radius:999px;border:1px solid currentColor;font:700 9.5px var(--atlas-mono);letter-spacing:.07em;text-transform:uppercase;vertical-align:2px}
body .tensor-badge.frozen{color:var(--coral);background:color-mix(in srgb,var(--coral) 10%,transparent)}
body .tensor-badge.dynamic{color:var(--teal);border-style:dashed;background:color-mix(in srgb,var(--teal) 8%,transparent)}
body .tensor-frame{position:relative;display:inline-block;padding:4px 10px;margin:2px 0}
body .tensor-frame::before,body .tensor-frame::after{content:"";position:absolute;top:0;bottom:0;width:8px;border-top:2px solid var(--muted);border-bottom:2px solid var(--muted)}
body .tensor-frame::before{left:0;border-left:2px solid var(--muted);border-radius:5px 0 0 5px}
body .tensor-frame::after{right:0;border-right:2px solid var(--muted);border-radius:0 5px 5px 0}
body .tensor-cell{font:inherit;color:inherit;background:none;border:0;padding:0;cursor:pointer;min-height:0}
body .tensor-cell:hover,body .tensor-cell:focus-visible{outline:2px solid var(--coral);outline-offset:2px;border-radius:5px}
body .stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:10px;margin-block:14px}
body .stat{padding:12px 14px}
body .flowboxes{margin-block:14px}
body .takeaway{margin-block:16px}
body>.card,body.atlas-sheet main>.card{margin-top:14px}
body>.card{max-width:1176px;margin-inline:auto}
@media (max-width:640px){
  body .stats{grid-template-columns:repeat(2,minmax(0,1fr))}
  body>.card{margin-inline:16px}
}
body .chapter-pager{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-top:52px}
body .chapter-pager a{min-width:0}
body footer{margin-top:48px}
body .deep-explain{gap:14px}
@media (max-width:640px){
  body [id]{scroll-margin-top:84px!important}
  body .mini-toc{top:62px!important}
  body .wrap{padding:22px 16px 56px!important}
  body .site-nav{top:0!important;margin-bottom:12px!important}
  body .site-nav .menu-button{display:flex;align-items:center;gap:8px;min-height:40px;padding:6px 10px;border-radius:9px;font-weight:700;font-size:14px;cursor:pointer}
  body .site-nav .menu-here{color:var(--muted);font-weight:600}
  body .site-nav .menu-caret{margin-left:auto;color:var(--muted);transition:transform .15s}
  body .site-nav .menu-toggle:checked~.menu-button .menu-caret{transform:rotate(180deg)}
  body .site-nav .menu-toggle:focus-visible~.menu-button{outline:3px solid color-mix(in srgb,var(--atlas-amber) 70%,transparent);outline-offset:2px}
  body .site-nav .nav-grid{display:none;grid-template-columns:repeat(5,minmax(0,1fr));padding-top:4px}
  body .site-nav .menu-toggle:checked~.nav-grid{display:grid}
  body .site-nav .nav-grid a:last-child{grid-column:span 4}
  body .site-nav a{flex-direction:column!important;gap:0!important;min-height:38px!important;padding:4px 1px!important;font-size:10.5px!important}
  body .site-nav .nav-num{font-size:8px!important}
  body .breadcrumb{margin-bottom:12px!important}
  body .deep{margin-top:44px}
  body .chapter-pager{grid-template-columns:1fr;margin-top:40px}
  body th,body td{padding:9px 10px}
}
/* One-pager contrast pairs: legacy sheets hard-coded cream/white surfaces
   while --ink flips near-white in dark mode. Every surface below is paired
   with its own foreground token so light, dark and print stay readable. */
body .sheetnav a{background:var(--surface);color:var(--text);border-color:var(--border)}
body .sheetnav a:hover{background:var(--surface-muted);border-color:var(--coral);color:var(--coral)}
body .sheetnav a.primary{background:#A93412;border-color:#A93412;color:#fff}
body .sheetnav a.primary:hover{background:#A93412;color:#fff;filter:brightness(1.08)}
body .printbtn{background:var(--text);color:var(--bg);border:1px solid var(--text)}
body.atlas-sheet .mantra span,body.atlas-sheet .mantra .pill{background:var(--surface);color:var(--text);border-color:var(--border)}
body.atlas-sheet .mantra b{color:var(--coral)}
body.atlas-sheet .scan>div{background:#171B1A;color:#fff}
body.atlas-sheet .scan>div:nth-child(2){background:#0E6E6E;color:#fff}
body.atlas-sheet .scan>div:nth-child(3){background:var(--surface);color:var(--text);border:1.5px solid var(--border)}
body.atlas-sheet .scan b{opacity:1}
body.atlas-sheet .spine{background:var(--surface);color:var(--text);border-color:var(--border)}
body.atlas-sheet .spine-head span{color:var(--coral)}
body.atlas-sheet .spine-head b{color:var(--text)}
body.atlas-sheet .spine-head small{color:var(--muted)}
body.atlas-sheet .spine-stack li{background:var(--surface);color:var(--text);border-color:var(--border)}
body.atlas-sheet .spine-stack li span,body.atlas-sheet .spine-loop-note{color:var(--muted)}
body.atlas-sheet .mini{background:var(--surface);color:var(--text);border-color:var(--border)}
body.atlas-sheet .mini figcaption{color:var(--muted)}
body.atlas-sheet .mini figcaption b{color:var(--text)}
body.atlas-sheet .tile small{opacity:1}
body.atlas-sheet .card{background:var(--surface);color:var(--text);border-color:var(--border)}
body.atlas-sheet .checkpoint{background:color-mix(in srgb,var(--amber) 10%,var(--surface))!important;color:var(--text);border-color:var(--amber)!important}
body.atlas-sheet .checkpoint a{color:var(--teal)}
body.atlas-sheet .worked{background:color-mix(in srgb,var(--amber) 12%,var(--surface));color:var(--text);border-left-color:var(--amber)}
body.atlas-sheet .pill{background:var(--surface-muted);color:var(--text);border-color:var(--border)}
body.atlas-sheet .phase{background:var(--surface);color:var(--text);border-color:var(--border)}
body.atlas-sheet .chip.now{background:color-mix(in srgb,var(--teal) 14%,var(--surface));color:var(--teal)}
body.atlas-sheet .chip.hist{background:color-mix(in srgb,var(--muted) 14%,var(--surface));color:var(--muted)}
body.atlas-sheet .chip.niche{background:color-mix(in srgb,var(--amber) 14%,var(--surface));color:var(--amber)}
body.atlas-sheet .chip.res{background:color-mix(in srgb,var(--violet) 14%,var(--surface));color:var(--violet)}
body.atlas-sheet .deep-link{color:var(--muted)}
body.atlas-sheet .deep-link:hover{color:var(--coral)}
body.atlas-sheet .flow .box{background:var(--surface);color:var(--text);border-color:var(--border)}
body.atlas-sheet .flow small{color:var(--muted)}
body .idx a{background:var(--surface);color:var(--text);border-color:var(--border)}
body .idx small{color:var(--muted)}
@media(max-width:760px){body.atlas-sheet .tblwrap tr{background:var(--surface);color:var(--text);border-color:var(--border)}}
/* Diagram neutrals follow the theme; saturated diagram fills stay fixed
   so white labels on coloured shapes keep their contrast. */
body.atlas-sheet svg .sv-lab{fill:var(--text)}
body.atlas-sheet svg .sv-sub,body.atlas-sheet svg .sv-loop{fill:var(--muted)}
body.atlas-sheet svg .sv-mini-lab:not([fill]){fill:var(--text)}
body.atlas-sheet svg [fill="#fffdf8"]{fill:var(--surface-muted)}
body.atlas-sheet svg [fill="#1d1a16"]{fill:var(--text)}
body.atlas-sheet svg [stroke="#1d1a16"]{stroke:var(--text)}
body.atlas-sheet svg [fill="#6b6257"]{fill:var(--muted)}
body.atlas-sheet svg [stroke="#6b6257"]{stroke:var(--muted)}
body.atlas-sheet svg [stroke="#cbbfa8"]{stroke:var(--border)}
body .idx svg [fill="#1d1a16"]{fill:var(--text)}
@media print{
  body{background:#fff!important; background-image:none!important}
  body::before,body::after{display:none!important}
  .card,.panel,.box,.tile{box-shadow:none}
  .site-nav,.sheetnav{display:none!important}
  a{color:inherit; text-decoration:none}
}
@media print{
  /* Sheets print light even when the screen theme is dark. */
  html:root{
    --bg:#fff; --surface:#fff; --surface-muted:#F4F6F4;
    --text:#171B1A; --ink:#171B1A; --muted:#4B544F; --mut:#4B544F;
    --border:#C9CEC7; --line:#C9CEC7; --card:#fff;
    --coral:#A93412; --accent:#A93412; --teal:#0E6E6E;
    --violet:#4F42B8; --amber:#7C5200;
  }
  body{color:#171B1A}
  body.atlas-sheet .spine,body.atlas-sheet .mini,body.atlas-sheet .card{background:#fff;color:#171B1A}
  body.atlas-sheet .scan>div:nth-child(3){background:#fff;color:#171B1A}
}
@media (prefers-reduced-motion:reduce){
  *,*::before,*::after{animation-duration:.01ms!important; animation-iteration-count:1!important; transition-duration:.01ms!important; scroll-behavior:auto!important}
}
'''
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">'
         '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible:ital,wght@0,400;0,700;1,400&family=IBM+Plex+Mono:wght@500;600&family=Newsreader:ital,opsz,wght@0,6..72,400..700;1,6..72,400..700&display=swap" rel="stylesheet">')
fonts_block = f'<!-- atlas-fonts -->{FONTS}<!-- /atlas-fonts -->'
style_block = f'<!-- atlas-design --><style id="atlas-design">{CSS}</style><!-- /atlas-design -->'
for f in sorted(glob.glob('**/*.html', recursive=True)):
    s = open(f).read()
    s = re.sub(r'<!-- atlas-design -->.*?<!-- /atlas-design -->', '', s, flags=re.S)
    s = re.sub(r'<!-- atlas-fonts -->.*?<!-- /atlas-fonts -->', '', s, flags=re.S)
    # Style stays in head so anchor jumps use final margins; alignment
    # selectors carry body-prefixed specificity to beat page-local fix
    # layers accumulated at body end.
    if '</head>' in s: s = s.replace('</head>', fonts_block + style_block + '</head>', 1)
    else: s = re.sub(r'<body', fonts_block + style_block + '<body', s, count=1)
    cls = 'atlas-sheet' if f.startswith('one-pagers/') and f != 'one-pagers/index.html' else 'atlas-page'
    s = re.sub(r'<body(?:\s+class="[^"]*")?>', f'<body class="{cls}">', s, count=1)
    open(f, 'w').write(s)
    print(f, cls)
