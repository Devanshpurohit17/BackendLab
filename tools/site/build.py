"""Build the GitHub Pages site and the README files.

Run from the repository root with a Python that has the project requirements
(Django, SQLAlchemy) installed, because some outputs are recorded live:

    python tools/site/build.py

It writes:
  index.html             the landing page with search and filters
  items/<slug>.html      one page for every lab experiment, lecture and assignment
  <folder>/README.md     one README for every item
  README.md              the repository README
  theory/Assignment/Assignment2/590017030_assignment2.md
"""
import html
import json
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[2]
DATA = Path(__file__).resolve().parent / "data"
REPO = "https://github.com/Devanshpurohit17/BackendLab"
SITE = "https://devanshpurohit17.github.io/BackendLab/"
PY = sys.executable
PBL_REPO = "https://github.com/Devanshpurohit17/Backend-PBL"
OUT = json.loads((DATA / "outputs.json").read_text(encoding="utf8"))
SQL = json.loads((DATA / "sql.json").read_text(encoding="utf8"))
AI = "The code and written answers in this repository were generated with the help of an AI tool, as disclosed under the course AI policy."
DESIGN = "The interface uses Workbench, the shared design system in `tools/design/` (light and dark themes, mobile layout, reduced motion)."
e = html.escape


def sh(cwd, *cmd):
    r = subprocess.run(cmd, cwd=ROOT / cwd, capture_output=True, text=True, encoding="utf8")
    return (r.stdout + r.stderr).strip()


NPM = "npm install\nnpm start"
UV = "pip install -r requirements.txt\nuvicorn main:app --reload"
DJ = "pip install -r requirements.txt\npython manage.py migrate\npython manage.py runserver"
LAB, LEC, ASG = "Lab", "Lecture", "Assignment"

