import glob, re, os
os.chdir(os.path.expanduser('~/workspace/how-llms-work'))
CSS = r'''
/* Cartographer's Atlas design system: final override layer.
   Palette: paper, ink, vermilion action, teal mechanism, violet research, amber numbers.
   Text-safe darker variants are used where the pure accent fails small-text contrast. */
:root{
  --atlas-paper:#FAF6EE; --atlas-ink:#18201D;
  --atlas-vermilion:#E4572E; --atlas-vermilion-text:#A93412;
  --atlas-teal:#0E6E6E; --atlas-violet:#6C5CE7; --atlas-violet-text:#5443C4;
  --atlas-amber:#D99A2B; --atlas-amber-text:#7C5200;
  --bg:var(--atlas-paper); --surface:#FFFDF7; --surface-muted:#F3EDDF;
  --text:var(--atlas-ink); --ink:var(--atlas-ink); --muted:#5C665F; --mut:#5C665F;
  --border:#DED3BC; --line:#DED3BC; --card:#FFFDF7;
  --coral:var(--atlas-vermilion-text); --accent:var(--atlas-vermilion-text);
  --teal:var(--atlas-teal); --violet:var(--atlas-violet-text); --amber:var(--atlas-amber-text);
  --shadow:rgba(24,32,29,.10);
  --atlas-serif:"Fraunces",Georgia,"Times New Roman",serif;
  --atlas-sans:"Inter",system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;
  --atlas-mono:"IBM Plex Mono",ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;
}
@media (prefers-color-scheme:dark){
  :root{
    --atlas-paper:#121A17; --atlas-ink:#EDF2EC;
    --bg:#121A17; --surface:#1A2420; --surface-muted:#222E29;
    --text:#EDF2EC; --ink:#EDF2EC; --muted:#A9B8AE; --mut:#A9B8AE;
    --border:#34443C; --line:#34443C; --card:#1A2420;
    --coral:#FF9A72; --accent:#FF9A72; --teal:#55C7BC; --violet:#B7ABFF; --amber:#E7B95C;
    --shadow:rgba(0,0,0,.35);
  }
}
html[data-theme="light"]{
  --bg:#FAF6EE; --surface:#FFFDF7; --surface-muted:#F3EDDF; --text:#18201D; --ink:#18201D;
  --muted:#5C665F; --mut:#5C665F; --border:#DED3BC; --line:#DED3BC; --card:#FFFDF7;
  --coral:#A93412; --accent:#A93412; --teal:#0E6E6E; --violet:#5443C4; --amber:#7C5200;
}
html[data-theme="dark"]{
  --bg:#121A17; --surface:#1A2420; --surface-muted:#222E29; --text:#EDF2EC; --ink:#EDF2EC;
  --muted:#A9B8AE; --mut:#A9B8AE; --border:#34443C; --line:#34443C; --card:#1A2420;
  --coral:#FF9A72; --accent:#FF9A72; --teal:#55C7BC; --violet:#B7ABFF; --amber:#E7B95C;
}
body{
  font-family:var(--atlas-sans)!important; color:var(--text); background-color:var(--bg);
  background-image:
    radial-gradient(circle at 108% -6%, transparent 0 118px, color-mix(in srgb,var(--teal) 13%,transparent) 119px 120px, transparent 121px 178px, color-mix(in srgb,var(--teal) 10%,transparent) 179px 180px, transparent 181px 248px, color-mix(in srgb,var(--atlas-vermilion) 10%,transparent) 249px 250px, transparent 251px),
    linear-gradient(color-mix(in srgb,var(--border) 20%,transparent) 1px, transparent 1px),
    linear-gradient(90deg, color-mix(in srgb,var(--border) 20%,transparent) 1px, transparent 1px);
  background-size:auto,72px 72px,72px 72px;
  background-attachment:fixed;
  -webkit-font-smoothing:antialiased; text-rendering:optimizeLegibility;
}
::selection{background:color-mix(in srgb,var(--atlas-amber) 38%,transparent)}
h1,h2,h3,.display{font-family:var(--atlas-serif)!important; letter-spacing:-.018em; text-wrap:balance}
h1{font-weight:620!important; line-height:.98!important}
h2{font-weight:600!important; line-height:1.08!important}
h3{font-weight:600!important}
p,li{line-height:1.62}
a{color:var(--teal); text-underline-offset:3px; text-decoration-thickness:1px}
a:hover{color:var(--coral)}
.kicker,.folio,.resource-type,.paper-year,.nav-num,.route-num,.step-time,.sv-lab,small,.tag,.chip{
  font-family:var(--atlas-mono)!important; letter-spacing:.11em; text-transform:uppercase;
}
.kicker{color:var(--coral)!important; font-size:11px!important; font-weight:600}
.kicker::before{content:"✦ "; color:var(--atlas-amber); letter-spacing:0}
code,kbd,.formula,.num,.stat b,.tile b{font-family:var(--atlas-mono)!important; font-variant-numeric:tabular-nums}
.card,.panel,.box,.tile,.stat,.sysbox,.deepsec,.step-card,.checkpoint,.takeaway{
  background:color-mix(in srgb,var(--surface) 94%,transparent);
  border:1px solid var(--border); border-radius:14px;
  box-shadow:0 1px 0 color-mix(in srgb,var(--border) 65%,transparent),0 12px 30px -24px var(--shadow);
}
.card{position:relative}
.card::before{content:""; position:absolute; inset:0 auto auto 14px; width:34px; height:3px; border-radius:0 0 4px 4px; background:var(--atlas-vermilion); opacity:.85; pointer-events:none}
figure{margin-inline:0}
figcaption,.caption{font-family:var(--atlas-mono); font-size:11.5px; letter-spacing:.04em; color:var(--muted); border-top:1px solid var(--border); padding-top:7px}
button,.btn,.pill,.printbtn{font-family:var(--atlas-sans)!important; border-radius:999px; font-weight:650}
.btn.primary,button.primary,.primary{background:var(--atlas-ink); color:var(--atlas-paper); border-color:var(--atlas-ink)}
@media (prefers-color-scheme:dark){.btn.primary,button.primary,.primary{background:#EDF2EC;color:#121A17;border-color:#EDF2EC}}
button:hover,.btn:hover,.pill:hover{transform:translateY(-1px)}
button:focus-visible,a:focus-visible,input:focus-visible,select:focus-visible,[tabindex]:focus-visible{
  outline:3px solid color-mix(in srgb,var(--atlas-amber) 75%,transparent); outline-offset:3px;
}
input[type="range"]{accent-color:var(--atlas-vermilion)}
.chip,.tag,.pill{border:1px solid currentColor; border-radius:999px; font-size:10.5px!important; font-weight:600; transform:rotate(-.4deg)}
.chip.common,.chip.now,.now{color:var(--teal)} .chip.niche,.niche{color:var(--amber)}
.chip.research,.chip.res,.res{color:var(--violet)} .chip.hist,.hist{color:var(--muted)}
table{border-collapse:collapse; font-variant-numeric:tabular-nums}
th{font-family:var(--atlas-mono)!important; font-size:11px; letter-spacing:.09em; text-transform:uppercase; color:var(--muted); border-bottom:2px solid var(--text)}
td,th{border-color:var(--border)}
.opttable td.pros{border-left:3px solid var(--teal)} .opttable td.cons{border-left:3px solid var(--atlas-vermilion)}
.site-nav,.lifecycle-strip,nav{
  backdrop-filter:blur(14px) saturate(1.15); -webkit-backdrop-filter:blur(14px) saturate(1.15);
}
.site-nav{background:color-mix(in srgb,var(--surface) 88%,transparent)!important; border:1px solid var(--border)!important; border-radius:16px!important; box-shadow:0 14px 34px -26px var(--shadow)}
.site-nav a{border-radius:10px; font-family:var(--atlas-sans)}
.site-nav a[aria-current="page"],.site-nav a.on,.site-nav a.here{background:var(--atlas-ink); color:var(--atlas-paper)}
.lifecycle-strip a{font-family:var(--atlas-mono); font-size:11px; letter-spacing:.05em}
.mantra span,.mantra>*{border-color:var(--text)!important; font-family:var(--atlas-serif); font-weight:650}
.lead,.intro{font-size:1.08em; color:color-mix(in srgb,var(--text) 88%,var(--muted))}
hr{border:0; border-top:1px solid var(--border)}
/* Map coordinate ticks on wide screens only, clear of the reading column. */
@media (min-width:1180px){
  body.atlas-page::before{content:"N 37°  ·  ATLAS PLATE"; position:fixed; left:18px; top:50%; transform:rotate(180deg); writing-mode:vertical-rl;
    font-family:var(--atlas-mono); font-size:10px; letter-spacing:.28em; color:var(--muted); opacity:.65; pointer-events:none; z-index:1}
  body.atlas-page::after{content:""; position:fixed; right:22px; top:0; bottom:0; width:9px; pointer-events:none; z-index:1; opacity:.55;
    background:repeating-linear-gradient(to bottom,var(--muted) 0 1px,transparent 1px 72px)}
}
@media (max-width:640px){
  body{background-size:auto,48px 48px,48px 48px}
  h1{letter-spacing:-.025em}
  .card::before{left:10px; width:26px}
  button:hover,.btn:hover,.pill:hover{transform:none}
}
/* One-pagers: keep print density, Atlas colors and type only. */
body.atlas-sheet{background-image:none}
body.atlas-sheet .sheet{position:relative}
body.atlas-sheet .top{border-bottom:3px double var(--ink)}
body.atlas-sheet .kick::before{content:"✦ "; color:var(--atlas-amber)}
@media print{
  body{background:#fff!important; background-image:none!important}
  body::before,body::after{display:none!important}
  .card,.panel,.box,.tile{box-shadow:none}
  a{color:inherit; text-decoration:none}
}
@media (prefers-reduced-motion:reduce){
  *,*::before,*::after{animation-duration:.01ms!important; animation-iteration-count:1!important; transition-duration:.01ms!important; scroll-behavior:auto!important}
  button:hover,.btn:hover,.pill:hover{transform:none}
}
'''
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">'
         '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,560;9..144,650&family=IBM+Plex+Mono:wght@500;600&family=Inter:wght@400;500;650;750&display=swap" rel="stylesheet">')
block = f'<!-- atlas-design -->{FONTS}<style id="atlas-design">{CSS}</style><!-- /atlas-design -->'
for f in sorted(glob.glob('**/*.html', recursive=True)):
    s = open(f).read()
    s = re.sub(r'<!-- atlas-design -->.*?<!-- /atlas-design -->', '', s, flags=re.S)
    if '</head>' in s: s = s.replace('</head>', block + '</head>', 1)
    else: s = re.sub(r'<body', block + '<body', s, count=1)
    cls = 'atlas-sheet' if f.startswith('one-pagers/') and f != 'one-pagers/index.html' else 'atlas-page'
    s = re.sub(r'<body(?:\s+class="[^"]*")?>', f'<body class="{cls}">', s, count=1)
    open(f, 'w').write(s)
    print(f, cls)
