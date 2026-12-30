#!/usr/bin/env python3
"""Give every guide part a stable, directly linkable anchor.

Idempotent. Existing ids are never changed. Missing ids are added to
headings (h1-h4) from their text, and to section/article/details blocks
that contain no heading. A small unobtrusive copy-link affordance and
hash-activation script (opens details, activates tour panels, scrolls
clear of the sticky menu) is injected before </body> on every page.
"""
import glob
import os
import re
import unicodedata
from html.parser import HTMLParser

os.chdir(os.path.expanduser("~/workspace/how-llms-work"))

VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input",
        "link", "meta", "param", "source", "track", "wbr"}
GENERIC = {"eli5", "history", "numbers", "lab", "tour", "appendix",
           "deep-dive", "further-reading", "summary", "overview",
           "takeaway", "checkpoint", "example", "examples"}

BLOCK = r'''<!-- deep-links --><style id="deep-links-style">
.deep-link{display:inline-block;margin-left:.38em;padding:0 .18em;border-radius:6px;
  color:var(--muted,#5D6661);font-family:var(--atlas-mono,ui-monospace,monospace);
  font-size:.68em;font-weight:600;line-height:1.4;text-decoration:none;vertical-align:.12em;
  opacity:0;transition:opacity .15s ease,color .15s ease}
h1:hover>.deep-link,h2:hover>.deep-link,h3:hover>.deep-link,h4:hover>.deep-link,
h1:focus-within>.deep-link,h2:focus-within>.deep-link,h3:focus-within>.deep-link,
h4:focus-within>.deep-link{opacity:.75}
.deep-link:hover,.deep-link:focus-visible{opacity:1;color:var(--coral,#A93412)}
.deep-link.copied{opacity:1;color:var(--teal,#0E6E6E)}
@media (hover:none){.deep-link{opacity:.38}}
.deep-target{outline:2px solid color-mix(in srgb,var(--amber,#C88719) 65%,transparent);
  outline-offset:6px;border-radius:6px}
@media print{.deep-link{display:none!important}}
</style><script id="deep-links-script">(function(){
"use strict";
function headingText(h){var c=h.cloneNode(true);var l=c.querySelector(".deep-link");
  if(l)l.remove();return c.textContent.replace(/\s+/g," ").trim();}
document.querySelectorAll("h1[id],h2[id],h3[id],h4[id]").forEach(function(h){
  if(h.querySelector(":scope > .deep-link")||h.closest("a"))return;
  var a=document.createElement("a");
  a.className="deep-link";a.href="#"+h.id;a.textContent="#";
  a.title="Copy link to this section";
  a.setAttribute("aria-label","Copy link to section: "+headingText(h));
  a.addEventListener("click",function(ev){
    ev.preventDefault();
    var url=location.href.split("#")[0]+"#"+h.id;
    function done(){a.textContent="✓";a.classList.add("copied");
      a.title="Link copied";
      setTimeout(function(){a.textContent="#";a.classList.remove("copied");
        a.title="Copy link to this section";},1500);}
    if(navigator.clipboard&&navigator.clipboard.writeText){
      navigator.clipboard.writeText(url).then(done,function(){fallback();});
    }else fallback();
    function fallback(){var t=document.createElement("textarea");t.value=url;
      t.style.position="fixed";t.style.opacity="0";document.body.appendChild(t);
      t.select();try{document.execCommand("copy");done();}catch(e){}
      t.remove();}
    if(history.pushState)history.pushState(null,"","#"+h.id);
    else location.hash=h.id;
    highlight(h);
  });
  h.appendChild(a);
});
function highlight(el){
  document.querySelectorAll(".deep-target").forEach(function(x){
    x.classList.remove("deep-target");});
  el.classList.add("deep-target");
  setTimeout(function(){el.classList.remove("deep-target");},2400);
}
function activatePanel(panel){
  var panels=Array.prototype.slice.call(
    document.querySelectorAll("section.panel[data-panel],section.panel[data-step]"));
  var idx=panels.indexOf(panel);if(idx<0)return;
  /* Sync the page's own tour state when its step buttons are identifiable,
     so prev/next continue from the linked step. */
  var nav=document.getElementById("stepnav");
  var btn=null;
  if(nav){
    btn=nav.querySelector('button[data-action="goto"][data-val="'+idx+'"]')||
        nav.querySelector('button[data-step="'+idx+'"]')||
        nav.querySelectorAll("button")[idx]||null;
  }
  if(btn&&!btn.classList.contains("on"))btn.click();
  panels.forEach(function(p){
    var on=p===panel;
    p.classList.toggle("on",on);
    p.style.display=on?"block":"none";
  });
  if(nav)nav.querySelectorAll("button").forEach(function(b,j){
    b.classList.toggle("on",j===idx);
    if(j===idx)b.setAttribute("aria-current","step");
    else b.removeAttribute("aria-current");
  });
}
function activateHash(scroll){
  if(!location.hash||location.hash.length<2)return;
  var id;
  try{id=decodeURIComponent(location.hash.slice(1));}
  catch(e){id=location.hash.slice(1);}
  var el=document.getElementById(id);if(!el)return;
  var node=el;
  while(node){if(node.tagName==="DETAILS")node.open=true;node=node.parentElement;}
  var panel=el.closest?el.closest("section.panel[data-panel],section.panel[data-step]"):null;
  if(panel)activatePanel(panel);
  if(scroll){
    requestAnimationFrame(function(){
      setTimeout(function(){
        el.scrollIntoView({block:"start",behavior:"auto"});
        highlight(el);
      },60);
    });
  }else highlight(el);
}
window.addEventListener("hashchange",function(){activateHash(true);});
document.addEventListener("click",function(ev){
  var a=ev.target.closest?ev.target.closest('a[href^="#"]'):null;
  if(a&&!a.classList.contains("deep-link"))
    setTimeout(function(){activateHash(true);},0);
});
activateHash(true);
/* Fonts and scrollytelling observers can shift layout after first paint;
   re-land once shortly after load when arriving on a hash. */
if(location.hash)setTimeout(function(){activateHash(true);},450);
})();</script><!-- /deep-links -->'''