# folder, section, title, aim, how to run, output (None = recorded), live page
ITEMS = [
    ("lab/Exp 1", LAB, "Experiment 1: HTML5 elements", "Build pages with HTML5 elements, plus five practice tasks: blog, form, table, gallery and interactive elements.", "Open index.html in a browser.", "", "index.html"),
    ("lab/Experiment 5", LAB, "Experiment 5: JavaScript arrays, objects and functions", "Use arrays, objects and functions, and build a small library manager.", "node script.js\nnode script2.js\nnode library.js\n# or open index.html to see the output in the page", None, "index.html"),
    ("lab/Experiment07_DOM", LAB, "Experiment 7: ES6 and DOM", "Use ES6 features and change a page through the DOM.", "Serve this folder with Live Server (ES modules do not load from file://).", "", "index.html"),
    ("lab/Experiment08", LAB, "Experiment 8: Event handling", "Build a to-do list using events, delegation and bubbling.", "Open index.html in a browser.", "", "index.html"),
    ("lab/Exp 12", LAB, "Experiment 12: Node, Express and EJS", "Create routes, a calculator API, student management, and EJS pages and forms.", NPM + "\n# open http://localhost:3000", None, ""),
    ("lab/Exp 12B", LAB, "Experiment 12B: State management", "Build a login system and a to-do list using sessions and cookies.", "npm install\nnpm run login   # http://localhost:3000/login\n# or\nnpm run todo    # http://localhost:3000", None, ""),
    ("lab/Experiment13A", LAB, "Experiment 13A: MongoDB and Mongoose", "Register and log in users stored in MongoDB. Passwords are hashed with bcrypt.", "# MongoDB must be running\n" + NPM + "\n# open http://localhost:3000", None, ""),
    ("lab/Experiment15_Django_Todo_App", LAB, "Experiment 15: Django Task Tracker", "Build a Django to-do app with templates, static files and admin.", DJ + "\n# open http://127.0.0.1:8000\n# tests\npython manage.py test", None, ""),
    ("lab/BackendLabExam", LAB, "Lab Exam 01 A: My Notes (re-implementation)", "Add, view, filter and delete notes using Express, EJS and MongoDB. This is a later re-implementation for practice, not the code submitted in the exam.", "# MongoDB must be running\n" + NPM + "\n# open http://localhost:3000/notes", None, ""),
    ("theory/Assignment/NotesApp", ASG, "Assignment 1: Notes App", "Create, edit, delete and search notes saved in localStorage.", "Open index.html in a browser.", "", "index.html"),
    ("theory/Assignment/Assignment2", ASG, "Assignment 2: PostgreSQL JSONB", "Use JSONB in PostgreSQL and compare with MongoDB.", "psql -d your_database -f products.sql\nnpm install\nnpm start", None, ""),
    ("theory/lecture 3", LEC, "Lecture 3: Express and Flask servers", "Create first servers in Express and Flask.", "cd express-demo\nnpm install\nnpm start   # http://localhost:3000/page\n# Flask\ncd flask-demo\npip install -r requirements.txt\npython app.py", None, ""),
    ("theory/lecture 4", LEC, "Lecture 4: HTTP requests", "Send requests with curl and fetch to the lecture 3 server.", "sh requests.sh\nnode fetch.js", None, ""),
    ("theory/lecture 5", LEC, "Lecture 5: REST API with FastAPI", "Create a course CRUD API with a department filter.", UV, None, ""),
    ("theory/lecture 6", LEC, "Lecture 6: Sessions, cookies and query strings", "Compare three ways to keep state.", NPM, None, ""),
    ("theory/lecture 7", LEC, "Lecture 7: Web storage and JSON", "Save objects in localStorage and sessionStorage.", "Open index.html in a browser.", "", "index.html"),
    ("theory/lecture 8", LEC, "Lecture 8: Server-side rendering", "Render pages with EJS and Jinja2 and serve static files.", "cd express-ejs\nnpm install\nnpm start   # http://localhost:3000\n# FastAPI\ncd fastapi-jinja\n" + UV + "   # http://127.0.0.1:8000", None, ""),
    ("theory/lecture 13", LEC, "Lecture 13: SQL and MongoDB", "Do the same student queries in PostgreSQL and MongoDB.", "psql -d student_management -f students.sql\n" + NPM, None, ""),
    ("theory/lecture 14", LEC, "Lecture 14: Schema design and normalization", "Design a library schema and normalize an order table to 3NF. See er-diagram.md.", "psql -d your_database -f library.sql\npsql -d your_database -f orders_3nf.sql", None, ""),
    ("theory/Lecture15", LEC, "Lecture 15: Data modeling", "Create SQLAlchemy and Mongoose models with validation. See ecommerce-model.md.", "pip install -r requirements.txt\npython crud.py\ncd blog\n" + NPM, None, ""),
    ("theory/Lecture19_RESTful_APIs", LEC, "Lecture 19: Implementing REST APIs", "Build a student API with filters, pagination, enrollments and error handling.", UV, None, ""),
    ("theory/Lecture26_Django_Framework", LEC, "Lecture 26: Django framework", "Create a Django project that returns JSON.", DJ, None, ""),
    ("theory/Lecture29_Django_Testing_Debugging", LEC, "Lecture 29: Django testing and debugging", "Test views, a model and a mocked external service.", "pip install -r requirements.txt\npython manage.py test", None, ""),
    ("theory/Lecture_37_Deployment_Environments", LEC, "Lecture 37: Deployment environments", "Read settings and secrets from environment variables.", "npm install\ncp .env.example .env\nnpm start", None, ""),
    ("theory/Lecture_39_Docker_Practical", LEC, "Lecture 39: Docker practical", "Containerize the same Student API in FastAPI and Express.", "docker build -t student-api-fastapi:1.0 fastapi-app\ndocker run -d --name student-fastapi -p 8000:8000 student-api-fastapi:1.0\ndocker build -t student-api-express:1.0 express-app\ndocker run -d --name student-express -p 3000:3000 student-api-express:1.0", None, ""),
    ("theory/Docker_Express_Practical", LEC, "Docker Express practical", "Run an Express app using a Dockerfile and Docker Compose.", "docker compose up --build", None, ""),
    ("theory/Docker_Basic_Commands", LEC, "Docker basic commands", "Run containers, map ports, use networks and volumes, then build, save, load and commit an nginx image.", "bash commands.sh | tee output.txt\n# Windows: run it in Git Bash with Docker Desktop running", None, ""),
]
LIVE = {
    "theory/Docker_Basic_Commands": lambda: (ROOT / "theory/Docker_Basic_Commands/output.txt").read_text(encoding="utf8").strip(),
    "lab/Experiment 5": lambda: "\n".join(sh("lab/Experiment 5", "node", f) for f in ("script.js", "script2.js", "library.js")),
    "lab/Experiment15_Django_Todo_App": lambda: sh("lab/Experiment15_Django_Todo_App", PY, "manage.py", "test", "-v", "2").split("System check")[-1],
    "theory/Lecture29_Django_Testing_Debugging": lambda: sh("theory/Lecture29_Django_Testing_Debugging", PY, "manage.py", "test", "-v", "2").split("System check")[-1],
    "theory/Assignment/Assignment2": lambda: "# PostgreSQL\n" + SQL["Assignment/Assignment2/products.sql"] + "\n\n# MongoDB\n" + sh("theory/Assignment/Assignment2", "node", "products.js"),
    "theory/lecture 13": lambda: "# PostgreSQL\n" + SQL["lecture 13/students.sql"] + "\n\n# MongoDB\n" + sh("theory/lecture 13", "node", "students.js"),
    "theory/lecture 14": lambda: "# library.sql\n" + SQL["lecture 14/library.sql"] + "\n\n# orders_3nf.sql\n" + SQL["lecture 14/orders_3nf.sql"],
    "theory/Lecture15": lambda: sh("theory/Lecture15", PY, "crud.py") + "\n\n# Mongoose\n" + sh("theory/Lecture15/blog", "node", "blog.js"),
}
TECH_ORDER = ["HTML/CSS", "JavaScript", "Node.js", "Express", "EJS", "Sessions", "bcrypt", "MongoDB", "PostgreSQL", "SQLAlchemy", "Django", "FastAPI", "Flask", "Jinja", "Docker"]
SECTIONS = [(LAB, "lab", "Lab experiments", "Hands-on experiments from the lab sessions"),
            (LEC, "lectures", "Theory lectures", "Lecture practicals, from the first server to Docker"),
            (ASG, "assignments", "Assignments", "Graded theory assignments")]
