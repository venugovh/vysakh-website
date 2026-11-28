#!/usr/bin/env python3
"""Static site generator. Content lives in content.py. Run: python3 build.py"""
import os, html, re
from content import *
OUT = os.path.dirname(os.path.abspath(__file__))
e = lambda s: html.escape(s, quote=True)

def write(path, content):
    full = os.path.join(OUT, path); os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, "w").write(content)

THEME_INIT = "<script>(function(){var t;try{t=localStorage.getItem('theme')}catch(e){}if(!t)t=matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light';document.documentElement.setAttribute('data-theme',t)})()</script>"
ICON_MOON = '<svg class="moon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/></svg>'
ICON_SUN = '<svg class="sun" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="12" r="4.5"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg>'

def page(rel, title, body, active, desc=""):
    items = [("home","index.html","Home"),("exp","experience.html","Experience"),("research","research/index.html","Research"),
             ("pubs","publications.html","Publications"),("cv","cv.html","CV")]
    nav = "".join(f'<li><a href="{rel}{h}" class="{"on" if k==active else ""}">{t}</a></li>' for k,h,t in items)
    return f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)} · {NAME}</title><meta property="og:site_name" content="{NAME}"><meta property="og:title" content="{e(title)} · {NAME}"><meta property="og:url" content="{SITE}"><meta name="description" content="{e(desc or title)}">
{THEME_INIT}
<link rel="stylesheet" href="{rel}css/site.css">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='7' fill='%231f4e8c'/%3E%3Ctext x='16' y='22' font-family='Georgia,serif' font-size='16' text-anchor='middle' fill='white'%3EVV%3C/text%3E%3C/svg%3E">
</head><body>
<header class="nav"><div class="wrap"><a href="{rel}index.html" class="mark">{NAME}<small>Ph.D. · Lead Engineer</small></a>
<nav><ul>{nav}</ul><button class="menu-btn" id="menu-btn" type="button" aria-label="Menu">Menu</button>
<button class="theme-btn" id="theme-btn" type="button" aria-label="Toggle light and dark theme" title="Toggle light / dark">{ICON_MOON}{ICON_SUN}</button></nav></div></header>
<main>{body}</main>
<footer><div class="wrap"><span>© <span id="yr"></span> {NAME}</span><span>Views are my own · <a href="{SCHOLAR}" target="_blank" rel="noopener">Google Scholar</a></span></div></footer>
<script src="{rel}js/demos.js"></script></body></html>'''

def fig(rel, f, cap, src):
    path = f"{rel}img/fig/{f}"
    return f'<figure class="fig-img"><div class="plate"><img src="{path}" alt="{e(re.sub("<[^>]+>","",cap))}" loading="lazy"></div><figcaption>{cap} <span style="opacity:.75">({e(src)})</span></figcaption></figure>'

def pub_by(i): return next(p for p in PUBS if p["id"] == i)
def pub_html(p, rel, link_project=True):
    authors = e(p["authors"]).replace("V. Venugopal", '<b class="me">V. Venugopal</b>')
    link = f' · <a href="https://doi.org/{p["doi"]}" target="_blank" rel="noopener">doi:{p["doi"]}</a>' if p.get("doi") else (f' · <a href="{p["url"]}" target="_blank" rel="noopener">publisher page</a>' if p.get("url") else '')
    proj = ""
    if link_project:
        for pid, pr in PROJECTS.items():
            if p["id"] in pr["papers"]: proj = f' · <a href="{rel}research/{pr["theme"]}/{pid}.html">project →</a>'; break
    return f'<div class="pub" data-k="{p["k"]}"><div class="t">{e(p["title"])}</div><div class="m">{authors} · <em>{e(p["venue"])}</em>, {p["year"]}{link}{proj}</div></div>'

def social(rel=""):
    links = [("Google Scholar", SCHOLAR), ("LinkedIn", LINKEDIN), ("ORCID", ORCID), ("ResearchGate", RESEARCHGATE)]
    out = "".join(f'<a href="{u}" target="_blank" rel="noopener">{t}</a>' for t,u in links if u)
    if EMAIL: out += f'<a href="mailto:{EMAIL}">Email</a>'
    return f'<div class="social">{out}</div>'

def tile(href, img, k, title, text, more):
    return f'<a class="tile" href="{href}"><div class="img"><img src="{img}" alt="" loading="lazy"></div><div class="txt"><div class="k">{k}</div><h3>{e(title)}</h3><p>{e(text)}</p><span class="more">{more}</span></div></a>'

def demo_block(t):
    return f'''<div class="fig" data-demo="{t["demo"]}"><div class="hint">{e(t["demo_hint"])}</div><h3 style="margin-bottom:12px">{e(t["demo_title"])}</h3>
