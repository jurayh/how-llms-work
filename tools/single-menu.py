"""One menu site-wide.

Replaces the old pair (chapter site-nav + lifecycle strip, which listed the
same chapters twice) with a single sticky menu in reading order, interludes
in place and companions at the end. Idempotent: rerun after adding a page.
One-pager sheets keep their single contextual sheetnav (print-friendly);
missing sheetnavs are added and a Quiz link ensured.
"""
import glob, os, re

os.chdir(os.path.expanduser('~/workspace/how-llms-work'))

# slug, number, label, title, kind
ITEMS = [
    ('', '', 'Home', 'Home', 'home'),
    ('math', '00', 'Math', 'Chapter 0: Math Foundations', ''),
    ('neural-networks', '01', 'Neural', 'Chapter 1: Neural Networks', ''),
    ('core-ml', '', 'Core', 'Core ML interlude', 'interlude'),
    ('embeddings', '02', 'Embed', 'Chapter 2: Embeddings', ''),
    ('transformer', '03', 'Transf.', 'Chapter 3: The Transformer', ''),
    ('tokenization', '04', 'Tokens', 'Chapter 4: Tokenization', ''),
    ('data', '', 'Data', 'Data interlude', 'interlude'),
    ('pretraining', '', 'Pretrain', 'Pretraining interlude', 'interlude'),
    ('training', '05', 'Train', 'Chapter 5: Training', ''),
    ('multimodal', '06', 'Multi', 'Chapter 6: Multimodal', ''),
    ('principles', '', 'Atlas', 'Principles Atlas interlude', 'interlude'),
    ('post-training', '07', 'Post', 'Chapter 7: Post-training', ''),
    ('inference', '08', 'Infer', 'Chapter 8: Inference', ''),
    ('reasoning', '09', 'Reason', 'Chapter 9: Reasoning', ''),
    ('agents', '10', 'Agents', 'Chapter 10: Agents', ''),
    ('state-of-llms', '11', 'State', 'Chapter 11: State of LLMs', ''),
    ('systems', '12', 'Systems', 'Chapter 12: Systems', ''),
    ('evaluation', '13', 'Eval', 'Chapter 13: Evaluation', ''),
    ('interpretability', '', 'Interp.', 'Interpretability interlude', 'interlude'),
    ('interpretability', '', 'Interp.', 'Interpretability interlude', 'interlude'),
    ('rag', '14', 'RAG', 'Chapter 14: RAG', ''),
    ('production', '15', 'Prod', 'Chapter 15: Production', ''),
    ('futures', '16', 'Futures', 'Chapter 16: Futures', ''),
    ('glossary', '', 'Glossary', 'Glossary', 'companion'),
    ('notebooks', '', 'Notebook', 'PyTorch Notebook', 'companion'),
    ('quiz', '', 'Quiz', 'Quiz', 'companion'),
    ('one-pagers', '', 'Sheets', 'One-pagers', 'companion'),
]
CURRENT = {slug: slug for slug, *_ in ITEMS}
CURRENT['notebooks/lab'] = 'notebooks'

def menu(prefix, current):
    links = []
    current_label = 'Home'
    for slug, num, label, title, kind in ITEMS:
        href = (prefix or './') if slug == '' else f'{prefix}{slug}/'
        cur = ' aria-current="page"' if slug == current else ''
        if slug == current:
            current_label = (f'{num} {label}' if num else label)
        cls = f' class="{kind}"' if kind else ''
        num_html = f'<span class="nav-num">{num}</span>' if num else ''
        links.append(f'<a href="{href}"{cls}{cur} title="{title}" aria-label="{title}">'
                     f'{num_html}<span class="nav-label">{label}</span></a>')
    return ('<nav class="site-nav" aria-label="How LLMs Work menu">'
            '<input class="menu-toggle" type="checkbox" id="menu-toggle" aria-label="Toggle menu">'
            f'<label class="menu-button" for="menu-toggle"><span>Menu</span>'
            f'<span class="menu-here">{current_label}</span><span class="menu-caret" aria-hidden="true">▾</span></label>'
            f'<div class="nav-grid">{"".join(links)}</div></nav>')