TOPICS = [("Web fundamentals", "HTML5, CSS, JavaScript, ES6, the DOM and browser events.", "Experiments 1 to 8"),
          ("Node.js and Express", "Routing, EJS templates, forms, sessions, cookies and HTTP.", "Experiments 12, 12B · Lectures 3 to 8"),
          ("Databases", "SQL, MongoDB, schema design, normalization, data modeling and JSONB.", "Experiment 13A · Lectures 13 to 15 · Assignment 2"),
          ("Python frameworks", "FastAPI REST APIs, Flask, Django apps, the admin and testing.", "Experiment 15 · Lectures 5, 19, 26, 29"),
          ("Deployment", "Environment variables, Docker containers, Compose and CI/CD.", "Lectures 37 and 39 · Docker hands-on · PBL")]


def files_of(folder):
    r = subprocess.run(["git", "ls-files", "-co", "--exclude-standard", "."], cwd=ROOT / folder, capture_output=True, text=True)
    return sorted(f for f in r.stdout.split("\n") if f and not f.endswith("README.md") and "package-lock" not in f
                  and not f.startswith('"') and "workbench." not in f and "/screenshots/" not in "/" + f)


def tags_of(folder, files, live):
    tags, blob = [], ""
    for f in files:
        if f.endswith(("package.json", "requirements.txt")):
            blob += (ROOT / folder / f).read_text(encoding="utf8").lower()
    names = " ".join(files).lower()
    if "package.json" in names: tags.append("Node.js")
    for k, t in [('"express"', "Express"), ('"ejs"', "EJS"), ("express-session", "Sessions"), ("bcrypt", "bcrypt"), ("mongo", "MongoDB"),
                 ("sqlalchemy", "SQLAlchemy"), ("django", "Django"), ("fastapi", "FastAPI"), ("flask", "Flask"), ("jinja", "Jinja")]:
        if k in blob and t not in tags: tags.append(t)
    if ".sql" in names: tags.append("PostgreSQL")
    if "dockerfile" in names: tags.append("Docker")
    if not tags or (live and "package.json" not in names):
        if ".html" in names: tags.insert(0, "HTML/CSS")
        tags.append("JavaScript")
    return sorted(dict.fromkeys(tags), key=TECH_ORDER.index)