<canvas></canvas><div class="ctl">{t["demo_controls"]}</div><div class="readout"></div><p class="cap">{e(t["demo_cap"])}</p></div>'''

LEARN_DEMO = '''<div class="fig" data-demo="learn"><div class="hint">Switch between training runs</div><h3 style="margin-bottom:12px">Learning a new machine: hardness prediction for one build</h3><canvas></canvas>
<div class="ctl"><span style="display:flex;gap:6px;flex-wrap:wrap"><button class="btn sm primary" type="button" data-run="0">Run 1: literature only</button><button class="btn sm" type="button" data-run="1">Run 2: + 2 builds</button><button class="btn sm" type="button" data-run="2">Run 3: + 4 builds</button></span></div>
<div class="readout"></div><p class="cap">Values from Table 3 and Fig. 10 of the paper (experiment 5). Each time the new machine's measured builds are added and the network is retrained, the predicted distribution narrows and moves toward the measured hardness.</p></div>'''

HEAT_DEMO = '''<div class="fig" data-demo="heat"><div class="hint">Draw conductive material · Shift-drag or right-drag to erase</div><h3 style="margin-bottom:12px">Interactive: paint a heat sink</h3><canvas></canvas>
<div class="ctl"><label>Conductivity ratio <input type="range" id="ht-k" min="5" max="200" step="5" value="50"><output for="ht-k"></output></label><label><input type="checkbox" id="ht-erase"> Erase mode</label><button class="btn sm" id="ht-clear" type="button">Clear</button></div>
<div class="readout"></div><p class="cap">Illustrative 2D steady heat conduction with uniform heat generation in the low-conductivity region, solved by Gauss–Seidel. The bottom edge is the heat sink; dark cells are high-conductivity material. Moving material changes the peak temperature, which is the objective a thermal topology optimizer minimizes. The heat-exchanger research adds fluid flow, turbulence and pressure drop.</p></div>'''

# ------------------------------------------------------------------ home
def build_index():
    tiles = "".join(tile(f'research/{t["slug"]}/index.html', f'img/thumb/{t["thumb"]}', f'Theme {t["num"]}', t["title"], t["blurb"], f'{len(t["projects"])} project{"s" if len(t["projects"])>1 else ""} · interactive figure →') for t in THEMES)
    feat = ["rl-generative","depowdering","hx-ml"]
    ftiles = "".join(tile(f'research/{PROJECTS[k]["theme"]}/{k}.html', f'img/thumb/{PROJECTS[k]["thumb"]}', PROJECTS[k]["tag"], PROJECTS[k]["title"], PROJECTS[k]["summary"], "Read more →") for k in feat)
    body = f'''
<div class="hero"><div class="wrap"><div>
  <p class="eyebrow">{e(TITLE)} · Ph.D. Mechanical Engineering</p>
  <h1>Computational design for parts that can <em>actually be built</em>.</h1>
  <p class="lede">I'm a Lead Engineer at GE Aerospace Research in Niskayuna, New York. I solve problems in computational geometry, design automation and advanced manufacturing for aerospace applications, bringing topology optimization, machine learning and manufacturing knowledge together in the design model.</p>
  <div class="cta"><a class="btn primary" href="research/index.html">Explore my research</a><a class="btn ghost" href="cv.html">CV</a></div>
  {social()}
</div><img class="portrait" src="img/portrait.png" alt="Portrait of {NAME}"></div></div>
<section><div class="wrap"><div class="sec-head"><div class="sec-num">01 · About</div><h2>Professional journey</h2></div>
<div class="body"><div></div><div class="prose">
<p class="lead">I hold a Ph.D. and M.S. in Mechanical Engineering from the University of Cincinnati, and a bachelor's degree in Mechanical Engineering from Visvesvaraya National Institute of Technology, Nagpur.</p>
<p>My doctoral research developed automated design methods for additive manufacturing. It combines topology optimization, computational geometry, image processing and machine learning so that designs are both high-performing and manufacturable. The dissertation work covers multi-material lattices, tool-accessible supports, reinforcement-learning generative design, and the detection and automated removal of trapped powder.</p>
<p>My graduate training included industry-sponsored work with Raytheon Technologies, Eaton and GE Aerospace. After a fellowship internship at GE Research, I joined the same team full time, where I work with multidisciplinary engineering teams on computational geometry problems that support automated part-design analysis, inspection workflows and manufacturing optimization.</p>
<p>I lead cross-functional technical initiatives and work with business and engineering stakeholders to turn advanced research concepts into production-ready technologies deployed in commercial aerospace products and services.</p>
</div></div></div></section>
<section><div class="wrap"><div class="sec-head"><div class="sec-num">02 · Research</div><h2>Research themes</h2></div>
<div class="tiles">{tiles}</div></div></section>
<section><div class="wrap"><div class="sec-head"><div class="sec-num">03 · Highlights</div><h2>Selected projects</h2></div>
<div class="tiles three">{ftiles}</div></div></section>
<section class="last" id="contact"><div class="wrap"><div class="sec-head"><div class="sec-num">04 · Contact</div><div><h2>Get in touch</h2>
<p style="color:var(--ink-2);max-width:38em;margin-top:10px">I'm open to conversations about computational design, topology optimization, additive manufacturing and research collaborations.</p>{social()}</div></div></div></section>'''
    write("index.html", page("", "Lead Engineer", body, "home", f"{NAME}: Lead Engineer at GE Aerospace Research working on topology optimization, design for additive manufacturing, computational geometry and machine learning."))

