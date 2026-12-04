#!/usr/bin/env python3
"""Builds the static portfolio site.

Edit the PROJECTS list (text, photos, order), then run:  python3 build.py
It rewrites index.html, work.html, about.html, contact.html and projects/*.html.
Photos live in images/. Each photo is listed as (file stem, caption); the script
expects images/<stem>.jpg (large) and images/<stem>-sm.jpg (thumbnail).
"""
from html import escape as e
from pathlib import Path

ROOT = Path(__file__).parent
EMAIL = "charleycolby23@gmail.com"
LINKEDIN = "https://www.linkedin.com/in/charley-colby-a67a58193/"

PROJECTS = [
    dict(slug="solar-mouse", cat="coursework", card_photo="solar-mouse-1", status="In testing", title="The Solar Mouse",
         hook="A clip-on handle that keeps solar installers' wrists neutral without slowing them down.",
         card="Ergonomic carry handle for solar installers.",
         specs=[("Course", "Advanced Product Design"), ("School", "CU Boulder"), ("Term", "Fall 2026"), ("Status", "User and stress testing")],
         story=[("The problem", "Installers carry panels by thin aluminum frames all day, and speed matters most to them. Any aid has to improve ergonomics without adding install time."),
                ("Approach", "User interviews, quick pretotypes, then a medium-fidelity prototype that clips onto standard aluminum panel frames with a reversible grip."),
                ("Version 9", "The current Panel Carrier is a two-piece body roughly 6 inches long. I checked how the panel's 6063 aluminum frame handles a 25 kg panel at three grip positions. Peak stress stays under the 97 MPa yield in every case. The worst case, gripping at the slot edge, reaches 26 to 70 MPa, so the frame would yield at 1.4 to 3.7 times the panel's weight."),
                ("Casting test", "I designed a two-part mold and cast a polyurethane handle. The cast part's density and weight didn't suit this handle, but it was a hands-on lesson in mold design and the casting process."),
                ("Where it stands", "In user and stress testing. Next, it moves to a retractable belt clip so there's no extra tool to manage on the roof.")],
         tags=["Human factors", "User interviews", "Fusion", "Stress analysis", "Mold design", "Prototyping"],
         photos=[("solar-mouse-stress", "Panel frame (6063 aluminum) cross-section stress under a 25 kg panel at three grip positions", "fit"),
                 ("solar-mouse-1", "Panel Carrier V9, two-piece body"), ("solar-mouse-2", "Engineering drawing, Panel Carrier V9 (mm)", "fit"),
                 ("solar-mouse-4", "Two-part mold for a cast polyurethane handle")]),
    dict(slug="camping-pad", cat="personal", status="Built", title="Car Camping Pad",
         hook="A sleeping platform built into the back of my SUV, with storage underneath for gear.",
         card="Sleep platform with gear storage below.",
         specs=[("Type", "Personal project"), ("Status", "Built and in use"), ("Materials", "Plywood deck and frame, carpeted top"), ("Layout", "Two open storage bays under the deck")],
         story=[("The build", "A plywood deck sits over a two-bay frame that fits the cargo area, so the top becomes a flat bed and the bays below hold gear and bins. The top is carpeted for comfort and to keep things from sliding."),
                ("Where it stands", "Built and used on trips. Build details, dimensions and lessons for a second version are coming soon.")],
         tags=["Woodworking", "Packaging design", "Vehicle fit"],
         photos=[("camping-pad-1", "Finished platform with carpeted deck"), ("camping-pad-2", "Plywood frame with two storage bays, before carpet")]),
    dict(slug="fork-mount", cat="personal", status="In testing", title="Bikepacking Fork Mount",
         hook="A custom fork mount that carries a stove kit on long bikepacking trips.",
         card="Stove-kit carrier for fork cage mounts.",
         specs=[("Type", "Personal project"), ("Timeline", "Summer 2026 to present"), ("Fits", "Jetboil stove, Voile straps"), ("Material", "Shelled PLA, 3D printed"), ("Status", "Field testing next")],
         story=[("The idea", "Long bikepacking days need the stove kit somewhere stable and easy to reach. A fork mount keeps weight low and frees space in the frame bag."),
                ("How I built it", "Designed and modeled a mount sized around a Jetboil stove, secured with Voile straps. It's 3D printed in PLA with a shelled body and window cutouts to keep weight down."),
                ("Where it stands", "Field testing next. It's the first piece of a personal bikepacking gear line.")],
         tags=["CAD", "3D printing", "Lightweighting", "Bikepacking"],
         photos=[("fork-mount-1", "Printed mount installed on the fork", "fit"), ("fork-mount-2", "CAD model: shelled body with window cutouts to save weight", "fit")]),
    dict(slug="wurlitzer", cat="coursework", status="Complete", title="Wurlitzer 112A Restoration",
         hook="Brought a dead 1955 electric piano back to life.",
         card="Reverse-engineering a 1955 electric piano.",
         specs=[("Type", "Personal project, independent study"), ("School", "Washington and Lee"), ("Year", "2023"), ("Result", "Fully playing, sold to a friend")],
         story=[("The problem", "A non-working 1955 Wurlitzer 112A bought online, with a 2-prong cord, tired electronics and a pedal dampener that had stretched out over 70 years."),
                ("Approach", "Rewired it with a grounded cord, rebuilt the amplifier, resealed the pickup and tuned the tines. Modeled and 3D printed a new dampening mechanism, two hammers and a pedal tensioner."),
                ("Where it stands", "It plays well, and it sold to a close friend.")],
         tags=["Reverse engineering", "Electronics repair", "CAD", "3D printing"],
         photos=[("wurlitzer-1", "Wurlitzer 112A as bought"), ("wurlitzer-2", "Action and tines exposed during the rebuild"), ("wurlitzer-3", "Amplifier and output jack housing")]),
    dict(slug="gi-stethoscope", cat="coursework", status="Complete", title="GI Tract Digital Stethoscope",
         hook="A low-cost digital stethoscope for linking digestive sounds to GI conditions.",
         card="Low-cost device for recording GI sounds.",
         specs=[("Type", "Engineering design"), ("School", "Washington and Lee"), ("Years", "2022 to 2023"), ("Role", "Product design lead, team of 4")],
         story=[("Approach", "Designed and prototyped the device with Arduino and Teensy signal processing and a 3D-printed skin attachment modeled in Inventor, then benchmarked it against a Cardionics stethoscope on GI sounds."),
                ("Where it stands", "The prototype worked, and a new team carried the project through 2024.")],
         tags=["Inventor", "Arduino", "Prototyping", "Team lead"],
         photos=[("gi-stethoscope-1", "Four-sensor array with Teensy board and battery", "fit"), ("gi-stethoscope-2", "Sensor test on a skin phantom", "fit"),
                 ("gi-stethoscope-3", "3D-printed skin attachment, modeled in Inventor", "fit")]),
    dict(slug="pulse-ox", cat="coursework", status="Complete", title="Pulse Oximeter",
         hook="A working finger-sensor prototype that reads heart rate and blood oxygen over Bluetooth.",
         card="Finger sensor with Bluetooth output.",
         specs=[("Type", "Engineering design"), ("School", "Washington and Lee"), ("Term", "Spring 2021")],
         story=[("Approach", "Built and tested an LED and photodiode finger sensor with Arduino signal processing and Bluetooth data transfer to iOS."),
                ("Where it stands", "The prototype read heart rate accurately.")],
         tags=["Arduino", "Sensors", "Circuit design", "Bluetooth"],
         photos=[("pulse-ox-1", "Working prototype: finger sensor and Bluetooth board", "fit"), ("pulse-ox-2", "Photodiode amplifier and LED driver schematic", "fit"),
                 ("pulse-ox-3", "Pulse waveform from the sensor", "fit")]),
    dict(slug="hammock", cat="personal", quiet=True, status="In progress", title="Sewn Camping Hammock",
         hook="A camping hammock I'm sewing to learn soft-goods construction from the ground up.",
         card="Learning soft goods: fabric, webbing and load-bearing seams.",
         specs=[("Type", "Personal project"), ("Timeline", "2026 to present"), ("Category", "Soft goods")],
         story=[("The idea", "Build soft-goods fundamentals on a project that has to hold real weight: fabric and webbing selection, seam construction and load-bearing stitching."),
                ("Where it stands", "In progress. Build photos coming soon.")],
         tags=["Sewing", "Soft goods", "Load testing"], photos=[]),
    dict(slug="frame-bag", cat="personal", quiet=True, status="Planned", title="Triangle Frame Bag",
         hook="A custom-sewn frame bag that fills my bike's main triangle for bikepacking.",
         card="Custom-sewn bag for the main triangle.",
         specs=[("Type", "Personal project"), ("Status", "Planned"), ("Category", "Soft goods")],
         story=[("The idea", "A bag patterned to my frame so it uses the whole triangle without rubbing my knees."),
                ("Where it stands", "Planned. Patterning, fabric choices and build photos coming soon.")],
         tags=["Patterning", "Sewing", "Soft goods"], photos=[]),
    dict(slug="bottle-cage", cat="personal", quiet=True, status="In design", title="Bottle Cage + Repellent Mount",
         hook="A bike bottle cage that also holds a dog repellent canister within reach while riding.",
         card="Bottle cage with a quick-reach repellent holder.",
         specs=[("Type", "Personal project"), ("Status", "Modeled in CAD"), ("Mounts to", "Standard bottle cage bosses")],
         story=[("The idea", "On rural roads a loose dog can show up fast. This keeps a repellent canister where your hand already goes for a bottle."),
                ("Where it stands", "Modeled in CAD. Prototypes and ride testing coming soon.")],
         tags=["CAD", "Cycling", "Hardgoods"], photos=[("bottle-cage-1", "CAD model: bottle cage with side-mounted repellent holder", "fit")]),
]