SHEET_CHAPTER = {
    '00-math': ('../math/', 'Chapter 0 · Math'), '01-neural-networks': ('../neural-networks/', 'Chapter 1 · Neural Networks'),
    '02-embeddings': ('../embeddings/', 'Chapter 2 · Embeddings'), '03-transformer': ('../transformer/', 'Chapter 3 · Transformer'),
    '04-tokenization': ('../tokenization/', 'Chapter 4 · Tokenization'), '05-training': ('../training/', 'Chapter 5 · Training'),
    '06-multimodal': ('../multimodal/', 'Chapter 6 · Multimodal'), '07-post-training': ('../post-training/', 'Chapter 7 · Post-training'),
    '08-inference': ('../inference/', 'Chapter 8 · Inference'), '09-reasoning': ('../reasoning/', 'Chapter 9 · Reasoning'),
    '10-agents': ('../agents/', 'Chapter 10 · Agents'), '11-state-of-llms': ('../state-of-llms/', 'Chapter 11 · State of LLMs'),
    '12-systems': ('../systems/', 'Chapter 12 · Systems'), '13-evaluation': ('../evaluation/', 'Chapter 13 · Evaluation'),
    '14-rag': ('../rag/', 'Chapter 14 · RAG'), '15-production': ('../production/', 'Chapter 15 · Production'),
    '16-futures': ('../futures/', 'Chapter 16 · Futures'), 'core-ml': ('../core-ml/', 'Core ML interlude'),
    'data': ('../data/', 'Data interlude'), 'pretraining': ('../pretraining/', 'Pretraining interlude'),
    'principles': ('../principles/', 'Principles Atlas'), 'interpretability': ('../interpretability/', 'Interpretability interlude'), 'interpretability': ('../interpretability/', 'Interpretability interlude'), 'master': ('../', 'Guide home'),
    'index': ('../', 'Guide chapters'),
}

for f in sorted(glob.glob('**/*.html', recursive=True)):
    s = open(f).read()
    orig = s
    # Drop accumulated nav fix layers and the lifecycle scroll script.
    s = re.sub(r'<style id="(?:nav15-fix|nav16-fix|nav19|lifecycle21|lifecycle-wrap-fix)">.*?</style>', '', s, flags=re.S)
    s = re.sub(r'<script>\(function\(\)\{function init\(\)\{document\.querySelectorAll\("\.lifecycle-strip"\).*?</script>', '', s, flags=re.S)
    # Remove dead lifecycle CSS rules (inside style blocks only) and the
    # exact scroll-centering JS statements.
    def _clean_style(m):
        css = re.sub(r'[^<>{}]*\.lifecycle-strip[^<>{}]*\{[^}]*\}', '', m.group(2))
        return m.group(1) + css + m.group(3)
    s = re.sub(r'(<style[^>]*>)(.*?)(</style>)', _clean_style, s, flags=re.S)
    s = re.sub(r"var strip=document\.querySelector\('\.lifecycle-strip'\);\s*if\(strip\)\{var here=strip\.querySelector\('\.here'\);\s*if\(here\)\{strip\.scrollLeft=[^}]*\}\}", '', s)
    # Remove the duplicate lifecycle strip wherever it sits.
    s = re.sub(r'<nav class="lifecycle-strip"[^>]*>.*?</nav>', '', s, flags=re.S)
    if f.startswith('one-pagers/'):
        name = os.path.basename(f)[:-5]
        if 'class="sheetnav"' not in s:
            href, label = SHEET_CHAPTER[name]
            nav = (f'<nav class="sheetnav" aria-label="One-pager navigation">'
                   f'<a class="primary" href="{href}">← {label}</a><a href="../">Guide home</a>'
                   f'<a href="index.html">All one-pagers</a><a href="master.html">Master sheet</a>'
                   f'<a href="../quiz/">Quiz</a></nav>')
            s = re.sub(r'(<main class="sheet">)', r'\1' + nav, s, count=1)
        elif '../quiz/' not in re.search(r'<nav class="sheetnav"[^>]*>.*?</nav>', s, re.S).group(0):
            s = re.sub(r'(<nav class="sheetnav"[^>]*>.*?)(</nav>)', r'\1<a href="../quiz/">Quiz</a>\2', s, count=1, flags=re.S)
    else:
        slug = os.path.dirname(f)
        prefix = '../' * (slug.count('/') + 1) if slug else ''
        nav = menu(prefix, CURRENT.get(slug, ''))
        if 'class="site-nav"' in s:
            s = re.sub(r'<nav class="site-nav"[^>]*>.*?</nav>', lambda m: nav, s, count=1, flags=re.S)
        elif f == 'quiz/index.html':
            s = re.sub(r'<nav aria-label="Companion">.*?</nav>', lambda m: nav, s, count=1, flags=re.S)
        else:
            raise SystemExit(f'no menu anchor in {f}')
    if s != orig:
        open(f, 'w').write(s)
    print(f, 'changed' if s != orig else 'same')
