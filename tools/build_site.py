"""Build the ES 51 companion site (static HTML) from tools/site_data.py.

Run from the repository root:  python3 tools/build_site.py
Writes index.html, schedule.html, library.html, interactives.html and weeks/week-NN.html.
Assets (images, worksheets, interactives) are copied in by tools/copy_assets.sh.
"""
import os
import sys
from html import escape

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import site_data as D  # noqa: E402

TITLE = "ES 51 Companion"
SUB = "Computer-Aided Machine Design · Spring 2027"


def lec_by_week(w):
    return [l for l in D.LECTURES if l[1] == w]


def module_of(w):
    return next(m for m in D.MODULES if w in m["weeks"])


def resources_for(n):
    return [r for r in D.LIBRARY if n in r["lectures"]]


def page(title, body, depth=0, active=""):
    p = "../" * depth
    nav = [("index.html", "Home"), ("schedule.html", "Schedule"), ("interactives.html", "Interactives"), ("library.html", "Library")]
    links = "".join(f'<a href="{p}{h}"{" class=on" if active == t else ""}>{t}</a>' for h, t in nav)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)} · {TITLE}</title>
<link rel="stylesheet" href="{p}assets/style.css">
</head>
<body>
<header class="top"><div class="wrap">
  <a class="brand" href="{p}index.html"><span class="mark">ES 51</span> <span class="word">Companion</span></a>
  <nav>{links}</nav>
</div></header>
<main class="wrap">
{body}
</main>
<footer class="wrap">ES 51 Computer-Aided Machine Design, Spring 2027. This site holds hands-on demos, interactive activities and further reading.
Assignments, slides, grades and announcements are on Canvas.</footer>
</body>
</html>
"""


def res_item(r, depth=0):
    note = f'<span class="note">{escape(r["note"])}</span>' if r["note"] else ""
    return (f'<li><a href="{escape(r["url"])}" target="_blank" rel="noopener">{escape(r["title"])}</a>'
            f' <span class="kind">{escape(r["kind"])}</span>{note}</li>')


def week_card(w, depth):
    p = "../" * depth
    info = D.WEEKS[w]
    demos = sum(1 for l in lec_by_week(w) if l[0] in D.DEMOS)
    badge = f'<span class="badge">{demos} hands-on demo{"s" if demos != 1 else ""}</span>' if demos else ""
    titles = "".join(f"<li>{escape(l[3])}</li>" for l in lec_by_week(w) if l[4] in "LX")
    return (f'<a class="weekcard" href="{p}weeks/week-{w:02d}.html"><div class="wk">Week {w} <span>{info["dates"]}</span></div>'
            f'{badge}<ul>{titles}</ul></a>')


def build_index():
    mods = ""
    for m in D.MODULES:
        cards = "".join(week_card(w, 0) for w in m["weeks"])
        mods += (f'<section class="module"><h2>Module {m["n"]}: {m["title"]}</h2><p class="lead">{escape(m["about"])}</p>'
                 f'<div class="weekgrid">{cards}</div></section>')
    body = f"""
<section class="hero">
  <h1>Design it, make it, test it.</h1>
  <p>ES 51 follows one robot through three modules. Each lecture comes with ways to learn by doing:
  printed parts to handle in class, interactive pages to explore, and hand-picked videos and guides for going further.</p>
  <div class="cta"><a class="btn" href="schedule.html">Schedule</a><a class="btn ghost" href="interactives.html">Interactives</a>
  <a class="btn ghost" href="library.html">Library</a></div>