def screenshots_of(folder):
    return sorted(str(p.relative_to(ROOT / folder)).replace("\\", "/") for p in (ROOT / folder).rglob("screenshots/*.png") if "node_modules" not in p.parts)


def slug(folder):
    return re.sub(r"[^a-z0-9]+", "-", folder.lower()).strip("-")


def url(path):
    return quote(path)


# ---------------------------------------------------------------- collect
items = []
for folder, section, title, aim, run, out, live in ITEMS:
    if folder in LIVE:
        out = LIVE[folder]()
    elif out is None:
        out = "\n".join(OUT.get(folder, []))
    out = re.sub(r"\(HTML, \d+ chars\)", "(HTML page)", out)
    files = files_of(folder)
    kicker, _, name = title.partition(": ")
    items.append(dict(folder=folder, section=section, title=title, kicker=kicker, name=name or title, aim=aim, run=run, out=out,
                      live=live, files=files, tags=tags_of(folder, files, live), shots=screenshots_of(folder), slug=slug(folder)))

# ---------------------------------------------------------------- READMEs
for it in items:
    md = f"# {it['title']}\n\n## Aim\n\n{it['aim']}\n\n## Files\n\n" + "\n".join(f"- `{f}`" for f in it["files"]) + f"\n\n## How to run\n\n```text\n{it['run']}\n```\n"
    if it["shots"]:
        md += "\n## Screenshots\n\n" + "\n\n".join(f"![{Path(s).stem.replace('-', ' ')}](<{s}>)" for s in it["shots"]) + f"\n\n{DESIGN}\n"
    if it["out"]: md += f"\n## Output\n\n```text\n{it['out']}\n```\n"
    if it["live"]: md += f"\n## Live page\n\n{SITE}{url(it['folder'])}/{it['live']}\n"
    if "39_Docker" in it["folder"]:
        md += ("\n## Test commands\n\n```text\ncurl http://localhost:8000/health\ncurl http://localhost:8000/students\ncurl http://localhost:3000/health\ncurl http://localhost:3000/students\n```\n\n"
               "## Common problem and solution\n\nIf the API is unreachable, the server may be bound to `127.0.0.1`. Inside a container it must listen on `0.0.0.0`.\n")
    (ROOT / it["folder"] / "README.md").write_text(md, encoding="utf8", newline="\n")

# ---------------------------------------------------------------- shared HTML
THEME_BTN = ('<button class="ghost sm wb-theme" type="button" data-wb-theme><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true">'
             '<circle cx="12" cy="12" r="9"/><path d="M12 3a9 9 0 0 0 0 18z" fill="currentColor"/></svg>Theme</button>')