# ------------------------------------------------------------------ experience
def build_experience():
    exp = "".join(f'''<li><div class="when">{x["when"]}</div><h3>{e(x["role"])}</h3><div class="where">{e(x["org"])}</div>{f"<p>{e(x['text'])}</p>" if x["text"] else ""}<ul>{"".join(f"<li>{e(b)}</li>" for b in x["bullets"])}</ul></li>''' for x in EXPERIENCE)
    edu = "".join(f'''<li><div class="when">{x["when"]}</div><h3>{e(x["deg"])}</h3><div class="where">{e(x["org"])}{(" · " + x["gpa"]) if x["gpa"] else ""}</div>{f"<p>{x['note']}</p>" if x["note"] else ""}</li>''' for x in EDUCATION)
    grants = "".join(f'<div class="skill"><div class="k">{e(a)}</div><p><b style="color:var(--ink);font-weight:500">{e(b)}</b><br>{e(c)}</p></div>' for a,b,c in GRANTS)
    ment = "".join(f'<div class="skill"><div class="k">{e(y)} · {e(t)}</div><p>{e(topic)}</p></div>' for t,topic,y in MENTORING)
    skills = "".join(f'<div class="skill"><div class="k">{e(a)}</div><p>{e(b)}</p></div>' for a,b in SKILLS)
    ints = "".join(f"<li>{e(x)}</li>" for x in INTERESTS)
    body = f'''<div class="wrap"><div class="crumbs"><a href="index.html">Home</a> / Experience</div>
<div class="page-head"><p class="eyebrow">Education &amp; experience</p><h1>Experience &amp; education</h1><p>From industry-sponsored doctoral research at the University of Cincinnati's Center for Global Design and Manufacturing to computational geometry and design automation at GE Aerospace Research.</p></div></div>
<section class="tight"><div class="wrap"><div class="sec-head"><div class="sec-num">Experience</div><h2>Positions</h2></div><div class="body"><div></div><ol class="tl">{exp}</ol></div></div></section>
<section class="tight"><div class="wrap"><div class="sec-head"><div class="sec-num">Education</div><h2>Degrees</h2></div><div class="body"><div></div><ol class="tl">{edu}</ol></div></div></section>
<section class="tight"><div class="wrap"><div class="sec-head"><div class="sec-num">Funding</div><h2>Research &amp; industry proposals</h2></div><div class="body"><div><p style="font-size:14px;color:var(--ink-3)">Presented research ideas to funding organizations and helped my advisor write the proposals.</p></div><div class="skills">{grants}</div></div></div></section>
<section class="tight"><div class="wrap"><div class="sec-head"><div class="sec-num">Mentoring</div><h2>Student mentoring</h2></div><div class="body"><div></div><div class="skills">{ment}</div></div></div></section>
<section class="tight last"><div class="wrap"><div class="sec-head"><div class="sec-num">Skills</div><h2>Technical skills &amp; interests</h2></div><div class="body"><div></div><div><div class="skills">{skills}</div>
<div class="prose" style="margin-top:28px"><h3>Research interests</h3><ul>{ints}</ul></div></div></div></div></section>'''
    write("experience.html", page("", "Experience & education", body, "exp"))