def slugify(text):
    text = unicodedata.normalize("NFKD", text)
    text = text.encode("ascii", "ignore").decode()
    text = text.replace("&", " and ").replace("'", "")
    text = re.sub(r"[^A-Za-z0-9]+", "-", text).strip("-").lower()
    if len(text) > 80:
        text = text[:80].rsplit("-", 1)[0].strip("-")
    return text


class Collector(HTMLParser):
    def __init__(self, source):
        super().__init__(convert_charrefs=True)
        self.source = source
        self.line_starts = [0]
        for m in re.finditer("\n", source):
            self.line_starts.append(m.end())
        self.stack = []
        self.elements = []

    def pos_offset(self):
        line, col = self.getpos()
        return self.line_starts[line - 1] + col

    def handle_starttag(self, tag, attrs):
        raw = self.get_starttag_text() or ""
        el = {
            "tag": tag,
            "attrs": dict(attrs),
            "start": self.pos_offset(),
            "raw_len": len(raw),
            "text": [],
            "ancestors": list(self.stack),
            "children": [],
        }
        if self.stack:
            self.stack[-1]["children"].append(el)
        self.elements.append(el)
        if tag not in VOID:
            self.stack.append(el)

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if self.stack and self.stack[-1]["tag"] == tag:
            self.stack.pop()

    def handle_endtag(self, tag):
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i]["tag"] == tag:
                del self.stack[i:]
                break

    def handle_data(self, data):
        for el in self.stack:
            if len(el["text"]) < 40:
                el["text"].append(data)


def text_of(el):
    return re.sub(r"\s+", " ", "".join(el["text"])).strip()


def has_descendant_heading(el):
    for child in el["children"]:
        if child["tag"] in ("h1", "h2", "h3", "h4"):
            return True
        if has_descendant_heading(child):
            return True
    return False


def ancestor_id(el):
    for anc in reversed(el["ancestors"]):
        aid = anc["attrs"].get("id")
        if aid:
            return aid
    return None


def unique_slug(base, el, taken):
    if not base:
        base = "section"
    candidates = []
    if base not in GENERIC:
        candidates.append(base)
    ctx = ancestor_id(el)
    if ctx:
        candidates.append(slugify(ctx + "-" + base))
    candidates.append(base)
    for cand in candidates:
        if cand and cand not in taken:
            taken.add(cand)
            return cand
    stem = candidates[0] if candidates else base
    n = 2
    while f"{stem}-{n}" in taken:
        n += 1
    taken.add(f"{stem}-{n}")
    return f"{stem}-{n}"


def process(path):
    source = open(path).read()
    source = re.sub(r"<!-- deep-links -->.*?<!-- /deep-links -->", "",
                    source, flags=re.S)
    parser = Collector(source)
    parser.feed(source)
    taken = {el["attrs"]["id"] for el in parser.elements
             if el["attrs"].get("id")}
    insertions = []  # (offset, text)

    def add_id(el, base):
        slug = unique_slug(base, el, taken)
        el["attrs"]["id"] = slug
        raw_end = el["start"] + el["raw_len"]
        insert_at = raw_end - (2 if source[raw_end - 2:raw_end] == "/>" else 1)
        insertions.append((insert_at, f' id="{slug}"'))
        return slug

    added = 0
    for el in parser.elements:
        if el["tag"] in ("h1", "h2", "h3", "h4") and not el["attrs"].get("id"):
            base = slugify(text_of(el) or el["attrs"].get("aria-label", ""))
            add_id(el, base)
            added += 1
    for el in parser.elements:
        if (el["tag"] in ("section", "article", "details")
                and not el["attrs"].get("id")
                and not has_descendant_heading(el)):
            label = (el["attrs"].get("aria-label")
                     or text_of(el)[:60]
                     or el["attrs"].get("class", ""))
            add_id(el, slugify(label))
            added += 1

    for offset, text in sorted(insertions, reverse=True):
        source = source[:offset] + text + source[offset:]

    if "</body>" in source:
        source = source.replace("</body>", BLOCK + "</body>", 1)
    else:
        source += BLOCK
    open(path, "w").write(source)
    return added


if __name__ == "__main__":
    total = 0
    for f in sorted(glob.glob("**/*.html", recursive=True)):
        n = process(f)
        total += n
        print(f, f"+{n} ids")
    print("total added", total)