FEATURED = ["solar-mouse", "fork-mount", "wurlitzer"]

FIT = ' class="fit"'  # a photo listed as (stem, caption, "fit") is shown whole

MARK = ('<svg viewBox="0 0 32 32" aria-hidden="true"><path d="M2 27 L12 9 L17 17 L21 12 L30 27 Z" fill="none" '
        'stroke="currentColor" stroke-width="2.4" stroke-linejoin="round"/><path d="M12 9 L14.5 13.5 L11 15" fill="none" '
        'stroke="#75685b" stroke-width="2.4" stroke-linejoin="round"/></svg>')


def page(title, body, depth=0, active="", desc="", og_img="images/hero-ridge.jpg"):
    up = "../" * depth
    cur = ' aria-current="page"'
    nav = "".join(
        f'<a href="{up}{href}"{cur if key == active else ""}>{label}</a>'
        for key, href, label in [("work", "work.html", "Work"), ("about", "about.html", "About"), ("contact", "contact.html", "Contact")])
    desc = desc or "Charley Colby: mechanical engineer designing outdoor gear. M.S. Mechanical Engineering, CU Boulder."
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{up}{og_img}">
<link rel="icon" href="{up}assets/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@600;700&family=Barlow:wght@400;500;600&display=swap">
<link rel="stylesheet" href="{up}assets/style.css">
</head>
<body>
<header class="site-head"><div class="wrap">
  <a class="brand" href="{up}index.html">{MARK}Charley Colby</a>
  <nav class="site-nav" aria-label="Main">{nav}</nav>