ARROW = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M7 17 17 7M8 7h9v9"/></svg>'
GH = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-3.2 19.5c.5.1.7-.2.7-.5v-1.7c-2.8.6-3.4-1.3-3.4-1.3-.5-1.2-1.1-1.5-1.1-1.5-.9-.6.1-.6.1-.6 1 .1 1.5 1 1.5 1 .9 1.5 2.4 1.1 2.9.8.1-.6.4-1.1.6-1.3-2.2-.3-4.6-1.1-4.6-5a3.9 3.9 0 0 1 1-2.7 3.6 3.6 0 0 1 .1-2.7s.8-.3 2.8 1a9.5 9.5 0 0 1 5 0c2-1.3 2.8-1 2.8-1 .4 1 .2 2 .1 2.7a3.9 3.9 0 0 1 1 2.7c0 3.9-2.3 4.7-4.6 5 .4.3.7.9.7 1.9v2.8c0 .3.2.6.7.5A10 10 0 0 0 12 2Z"/></svg>'


def head(title, desc, prefix):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="stylesheet" href="{prefix}assets/workbench.css">
<link rel="stylesheet" href="{prefix}assets/site.css">
<script src="{prefix}assets/workbench.js"></script>
</head>
<body class="wb site">
<a class="site-skip" href="#main">Skip to content</a>
<header class="wb-top">
  <div class="wb-top-in">
    <a class="wb-brand" href="{prefix}index.html"><span class="wb-logo">&lt;/&gt;</span><span>BackendLab<small>Devansh Purohit · CSFS3008P</small></span></a>
    <nav class="wb-nav" aria-label="Main">
      <a href="{prefix}index.html#lab">Lab</a><a href="{prefix}index.html#lectures">Lectures</a><a href="{prefix}index.html#assignments">Assignments</a><a href="{REPO}">GitHub</a>
    </nav>
    {THEME_BTN}
  </div>
</header>
'''


FOOT = f'''<footer class="wb-foot"><div class="wb-foot-in"><p>Server programs cannot run on GitHub Pages, so their recorded test output is shown on each item page. {AI}</p><p>&copy; 2026 Devansh Purohit</p></div></footer>
'''


def tag_list(tags):
    return "".join(f"<li>{e(t)}</li>" for t in tags)


# ---------------------------------------------------------------- item pages
(ROOT / "items").mkdir(exist_ok=True)
for old in (ROOT / "items").glob("*.html"):
    old.unlink()
for i, it in enumerate(items):
    prev_it, next_it = items[i - 1] if i else None, items[i + 1] if i + 1 < len(items) else None
    sec = next(s for s in SECTIONS if s[0] == it["section"])
    actions = (f'<a class="wb-btn primary" href="../{url(it["folder"])}/{it["live"]}">Open live page {ARROW}</a>' if it["live"] else "")
    actions += f'<a class="wb-btn" href="{REPO}/tree/main/{url(it["folder"])}">{GH}View code</a>'
    actions += f'<a class="wb-btn ghost" href="{REPO}/blob/main/{url(it["folder"])}/README.md">README</a>'
    body = f'''<main id="main" class="wb-main">
<nav class="site-crumbs" aria-label="Breadcrumb"><a href="../index.html">Home</a><span>/</span><a href="../index.html#{sec[1]}">{e(sec[2])}</a><span>/</span><span aria-current="page">{e(it["kicker"])}</span></nav>
<div class="wb-head site-item-head">
  <p class="wb-kicker">{e(it["section"])} · {e(it["kicker"])}</p>
  <h1>{e(it["name"])}</h1>
  <p class="wb-lead">{e(it["aim"])}</p>
  <ul class="site-tags">{tag_list(it["tags"])}</ul>
  <div class="wb-row site-actions">{actions}</div>
