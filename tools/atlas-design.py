import glob, re, os
os.chdir(os.path.expanduser('~/workspace/how-llms-work'))
CSS = r'''
/* Clean guide design system: final override layer.
   Crisp, light and readable. Restrained accents, no paper texture or map motifs. */
:root{
  --atlas-paper:#FCFCFA; --atlas-ink:#171B1A;
  --atlas-vermilion:#D94F26; --atlas-vermilion-text:#A93412;
  --atlas-teal:#0E6E6E; --atlas-violet:#6256D6; --atlas-violet-text:#4F42B8;
  --atlas-amber:#C88719; --atlas-amber-text:#7C5200;
  --bg:#FCFCFA; --surface:#FFFFFF; --surface-muted:#F4F6F4;
  --text:#171B1A; --ink:#171B1A; --muted:#5D6661; --mut:#5D6661;
  --border:#E1E6E1; --line:#E1E6E1; --card:#FFFFFF;
  --coral:var(--atlas-vermilion-text); --accent:var(--atlas-vermilion-text);
  --teal:var(--atlas-teal); --violet:var(--atlas-violet-text); --amber:var(--atlas-amber-text);
  --shadow:rgba(23,27,26,.08);
  --atlas-serif:"Fraunces",Georgia,"Times New Roman",serif;
  --atlas-sans:"Inter",system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;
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
  --bg:#FCFCFA; --surface:#FFFFFF; --surface-muted:#F4F6F4; --text:#171B1A; --ink:#171B1A;
  --muted:#5D6661; --mut:#5D6661; --border:#E1E6E1; --line:#E1E6E1; --card:#FFFFFF;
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
h1,.display{font-family:var(--atlas-serif)!important; letter-spacing:-.015em; text-wrap:balance; font-weight:600!important; line-height:1.02!important}
h2,h3{font-family:var(--atlas-sans)!important; letter-spacing:-.02em; text-wrap:balance; font-weight:700!important; line-height:1.15!important}
p,li{line-height:1.65}
a{color:var(--teal); text-underline-offset:3px; text-decoration-thickness:1px}
a:hover{color:var(--coral)}
.kicker,.folio,.resource-type,.paper-year,.nav-num,.route-num,.step-time,small,.tag,.chip{
  font-family:var(--atlas-mono)!important; letter-spacing:.09em; text-transform:uppercase;
}
.kicker{color:var(--coral)!important; font-size:11px!important; font-weight:600}
.kicker::before{content:none}
code,kbd,.formula,.num,.stat b,.tile b{font-family:var(--atlas-mono)!important; font-variant-numeric:tabular-nums}
.card,.panel,.box,.tile,.stat,.sysbox,.deepsec,.step-card,.checkpoint,.takeaway{
  background:var(--surface);
  border:1px solid var(--border); border-radius:14px;
  box-shadow:0 10px 28px -24px var(--shadow);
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
.site-nav,.lifecycle-strip,nav{
  backdrop-filter:blur(12px); -webkit-backdrop-filter:blur(12px);
}
.site-nav{background:color-mix(in srgb,var(--surface) 92%,transparent)!important; border:1px solid var(--border)!important; border-radius:14px!important; box-shadow:0 12px 30px -26px var(--shadow)}
.site-nav a{border-radius:9px; font-family:var(--atlas-sans)}
.site-nav a[aria-current="page"],.site-nav a.on,.site-nav a.here{background:var(--atlas-ink); color:var(--atlas-paper)}
.lifecycle-strip a{font-family:var(--atlas-mono); font-size:11px; letter-spacing:.04em}
.mantra span,.mantra>*{border-color:var(--text)!important; font-family:var(--atlas-sans); font-weight:700}
.lead,.intro{font-size:1.08em; color:color-mix(in srgb,var(--text) 88%,var(--muted))}
hr{border:0; border-top:1px solid var(--border)}
body.atlas-page::before,body.atlas-page::after{content:none!important; display:none!important}
@media (max-width:640px){
  h1{letter-spacing:-.02em}
}
body.atlas-sheet{background-image:none}
body.atlas-sheet .top{border-bottom:2px solid var(--ink)}
body.atlas-sheet .kick::before{content:none}
@media print{
  body{background:#fff!important; background-image:none!important}
  body::before,body::after{display:none!important}
  .card,.panel,.box,.tile{box-shadow:none}
  a{color:inherit; text-decoration:none}
}
@media (prefers-reduced-motion:reduce){
  *,*::before,*::after{animation-duration:.01ms!important; animation-iteration-count:1!important; transition-duration:.01ms!important; scroll-behavior:auto!important}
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