</div></header>
<main>
{body}
</main>
<footer class="site-foot"><div class="wrap">
  <span>Charley Colby · Boulder, Colorado</span>
  <span><a href="mailto:{EMAIL}">{EMAIL}</a> · <a href="{LINKEDIN}" target="_blank" rel="noopener">LinkedIn</a></span>
</div></footer>
<script src="{up}assets/site.js"></script>
</body>
</html>
"""


def media(p, up, cls=""):
    if p["photos"]:
        stem, alt = p["photos"][0][:2]
        stem = p.get("card_photo", stem)
        return f'<img src="{up}images/{stem}-sm.jpg" alt="{e(alt)}" loading="lazy">'
    return f'<div class="topo"><span>Photos coming soon</span></div>'


def tile(p, up=""):
    quiet = p.get("quiet")
    badge = f'<span class="badge">{e(p["status"])}</span>'
    label = "Personal project" if p["cat"] == "personal" else "Coursework"
    return f"""<a class="tile{" quiet" if quiet else ""}" href="{up}projects/{p['slug']}.html" data-cat="{p['cat']}">
  <div class="ph">{badge}{media(p, up)}</div>
  <div class="body"><span class="cat">{label}</span><h3>{e(p['title'])}</h3><p>{e(p['card'])}</p></div>
</a>"""


def cta(up=""):
    return f"""<section class="cta"><div class="wrap">
  <h2>Hiring for outdoor product design?</h2>
  <a class="btn" href="{up}contact.html">Get in touch</a>
</div></section>"""


def build_home():
    by = {p["slug"]: p for p in PROJECTS}
    feat = "\n".join(tile(by[s]) for s in FEATURED)
    body = f"""