</div>
'''
    if not it["live"]:
        body += '<p class="wb-alert info"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 11v5M12 8h.01"/></svg>This project runs on a server, so it cannot run on GitHub Pages. Follow the steps below to run it on your computer.</p>\n'
    if it["shots"]:
        body += '<section class="site-block"><h2>Screenshots</h2><div class="site-shots">' + "".join(
            f'<figure><a href="../{url(it["folder"])}/{url(s)}"><img src="../{url(it["folder"])}/{url(s)}" alt="{e(it["name"])}: {e(Path(s).stem.replace("-", " "))}" loading="lazy"></a><figcaption>{e(s.replace("screenshots/", ""))}</figcaption></figure>'
            for s in it["shots"]) + "</div></section>\n"
    body += '<div class="site-cols">'
    body += f'<section class="site-block"><h2>How to run</h2><pre class="wb-code">{e(it["run"])}</pre>'
    body += '<h2 style="margin-top:22px">Files</h2><ul class="site-files">' + "".join(
        f'<li><a href="{REPO}/blob/main/{url(it["folder"])}/{url(f)}">{e(f)}</a></li>' for f in it["files"]) + "</ul></section>"
    if it["out"]:
        body += f'<section class="site-block"><h2>Output</h2><div class="wb-console"><div class="wb-console-bar"><i></i><i></i><i></i>recorded output</div><pre>{e(it["out"])}</pre></div></section>'
    body += "</div>\n<nav class=\"site-pager\" aria-label=\"More items\">"
    body += (f'<a class="wb-card link" href="{prev_it["slug"]}.html"><span class="wb-label">Previous</span>{e(prev_it["title"])}</a>' if prev_it else "<span></span>")
    body += (f'<a class="wb-card link next" href="{next_it["slug"]}.html"><span class="wb-label">Next</span>{e(next_it["title"])}</a>' if next_it else "<span></span>")
    body += "</nav>\n</main>\n"
    page = head(f"{it['title']} | BackendLab", it["aim"], "../") + body + FOOT + "</body>\n</html>\n"
    (ROOT / "items" / f"{it['slug']}.html").write_text(page, encoding="utf8", newline="\n")

# ---------------------------------------------------------------- landing page
all_tags = [t for t in TECH_ORDER if any(t in it["tags"] for it in items)]
n_live = sum(1 for it in items if it["live"])
n_shots = sum(len(it["shots"]) for it in items)


def card(it):
    thumb = (f'<img class="site-thumb" src="{url(it["folder"])}/{url(it["shots"][0])}" alt="" loading="lazy">' if it["shots"]
             else f'<div class="site-thumb site-thumb-empty" aria-hidden="true"><span>{e(it["tags"][0] if it["tags"] else "")}</span></div>')
    live = f'<a class="site-live" href="{url(it["folder"])}/{it["live"]}">Live page {ARROW}</a>' if it["live"] else '<span class="wb-badge">Runs locally</span>'
    search = " ".join([it["title"], it["aim"], *it["tags"]]).lower()
    return (f'<article class="site-card" data-section="{it["section"].lower()}" data-live="{1 if it["live"] else 0}" data-tags="{e("|".join(it["tags"]))}" data-search="{e(search)}">'
            f'{thumb}<div class="site-card-body"><p class="site-card-kicker">{e(it["kicker"])}</p>'
            f'<h3><a class="site-card-link" href="items/{it["slug"]}.html">{e(it["name"])}</a></h3><p class="site-card-aim">{e(it["aim"])}</p>'
            f'<ul class="site-tags">{tag_list(it["tags"])}</ul><div class="site-card-foot">{live}<span class="site-more">Details &rarr;</span></div></div></article>')


sections_html = ""
for key, anchor, heading, sub in SECTIONS:
    group = [it for it in items if it["section"] == key]
    sections_html += (f'<section class="site-dir" id="{anchor}" data-dir="{key.lower()}"><div class="site-dir-head"><h2>{e(heading)} <span class="wb-badge">{len(group)}</span></h2><p>{e(sub)}</p></div>'
                      f'<div class="site-grid">{"".join(card(it) for it in group)}</div></section>\n')

topics = "".join(f'<div class="site-topic"><span class="site-topic-n">0{i + 1}</span><h3>{e(t)}</h3><p>{e(d)}</p><p class="site-topic-where">{e(w)}</p></div>' for i, (t, d, w) in enumerate(TOPICS))
options = "".join(f'<option value="{e(t)}">{e(t)}</option>' for t in all_tags)
landing = head("Backend Development | Devansh Purohit", "Backend Development lab experiments, lectures and assignments by Devansh Purohit", "") + f'''<main id="main">
<section class="site-hero">
  <div class="site-hero-in">
    <div>
      <p class="wb-kicker">CSFS3008P · Semester 5 · UPES</p>
      <h1>Backend Development</h1>
      <p class="site-lead">Every lab experiment, lecture practical and assignment from the course, from HTML pages to Express, MongoDB, PostgreSQL, Django, FastAPI and Docker.</p>
      <dl class="site-meta"><div><dt>Student</dt><dd>Devansh Purohit</dd></div><div><dt>SAP ID</dt><dd class="wb-mono">590017030</dd></div><div><dt>Faculty</dt><dd>Dr. Prateek Raj Gautam</dd></div></dl>
      <div class="wb-row"><a class="wb-btn primary" href="#directory">Browse the work</a><a class="wb-btn" href="{REPO}">{GH}Repository</a><a class="wb-btn ghost" href="https://github.com/Devanshpurohit17">GitHub profile</a></div>
    </div>
    <div class="wb-console site-hero-term" aria-hidden="true"><div class="wb-console-bar"><i></i><i></i><i></i>~/BackendLab</div><pre><span class="c-mute">$</span> ls
