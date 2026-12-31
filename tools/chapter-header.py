#!/usr/bin/env python3
"""Normalize chapter companion links into clean, spaced flex rows.

Idempotent. Preserves every href and label while replacing the old inline
paragraph (negative margin, mixed pills/text/dots) with:
  primary row:   one-pager pill, quiz pill, stage label
  secondary row: lab / timescale links, master-sheet pill
"""
import glob
import html
import re

ANCHOR = re.compile(r'<a\b[^>]*href="([^"]+)"[^>]*>(.*?)</a>', re.S)
STAGE = re.compile(r'Stage:\s*([^<·]+)')
# The three historical shapes of the companion paragraph.
BLOCK = re.compile(
    r'<p(?:\s+style="margin:-12px 0 20px[^"]*"|\s+class="pills")>.*?</p>'
    r'|<p><a class="deeplink" href="\.\./one-pagers/[^"]+">.*?</p>',
    re.S,
)


def clean_text(raw):
    return html.escape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', raw)).strip())


def render(block):
    if 'companion-links' in block or 'Quiz this' not in block:
        return block
    anchors = [(href, clean_text(text)) for href, text in ANCHOR.findall(block)]
    if not anchors:
        return block
    stage_match = STAGE.search(block)
    stage = html.escape(stage_match.group(1).strip()) if stage_match else ''

    primary, secondary = [], []
    for href, text in anchors:
        if 'one-pagers/master.html' in href:
            secondary.append(
                f'<a class="companion-pill companion-outline companion-master" href="{href}">{text}</a>'
            )
        elif '/one-pagers/' in href and not primary:
            primary.append(
                f'<a class="companion-pill companion-solid" href="{href}">{text}</a>'
            )
        elif '/quiz/' in href:
            primary.append(
                f'<a class="companion-pill companion-outline" href="{href}">{text}</a>'
            )
        else:
            secondary.append(f'<a class="companion-text-link" href="{href}">{text}</a>')

    if stage:
        primary.append(f'<span class="companion-stage">Stage: {stage}</span>')
    rows = [f'<div class="companion-primary">{"".join(primary)}</div>']
    if secondary:
        rows.append(f'<div class="companion-secondary">{"".join(secondary)}</div>')
    return (
        '<nav class="companion-links" aria-label="Chapter companions">'
        + ''.join(rows)
        + '</nav>'
    )


changed = []
for path in sorted(glob.glob('*/index.html')):
    source = open(path).read()
    updated, count = BLOCK.subn(lambda m: render(m.group(0)), source)
    if updated != source:
        open(path, 'w').write(updated)
        changed.append(path)
print(f'normalized {len(changed)} chapter headers')
for path in changed:
    print(' ', path)