<section class="hero">
  <img src="images/hero-ridge.jpg" alt="Hiker on a ridge above a glacial valley">
  <div class="wrap">
    <span class="kicker">Mechanical engineer · Outdoor product design</span>
    <h1>Gear built for time outside.</h1>
    <p class="lede">I'm Charley Colby, a mechanical engineering master's student at CU Boulder. After three years guiding rafts and running utility systems in the Roaring Fork Valley, I design outdoor gear based on what I've seen work and fail in the field.</p>
    <div class="actions"><a class="btn" href="work.html">See the work</a><a class="btn ghost" href="about.html">About me</a></div>
  </div>
</section>
<section class="section"><div class="wrap">
  <div class="strip">
    <div><b>3 years</b><span>raft guiding, guest services and water utility work in Basalt, Colorado</span></div>
    <div><b>M.S. ME</b><span>Mechanical Engineering at CU Boulder, focused on outdoor equipment</span></div>
    <div><b>{sum(not p.get("quiet") for p in PROJECTS)} projects</b><span>from sketch and CAD to prototypes and field use</span></div>
  </div>
</div></section>
<section class="section alt"><div class="wrap">
  <div class="sec-head"><h2>Featured builds</h2><a class="more" href="work.html">All projects</a></div>
  <div class="tiles">{feat}</div>
</div></section>
{cta()}"""
    return page("Charley Colby | Outdoor Product Design", body)


def build_work():
    tiles = "\n".join(tile(p) for p in PROJECTS)
    n_per = sum(p["cat"] == "personal" for p in PROJECTS)
    n_cw = len(PROJECTS) - n_per
    body = f"""
<section class="band"><div class="wrap">
  <span class="kicker">Work</span>
  <h1>Projects</h1>
  <p>Personal gear builds and coursework, from first sketches to field testing.</p>
</div></section>
<section class="section"><div class="wrap">
  <div class="filters" role="group" aria-label="Filter projects">
    <button type="button" data-filter="all" aria-pressed="true">All ({len(PROJECTS)})</button>
    <button type="button" data-filter="personal" aria-pressed="false">Personal ({n_per})</button>
    <button type="button" data-filter="coursework" aria-pressed="false">Coursework ({n_cw})</button>
  </div>
  <div class="tiles">{tiles}</div>
</div></section>
{cta()}"""
    return page("Projects | Charley Colby", body, active="work")


def build_project(i):
    p = PROJECTS[i]
    up = "../"
    label = "Personal project" if p["cat"] == "personal" else "Coursework"
    if p["photos"]:
        stem, alt = p["photos"][0][:2]
        fit = FIT if len(p["photos"][0]) > 2 else ""
        hero = f'<img src="{up}images/{stem}.jpg" alt="{e(alt)}" data-full="{up}images/{stem}.jpg" data-alt="{e(alt)}"{fit}>'
    else:
        hero = '<div class="topo"><span>Photos coming soon</span></div>'
    specs = "".join(f"<div><dt>{e(k)}</dt><dd>{e(v)}</dd></div>" for k, v in p["specs"])
    story = "".join(f"<section><h2>{e(h)}</h2><p>{e(t)}</p></section>" for h, t in p["story"])
    tags = "".join(f"<span>{e(t)}</span>" for t in p["tags"])
    rest = p["photos"][1:]
    if rest:
        figs = "".join(
            f'<figure><button type="button" data-full="{up}images/{s}.jpg" data-alt="{e(a)}" aria-label="Open photo: {e(a)}">'
            f'<img src="{up}images/{s}-sm.jpg" alt="{e(a)}" loading="lazy"{FIT if f else ""}></button><figcaption>{e(a)}</figcaption></figure>'
            for s, a, *f in rest)
        ctrl = ('<div class="g-ctrl"><button type="button" data-dir="-1" aria-label="Previous photos">←</button>'
                '<button type="button" data-dir="1" aria-label="Next photos">→</button></div>') if len(rest) > 1 else ""
        gallery = f"""<section class="section alt"><div class="wrap gallery">
  <div class="sec-head"><h2>Gallery</h2>{ctrl}</div>
  <div class="g-track">{figs}</div>
</div></section>"""
    elif not p["photos"]:
        gallery = """<section class="section alt"><div class="wrap">
  <div class="g-empty">Build photos, sketches and test shots coming soon.</div>
</div></section>"""
    else:
        gallery = ""
    prev_p, next_p = PROJECTS[i - 1], PROJECTS[(i + 1) % len(PROJECTS)]
    body = f"""