<span class="c-acc">lab/</span>      {sum(1 for it in items if it["section"] == LAB)} experiments
<span class="c-acc">theory/</span>   {sum(1 for it in items if it["section"] == LEC)} lectures · {sum(1 for it in items if it["section"] == ASG)} assignments
<span class="c-mute">$</span> npm start
Server running at <span class="c-acc">http://localhost:3000</span>
<span class="c-mute">GET</span> /students <span class="c-ok">200</span>
<span class="c-mute">POST</span> /login <span class="c-ok">302</span> -&gt; /dashboard</pre></div>
  </div>
</section>
<div class="wb-main site-landing">
  <div class="wb-stats site-stats">
    <div class="wb-stat acc"><b>{sum(1 for it in items if it["section"] == LAB)}</b><span>Lab experiments</span></div>
    <div class="wb-stat"><b>{sum(1 for it in items if it["section"] == LEC)}</b><span>Theory lectures</span></div>
    <div class="wb-stat"><b>{sum(1 for it in items if it["section"] == ASG)}</b><span>Assignments</span></div>
    <div class="wb-stat"><b>{n_live}</b><span>Live pages</span></div>
    <div class="wb-stat"><b>{len(all_tags)}</b><span>Technologies</span></div>
  </div>
  <section class="site-overview" aria-labelledby="overview-h">
    <h2 id="overview-h">What the course covers</h2>
    <div class="site-topics">{topics}</div>
  </section>
</div>
<div class="site-toolbar" id="directory"><div class="site-toolbar-in">
  <label class="site-search"><span class="wb-sr">Search</span><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg><input id="q" type="search" placeholder="Search, e.g. MongoDB"></label>
  <div class="site-filters" role="group" aria-label="Section"><button type="button" data-f="all" aria-pressed="true">All</button><button type="button" data-f="lab" aria-pressed="false">Lab</button><button type="button" data-f="lecture" aria-pressed="false">Lectures</button><button type="button" data-f="assignment" aria-pressed="false">Assignments</button></div>
  <label class="site-select"><span class="wb-sr">Technology</span><select id="tech"><option value="">All technologies</option>{options}</select></label>
  <label class="wb-check site-livecheck"><input type="checkbox" id="liveOnly"> Live pages only</label>
  <span class="site-count" id="count" aria-live="polite"></span>