</section>
{mods}
"""
    return page("Home", body, 0, "Home")


def build_schedule():
    rows = ""
    for m in D.MODULES:
        rows += f'<tr class="mod"><td colspan="4">Module {m["n"]}: {m["title"]}</td></tr>'
        for w in m["weeks"]:
            info = D.WEEKS[w]
            ls = lec_by_week(w)
            for i, (n, wk, date, title, kind) in enumerate(ls):
                if kind == "L":
                    t = f'<a href="weeks/week-{w:02d}.html#lecture-{n}">{n}. {escape(title)}</a>'
                    if n in D.DEMOS:
                        t += ' <span class="pill">demo</span>'
                elif kind == "X":
                    t = f"<strong>{escape(title)}</strong>"
                else:
                    t = f'<span class="muted">{escape(title)}</span>'
                lab = f'<td rowspan="{len(ls)}">{escape(info["lab"])}</td>' if i == 0 else ""
                wkc = f'<td rowspan="{len(ls)}" class="wkc"><a href="weeks/week-{w:02d}.html">Week {w}</a><br><span class="muted">{info["dates"]}</span></td>' if i == 0 else ""
                rows += f"<tr>{wkc}<td class='date'>{date}</td><td>{t}</td>{lab}</tr>"
            if w == 7:
                rows += '<tr class="gap"><td colspan="4">Spring recess, Mar 13 to 21</td></tr>'
    rows += '<tr class="mod"><td colspan="4">After classes end</td></tr>'
    rows += '<tr><td colspan="2">Reading period, Apr 29 to May 5</td><td colspan="2"><strong>Turf Wars</strong></td></tr>'
    rows += '<tr><td colspan="2">Exam period, May 6 to 15</td><td colspan="2"><strong>Final exam</strong></td></tr>'
    body = f"""<h1>Schedule</h1>
<p class="lead">Lectures meet Monday, Wednesday and Friday. Each week's lab sits next to the lectures that prepare you for it.
Dates and deadlines on Canvas take priority.</p>
<div class="tablewrap"><table class="sched"><thead><tr><th>Week</th><th>Date</th><th>Lecture</th><th>Lab this week</th></tr></thead>
<tbody>{rows}</tbody></table></div>"""
    return page("Schedule", body, 0, "Schedule")


def build_week(w):
    info = D.WEEKS[w]
    m = module_of(w)
    out = []
    for n, wk, date, title, kind in lec_by_week(w):
        if kind == "N":
            out.append(f'<section class="lecture off"><div class="ldate">{date}</div><h2>{escape(title)}</h2></section>')
            continue
        if kind == "X":
            out.append(f'<section class="lecture exam"><div class="ldate">{date}</div><h2>{escape(title)}</h2></section>')
            continue
        idea = D.KEY_IDEAS.get(n)
        idea_html = f'<p class="idea">{escape(idea)}</p>' if idea else ""
        demo = D.DEMOS.get(n)
        demo_html = ""
        if demo:
            itxt, ihref, idesc = demo["interactive"]
            wtxt, whref = demo["worksheet"]
            extra_html = "".join(f'\n  <a class="btn ghost" href="../{h}" target="_blank" rel="noopener">Open: {escape(t)}</a>'
                                 f'\n  <p class="small">{escape(d)}</p>' for t, h, d, *_ in demo.get("extra", []))
            demo_html = f"""<div class="demo">
  <figure><img src="../{demo['image']}" alt="{escape(demo['caption'])}" loading="lazy"><figcaption>{escape(demo['caption'])}</figcaption></figure>
  <div><h3>Hands-on: {escape(demo['title'])}</h3><p>{escape(demo['text'])}</p>
  <a class="btn" href="../{ihref}" target="_blank" rel="noopener">Open: {escape(itxt)}</a>
  <p class="small">{escape(idesc)}</p>{extra_html}
  <p class="small"><a href="../{whref}" target="_blank" rel="noopener">{escape(wtxt)} (PDF)</a></p></div>
</div>"""
        res = resources_for(n)
        res_html = ("<h3>Go further</h3><ul class='res'>" + "".join(res_item(r, 1) for r in res) + "</ul>") if res else ""
        studio = '<p class="muted">Team build time with staff.</p>' if kind == "S" else ""
        if not (idea or demo or res or studio):
            studio = '<p class="muted">Materials for this lecture will appear here.</p>'
        out.append(f'<section class="lecture" id="lecture-{n}"><div class="ldate">{date} · Lecture {n}</div>'
                   f'<h2>{escape(title)}</h2>{idea_html}{demo_html}{res_html}{studio}</section>')
    prev_ = f'<a href="week-{w-1:02d}.html">&larr; Week {w-1}</a>' if w > 1 else "<span></span>"
    next_ = f'<a href="week-{w+1:02d}.html">Week {w+1} &rarr;</a>' if w < 13 else "<span></span>"
    due = f'<div><span class="k">Due</span> {escape(info["due"])}</div>' if info["due"] else ""
    body = f"""<p class="crumb"><a href="../schedule.html">Schedule</a> · Module {m['n']}: {m['title']}</p>