# ------------------------------------------------------------------ research
def build_research():
    tiles = "".join(tile(f'{t["slug"]}/index.html', f'../img/thumb/{t["thumb"]}', f'Theme {t["num"]}', t["title"], t["blurb"], f'{len(t["projects"])} project{"s" if len(t["projects"])>1 else ""} →') for t in THEMES)
    ch = [("1","Multi-material lattice optimization","mm-lattice-to","Gradient-based optimization"),("2","Tool-accessible supports","support-access","Manufacturing filter"),
          ("3","RL generative design","rl-generative","Reinforcement learning"),("4","Powder entrapment metric","powder-metric","Computational geometry"),("5","Automated depowdering","depowdering","Graph search")]
    chs = "".join(f'<li><b><a href="{PROJECTS[s]["theme"]}/{s}.html">Chapter {n} · {t}</a></b> · {m}</li>' for n,t,s,m in ch)
    dot = lambda v: '●' if v else '–'
    rows = [("1 · Lattice optimization",1,1,0,1,0),("2 · Tool-accessible supports",1,1,0,1,1),("3 · RL generative design",1,1,1,0,1),("4 · Powder entrapment metric",0,0,0,1,1),("5 · Automated depowdering",0,1,0,1,1)]
    table = "".join(f'<tr><td>{r[0]}</td>' + "".join(f'<td style="text-align:center;color:var(--accent)">{dot(v)}</td>' for v in r[1:]) + '</tr>' for r in rows)
    body = f'''<div class="wrap"><div class="crumbs"><a href="../index.html">Home</a> / Research</div>
<div class="page-head"><p class="eyebrow">Research</p><h1>Research themes</h1><p>My research closes the gap between designing efficient, lightweight parts and actually manufacturing them. Each theme page has an interactive figure that runs the core idea in your browser, followed by its projects with figures, results and papers.</p></div></div>
<section class="tight"><div class="wrap"><div class="tiles">{tiles}</div></div></section>
<section class="tight"><div class="wrap"><div class="sec-head"><div class="sec-num">Dissertation</div><h2>Five chapters, one thread</h2></div>
<div class="body"><div></div><div class="prose"><p class="lead">Design with manufacturing in mind: each chapter moves a downstream manufacturing decision upstream, into the digital model, before anything is printed.</p>
<ol class="steps">{chs}</ol>
<div style="overflow-x:auto"><table style="border-collapse:collapse;font-size:14.5px;width:100%;max-width:46em;color:var(--ink-2)">
<thead><tr style="text-align:left;border-bottom:1px solid var(--rule)"><th style="padding:8px 6px">Chapter</th><th style="padding:8px 6px">Physics simulation</th><th style="padding:8px 6px">Optimization</th><th style="padding:8px 6px">Machine learning</th><th style="padding:8px 6px">Geometry processing</th><th style="padding:8px 6px">Process automation</th></tr></thead>
<tbody>{table.replace("<td>","<td style='padding:8px 6px;border-bottom:1px solid var(--rule)'>").replace('<td style="text-align', '<td style="padding:8px 6px;border-bottom:1px solid var(--rule);text-align')}</tbody></table></div>
<p style="font-size:14px;color:var(--ink-3);margin-top:14px">Ph.D. dissertation: <em>Design Optimization and Machine Learning Methods for Additive Manufacturing</em>, University of Cincinnati, 2023.</p>
</div></div></div></section>'''
    write("research/index.html", page("../", "Research", body, "research"))

    for i, t in enumerate(THEMES):
        rel = "../../"
        ptiles = "".join(tile(f'{pid}.html', f'{rel}img/thumb/{PROJECTS[pid]["thumb"]}', PROJECTS[pid]["period"], PROJECTS[pid]["title"], PROJECTS[pid]["summary"], "Project details →") for pid in t["projects"])
        pubs = "".join(pub_html(p, rel) for p in sorted(PUBS, key=lambda p: -p["year"]) if t["slug"] in p["k"].split())
        prev = THEMES[i-1] if i > 0 else None; nxt = THEMES[i+1] if i < len(THEMES)-1 else None
        pager = '<div class="pager"><span>' + (f'<small>Previous theme</small><a href="../{prev["slug"]}/index.html">← {e(prev["short"])}</a>' if prev else '') + '</span><span style="text-align:right">' + (f'<small>Next theme</small><a href="../{nxt["slug"]}/index.html">{e(nxt["short"])} →</a>' if nxt else '') + '</span></div>'
        body = f'''<div class="wrap"><div class="crumbs"><a href="{rel}index.html">Home</a> / <a href="../index.html">Research</a> / {e(t["short"])}</div>
<div class="page-head"><p class="eyebrow">Theme {t["num"]}</p><h1>{e(t["title"])}</h1>{"".join(f"<p>{e(x)}</p>" for x in t["intro"][:1])}</div></div>
<section class="tight"><div class="wrap"><div class="sec-head"><div class="sec-num">Projects</div><h2>Work in this theme</h2></div><div class="tiles {"three" if len(t["projects"])>2 else ""}">{ptiles}</div></div></section>
<section class="tight"><div class="wrap"><div class="body"><div class="sec-num">Try it</div><div>{demo_block(t)}<div class="prose">{"".join(f"<p>{e(x)}</p>" for x in t["intro"][1:])}</div></div></div></div></section>
<section class="tight last"><div class="wrap"><div class="sec-head"><div class="sec-num">Papers</div><h2>Related publications</h2></div><div class="body"><div></div><div>{pubs}{pager}</div></div></div></section>'''
        write(f"research/{t['slug']}/index.html", page(rel, t["title"], body, "research", t["blurb"]))

        for j, pid in enumerate(t["projects"]):
            pr = PROJECTS[pid]
            kpis = "".join(f'<div class="kpi"><b>{e(a)}</b><span>{e(b)}</span></div>' for a,b in pr["kpis"])
            figs = pr["figs"]
            fightml = fig(rel, *figs[0]) if len(figs) == 1 else (fig(rel, *figs[0]) + ('<div class="fig-row">' + "".join(fig(rel, *f) for f in figs[1:]) + '</div>'))
            papers = "".join(pub_html(pub_by(x), rel, link_project=False) for x in pr["papers"])
            if pr.get("thesis"): papers += f'<div class="pub"><div class="t">{e(THESES[1]["title"])}</div><div class="m">{e(THESES[1]["kind"])}, 2019 · <a href="{THESES[1]["url"]}" target="_blank" rel="noopener">OhioLINK</a></div></div>'
            if pid == "cranial": papers += f'<div class="pub"><div class="t"><span class="tag">Patent</span>{e(PATENT)}</div></div>'
            extra_demos = ""
            for dm in pr.get("demos", []):
                if dm == "hull": extra_demos += demo_block(next(th for th in THEMES if th["demo"] == "hull"))
                if dm == "learn": extra_demos += LEARN_DEMO
            papersec = (f'<section class="tight last"><div class="wrap"><div class="sec-head"><div class="sec-num">Papers</div><h2>Publications</h2></div><div class="body"><div></div><div>{papers}{pager}</div></div></div></section>' if papers else f'<section class="tight last"><div class="wrap">{pager}</div></section>')
            aside = "".join(f'<div class="aside"><h4>{e(a)}</h4>{e(b)}</div>' for a,b in pr["aside"])
            others = [x for x in t["projects"] if x != pid]
            more = "".join(f'<div class="aside"><h4>More in this theme</h4><a href="{x}.html">{e(PROJECTS[x]["title"])}</a></div>' for x in others[:2])
            p_prev = t["projects"][j-1] if j > 0 else None; p_next = t["projects"][j+1] if j < len(t["projects"])-1 else None
            pager = '<div class="pager"><span>' + (f'<small>Previous project</small><a href="{p_prev}.html">← {e(PROJECTS[p_prev]["title"])}</a>' if p_prev else f'<small>Back to</small><a href="index.html">← {e(t["short"])}</a>') + '</span><span style="text-align:right">' + (f'<small>Next project</small><a href="{p_next}.html">{e(PROJECTS[p_next]["title"])} →</a>' if p_next else f'<small>Back to</small><a href="../index.html">All research →</a>') + '</span></div>'
            body = f'''<div class="wrap"><div class="crumbs"><a href="{rel}index.html">Home</a> / <a href="../index.html">Research</a> / <a href="index.html">{e(t["short"])}</a> / Project</div>
<div class="page-head"><p class="eyebrow">{e(pr["period"])} · {e(pr["tag"])}</p><h1>{e(pr["title"])}</h1><p>{e(pr["summary"])}</p></div></div>
<section class="tight"><div class="wrap"><div class="kpis">{kpis}</div>
<div class="proj-grid"><div class="prose">{"".join(f"<p{' class=lead' if k==0 else ''}>{e(x)}</p>" for k,x in enumerate(pr["body"]))}</div><div>{aside}{more}</div></div></div></section>
<section class="tight"><div class="wrap"><div class="sec-head"><div class="sec-num">Figures</div><h2>Figures</h2></div>{fightml}{HEAT_DEMO if pr.get("demo_heat") else ""}{extra_demos}<p style="font-size:13.5px;color:var(--ink-3)">Click any figure to enlarge.</p></div></section>
{papersec}'''
            write(f"research/{t['slug']}/{pid}.html", page(rel, pr["title"], body, "research", pr["summary"]))