</div></div>
<div class="wb-main site-landing">
{sections_html}<section class="site-dir site-pbl" id="pbl"><div class="site-dir-head"><h2>PBL Assignment</h2><p>Kept in its own repository, because its GitHub Actions pipeline needs one</p></div>
<a class="wb-card link site-pbl-card" href="{PBL_REPO}"><span class="site-card-kicker">Unit 4 · PBL tasks 1 to 5</span><h3>Student Management API, from Docker to CI/CD</h3><p class="wb-muted">My Lecture 19 FastAPI app with a Dockerfile, Docker Compose, automationTesting.py (29 checks) and a GitHub Action that tests, builds and pushes the image to Docker Hub.</p><ul class="site-tags"><li>FastAPI</li><li>SQLite</li><li>Docker</li><li>GitHub Actions</li></ul><span class="site-live">Open the PBL repository {ARROW}</span></a></section>
<div class="wb-empty" id="empty" hidden>Nothing matches. <button type="button" class="ghost sm" id="reset">Clear filters</button></div>
<p class="site-note">This site has {len(items)} items and {n_shots} screenshots.</p>
</div>
</main>
''' + FOOT + '<script src="assets/site.js"></script>\n</body>\n</html>\n'
(ROOT / "index.html").write_text(landing, encoding="utf8", newline="\n")

# ---------------------------------------------------------------- root README
md = (f"# Backend Development (CSFS3008P)\n\nDevansh Purohit, SAP ID 590017030\n\n**Website:** {SITE}\n\n"
      "![The website on a desktop](<assets/screenshots/site.png>)\n\n")
for key, anchor, heading, sub in SECTIONS:
    md += f"\n## {heading}\n\n| Work | Aim |\n|---|---|\n" + "".join(f"| [{it['title']}](<{it['folder']}>) | {it['aim']} |\n" for it in items if it["section"] == key)
md += (f"\n## PBL Assignment\n\n[PBL Assignment: Student Management API, from Docker to CI/CD]({PBL_REPO}) is in its own repository, "
       "because the course asks for a new repository to test GitHub Actions.\n")
md += ("\n## Interface design\n\nEvery page uses **Workbench**, one design system written for this repository: a charcoal-navy dark theme and a light theme, "
       "mint, amber and coral accents, a system font with a monospace font for code, cards, forms, tables, badges and short transitions. "
       "It follows the system light/dark setting, has a theme switch, works on phones, and turns motion off when the system asks for reduced motion.\n\n"
       "- `tools/design/workbench.css` and `workbench.js` are the source. `python tools/design/sync.py` copies them into each project, so each project still runs on its own.\n"
       "- Express apps without a static folder get `views/partials/workbench.ejs`, so their server code did not change.\n"
       "- Only HTML, CSS, client-side JavaScript and templates were changed. Routes, APIs, databases, sessions and Docker files are unchanged.\n"
       "\n## Rebuilding the site and screenshots\n\n```text\npython tools/site/build.py      # index.html, items/*.html and every README\nnode tools/screens/shoot.mjs    # screenshots (start the apps first, see tools/screens/README.md)\n```\n")
md += f"\n## AI use disclosure\n\n{AI}\n"
(ROOT / "README.md").write_text(md, encoding="utf8", newline="\n")

# ---------------------------------------------------------------- Assignment 2 answer file
src = (ROOT / "theory/Assignment/Assignment2/products.sql").read_text(encoding="utf8")
js = (ROOT / "theory/Assignment/Assignment2/products.js").read_text(encoding="utf8")
a2 = "\n".join(["# Assignment 2: PostgreSQL JSONB", "", "590017030, Devansh Purohit", "", "## Part A", "", (DATA / "assignment2-part-a.md").read_text(encoding="utf8")])
a2 += f"\n## Part B\n\n### Tasks 1 to 6 (PostgreSQL)\n\n```sql\n{src}```\n\n### Task 7 (MongoDB)\n\n```javascript\n{js}```\n\n### Output\n\n```text\n{next(it['out'] for it in items if it['folder'] == 'theory/Assignment/Assignment2')}\n```\n"
(ROOT / "theory/Assignment/Assignment2/590017030_assignment2.md").write_text(a2, encoding="utf8", newline="\n")
print(len(items), "items,", n_shots, "screenshots")