<h1>Week {w} <span class="muted">{info['dates']}</span></h1>
<div class="weekbar"><div><span class="k">Lab</span> {escape(info['lab'])}</div>{due}</div>
{''.join(out)}
<nav class="pager">{prev_}{next_}</nav>"""
    return page(f"Week {w}", body, 1, "Schedule")


def build_library():
    topics = []
    for r in D.LIBRARY:
        if r["topic"] not in topics:
            topics.append(r["topic"])
    lec_title = {l[0]: l[3] for l in D.LECTURES if l[0]}
    lec_week = {l[0]: l[1] for l in D.LECTURES if l[0]}
    secs = ""
    for t in topics:
        items = ""
        for r in [x for x in D.LIBRARY if x["topic"] == t]:
            mods = sorted({module_of(lec_week[n])["n"] for n in r["lectures"]})
            tags = " ".join(f'<a class="tag" href="weeks/week-{lec_week[n]:02d}.html#lecture-{n}" title="{escape(lec_title[n])}">L{n}</a>'
                            for n in r["lectures"])
            note = f'<p class="note">{escape(r["note"])}</p>' if r["note"] else ""
            items += (f'<li data-mods="{" ".join(map(str, mods))}"><div><a href="{escape(r["url"])}" target="_blank" rel="noopener">'
                      f'{escape(r["title"])}</a> <span class="kind">{escape(r["kind"])}</span>{note}</div><div class="tags">{tags}</div></li>')
        secs += f'<section class="topic"><h2>{escape(t)}</h2><ul class="lib">{items}</ul></section>'
    buttons = '<button data-m="all" class="on">All</button>' + "".join(
        f'<button data-m="{m["n"]}">Module {m["n"]}: {m["title"]}</button>' for m in D.MODULES)
    body = f"""<h1>Library</h1>
<p class="lead">Videos, guides and tools that explain ES 51 topics from another angle. None of it is required; all of it is worth your time.
The tags show the lectures each item supports.</p>
<div class="filter" id="filter">{buttons}</div>
{secs}
<script>
document.querySelectorAll('#filter button').forEach(b => b.onclick = () => {{
  document.querySelectorAll('#filter button').forEach(x => x.classList.toggle('on', x === b));
  const m = b.dataset.m;
  document.querySelectorAll('ul.lib li').forEach(li => li.hidden = m !== 'all' && !li.dataset.mods.split(' ').includes(m));
  document.querySelectorAll('section.topic').forEach(s => s.hidden = ![...s.querySelectorAll('li')].some(li => !li.hidden));
}});
</script>"""
    return page("Library", body, 0, "Library")


def build_interactives():
    cards = ""
    for n, demo in sorted(D.DEMOS.items()):
      w = next(l[1] for l in D.LECTURES if l[0] == n)
      for itxt, ihref, idesc, *img in [demo["interactive"]] + list(demo.get("extra", [])):
        cards += (f'<a class="icard" href="{ihref}" target="_blank" rel="noopener"><img src="{img[0] if img else demo["image"]}" alt="" loading="lazy">'
                  f'<div><h3>{escape(itxt)}</h3><p>{escape(idesc)}</p><span class="muted">Week {w}, lecture {n}</span></div></a>')
    body = f"""<h1>Interactives</h1>
<p class="lead">Each one is built from the same model as the part printed for class. They run in any modern browser, on a laptop or a tablet.</p>
<div class="igrid">{cards}</div>"""
    return page("Interactives", body, 0, "Interactives")


def main():
    os.makedirs(os.path.join(ROOT, "weeks"), exist_ok=True)
    files = {"index.html": build_index(), "schedule.html": build_schedule(), "library.html": build_library(),
             "interactives.html": build_interactives()}
    for w in D.WEEKS:
        files[f"weeks/week-{w:02d}.html"] = build_week(w)
    for name, html in files.items():
        open(os.path.join(ROOT, name), "w").write(html)
    print("built", len(files), "pages;", len(D.LIBRARY), "library items")


main()