<section class="p-hero"><div class="frame">{hero}</div></section>
<section class="section"><div class="wrap p-intro">
  <div>
    <span class="kicker">{label} · {e(p['status'])}</span>
    <h1>{e(p['title'])}</h1>
    <p class="hook">{e(p['hook'])}</p>
  </div>
  <aside class="specs"><h2>Spec sheet</h2><dl>{specs}</dl></aside>
</div>
<div class="wrap" style="margin-top:clamp(40px,6vw,64px)">
  <div class="story">{story}<div class="tags">{tags}</div></div>
</div></section>
{gallery}
<section class="section"><div class="wrap">
  <nav class="pager" aria-label="More projects">
    <a href="{prev_p['slug']}.html"><small>← Previous</small><b>{e(prev_p['title'])}</b></a>
    <a class="next" href="{next_p['slug']}.html"><small>Next →</small><b>{e(next_p['title'])}</b></a>
  </nav>
</div></section>"""
    og = f"images/{p['photos'][0][0]}.jpg" if p["photos"] else "images/hero-ridge.jpg"
    return page(f"{p['title']} | Charley Colby", body, depth=1, active="work", desc=p["hook"], og_img=og)


def build_about():
    body = f"""
<section class="band"><div class="wrap">
  <span class="kicker">About</span>
  <h1>Engineer, guide, rider.</h1>
</div></section>
<section class="section"><div class="wrap split">
  <img src="images/about-ride.jpg" alt="Charley on a mountain bike ride above a valley" data-full="images/about-ride.jpg" data-alt="On a ride above the valley" style="cursor:zoom-in">
  <div class="text">
    <p>I'm a graduate student at CU Boulder, pursuing a master's in mechanical engineering with a focus on product design. I built my engineering fundamentals at Washington and Lee University and learned to lead a team as captain of the soccer team.</p>
    <p>For the past three years I've worked as a guide and skied as much as I could. Taking people outside for their first time showed me how much good gear shapes the experience.</p>
    <p>Now I want to help more people get outside through product design. Ideally that means taking products from sketch to manufacturing, and testing them outdoors myself along the way.</p>
  </div>
</div></section>
<section class="section alt"><div class="wrap">
  <div class="sec-head"><h2>Toolkit</h2></div>
  <div class="tags" style="gap:10px">
    <span>Fusion</span><span>Inventor</span><span>Rhino</span><span>CAD modeling</span><span>3D printing</span><span>Prototyping</span><span>User interviews</span><span>Human factors</span><span>Woodworking</span><span>MATLAB</span><span>Arduino</span><span>Electronics repair</span><span>Sewing and soft goods</span><span>Project management</span>
  </div>
</div></section>
{cta()}"""
    return page("About | Charley Colby", body, active="about")


def build_contact():
    body = f"""
<section class="band"><div class="wrap">
  <span class="kicker">Contact</span>
  <h1>Let's build something for the outdoors.</h1>
  <p>Open to internships and full-time roles in outdoor and consumer product design.</p>
</div></section>
<section class="section"><div class="wrap contact-grid">
  <dl class="contact-list">
    <div><dt>Email</dt><dd><a href="mailto:{EMAIL}" id="email">{EMAIL}</a><button class="copy" type="button" id="copy-email">Copy</button></dd></div>
    <div><dt>LinkedIn</dt><dd><a href="{LINKEDIN}" target="_blank" rel="noopener">linkedin.com/in/charley-colby</a></dd></div>
    <div><dt>Based in</dt><dd>Boulder, Colorado</dd></div>
  </dl>
  <div class="resume-card">
    <h2>Resume</h2>
    <p>Full experience, education and skills in one page.</p>
    <div><a class="btn" href="resume.pdf" target="_blank" rel="noopener">Open resume (PDF)</a></div>
  </div>
</div></section>"""
    return page("Contact | Charley Colby", body, active="contact")


def main():
    (ROOT / "projects").mkdir(exist_ok=True)
    (ROOT / "index.html").write_text(build_home())
    (ROOT / "work.html").write_text(build_work())
    (ROOT / "about.html").write_text(build_about())
    (ROOT / "contact.html").write_text(build_contact())
    for i, p in enumerate(PROJECTS):
        (ROOT / "projects" / f"{p['slug']}.html").write_text(build_project(i))
    print("Built", 4 + len(PROJECTS), "pages")


if __name__ == "__main__":
    main()