# ------------------------------------------------------------------ publications
def build_pubs():
    out = ""; last = None
    for p in sorted(PUBS, key=lambda p: -p["year"]):
        if p["year"] != last: out += f'<div class="pub-year">{p["year"]}</div>'; last = p["year"]
        out += pub_html(p, "")
    filt = [("all","All")] + [(t["slug"], t["short"]) for t in THEMES]
    fb = "".join(f'<button type="button" data-k="{k}" class="{"on" if k=="all" else ""}">{e(v)}</button>' for k,v in filt)
    th = "".join(f'<div class="pub"><div class="t"><span class="tag">Thesis</span>{e(t["title"])}</div><div class="m">{e(t["kind"])}, {t["year"]}' + (f' · <a href="{t["url"]}" target="_blank" rel="noopener">OhioLINK</a>' if t.get("url") else "") + '</div></div>' for t in THESES)
    body = f'''<div class="wrap"><div class="crumbs"><a href="index.html">Home</a> / Publications</div>
<div class="page-head"><p class="eyebrow">Publications</p><h1>Publications</h1><p>Journal and conference papers, theses and patents. The live list with citation counts is on <a href="{SCHOLAR}" target="_blank" rel="noopener">Google Scholar</a>.</p></div></div>
<section class="tight"><div class="wrap"><div class="body"><div class="sec-num">Filter</div><div><div class="pub-filter">{fb}</div>{out}</div></div></div></section>
<section class="tight last"><div class="wrap"><div class="body"><div class="sec-num">Theses &amp; IP</div><div>{th}<div class="pub"><div class="t"><span class="tag">Patent</span>{e(PATENT)}</div><div class="m">CranialRebuild · see <a href="research/med/cranial.html">project page</a></div></div></div></div></div></section>'''
    write("publications.html", page("", "Publications", body, "pubs"))

# ------------------------------------------------------------------ CV
def build_cv():
    body = f'''<div class="wrap"><div class="crumbs"><a href="index.html">Home</a> / CV</div>
<div class="page-head"><p class="eyebrow">Curriculum vitae</p><h1>CV</h1>
<div class="toolbar"><a class="btn sm primary" href="cv/Vysakh_Venugopal_CV.pdf" download>Download PDF</a></div></div></div>
<section class="tight last"><div class="wrap">
<object class="pdfbox" data="cv/Vysakh_Venugopal_CV.pdf" type="application/pdf"><p style="padding:20px">Your browser can't display PDFs inline. <a href="cv/Vysakh_Venugopal_CV.pdf">Open the PDF</a>.</p></object>
</div></section>'''
    write("cv.html", page("", "CV", body, "cv"))

if __name__ == "__main__":
    build_index(); build_experience(); build_research(); build_pubs(); build_cv(); print("built")
