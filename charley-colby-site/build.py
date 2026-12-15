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
                ("Approach", "I started with user interviews and quick pretotypes, then built a medium-fidelity prototype that clips onto standard aluminum panel frames with a reversible grip."),
                ("Version 9", "The current Panel Carrier is a two-piece body roughly 6 inches long. I checked how the panel's 6063 aluminum frame handles a 25 kg panel at three grip positions. Peak stress stays under the 97 MPa yield in every case. The worst case, gripping at the slot edge, reaches 26 to 70 MPa, so the frame would yield at 1.4 to 3.7 times the panel's weight."),
                ("Casting test", "I designed a two-part mold and cast a polyurethane handle. The cast part's density and weight didn't suit this handle, but it was a hands-on lesson in mold design and the casting process."),
                ("Where it stands", "The handle is in user and stress testing. Next, it moves to a retractable belt clip so there's no extra tool to manage on the roof.")],
         tags=["Human factors", "User interviews", "Fusion", "Stress analysis", "Mold design", "Prototyping"],
         design=[("Angled 15° for a neutral wrist", "Carrying a panel by its bare frame forces the wrist to bend. The grip face is set at 15° so the wrist stays closer to a neutral position through each lift and carry, which adds up over a full day of installs."),
                 ("Contoured to the hand", "Instead of a flat block, the body follows the curve of a closed hand. Grip pressure spreads across the palm and fingers rather than concentrating on the thin edge of the aluminum frame."),
                 ("Separates into two halves", "The two-piece body comes apart, so installers can run it as one handle or split it for a two-handed carry. Spreading the load across both hands gives better control of a large panel on the roof."),
                 ("Clips on without slowing the install", "Speed is the installers' top priority, so the handle clips straight onto standard aluminum panel frames. An aid that adds time on the roof won't get used, however good the ergonomics.")],
         photos=[("solar-mouse-1", "Panel Carrier V9, two-piece body"),
                 ("solar-mouse-stress", "Panel frame (6063 aluminum) cross-section stress under a 25 kg panel at three grip positions", "fit"),
                 ("solar-mouse-2", "Engineering drawing, Panel Carrier V9 (mm)", "fit"),
                 ("solar-mouse-4", "Two-part mold for a cast polyurethane handle")]),
    dict(slug="camping-pad", cat="personal", status="Built", title="Car Camping Pad",
         hook="A sleeping platform built into the back of my SUV, with storage underneath for gear.",
         card="Sleep platform with gear storage below.",
         specs=[("Type", "Personal project"), ("Status", "Built and in use"), ("Requirement", "One-person install and removal"), ("Materials", "1 in. pine frame, 3/4 in. plywood deck, carpeted top"), ("Layout", "Modular deck, two open storage bays below")],
         story=[("Approach", "The platform had to work as a bed on trips and get out of the way the rest of the time. That set three priorities: a modular deck so the back seats stay usable, a bed longer than standard cargo-area layouts allow, and a build light enough for one person to install and remove alone."),
                ("The build", "A 3/4 in. plywood deck sits over a 1 in. pine frame with two bays that fit the cargo area, so the top becomes a flat bed and the bays below hold gear and bins. The top is carpeted for comfort and to keep things from sliding."),
                ("Where it stands", "The platform is built and has been used on trips. Build details, dimensions and lessons for a second version are coming soon.")],
         design=[("Removable torso section (top priority)", "This was the most important design consideration. The torso section of the deck lifts out on its own, so the rear seats can be used without pulling the whole platform. The modular layout lets one build work as a camping bed and an everyday car."),
                 ("Adjustable headrest extension", "An adjustable headrest section extends the deck beyond where standard cargo-area layouts stop, so there's room to lie fully flat."),
                 ("Light enough for a one-person install", "A core requirement was that one person can install and remove the platform alone. A 1 in. pine frame and a 3/4 in. plywood deck keep the weight down while staying solid enough to sleep on.")],
         tags=["Woodworking", "Modular design", "Packaging design", "Vehicle fit"],
         photos=[("camping-pad-1", "Finished platform with carpeted deck"), ("camping-pad-2", "Pine frame with two storage bays under the plywood deck, before carpet")]),
    dict(slug="fork-mount", cat="personal", status="In testing", title="Bikepacking Fork Mount",
         hook="A custom fork mount that carries a stove kit on long bikepacking trips.",
         card="Stove-kit carrier for fork cage mounts.",
         specs=[("Type", "Personal project"), ("Timeline", "Summer 2026 to present"), ("Fits", "Salsa Warbird fork, Jetboil stove, Voile straps"), ("Material", "Shelled PLA, 3D printed"), ("Weight", "0.25 oz lighter than standard carry cages"), ("Load check", "FEA: full 48 oz Nalgene"), ("Status", "Field testing next")],
         story=[("The idea", "Long bikepacking days need the stove kit somewhere stable and easy to reach. A fork mount keeps weight low and frees space in the frame bag."),
                ("Approach", "Weight and durability drove every decision. The main goal was an easy way to carry a Jetboil, but the mount also had to take the other bulky loads bikepackers strap to their forks."),
                ("How I built it", "I modeled the mount in CAD around a Jetboil stove and the Salsa Warbird fork, then 3D printed it in PLA with a shelled body and window cutouts. It is secured with Voile straps."),
                ("Where it stands", "Field testing is next. It's the first piece of a personal bikepacking gear line.")],
         design=[("Lighter than a standard carry cage", "Weight and durability were the main requirements. A shelled PLA body with window cutouts keeps the mount 0.25 oz lighter than standard carry cages while staying durable enough for loaded riding."),
                 ("Built around a Jetboil", "The main focus was an easy way to carry a Jetboil stove kit. The cradle is sized around it so the stove rides securely on the fork instead of taking up space in the frame bag."),
                 ("Carries more than a stove", "Slots for Voile straps and a tall cradle let the same mount carry large water bottles, sleeping pads or a tent."),
                 ("Fitted to the Salsa Warbird fork", "The mount is modeled to the curvature and mount spacing of a Salsa Warbird fork, so it sits flush against the fork leg instead of rocking on a flat back."),
                 ("Load-checked with FEA", "A quick FEA analysis shows the mount can safely carry a full 48 oz Nalgene.")],
         tags=["CAD", "3D printing", "Lightweighting", "FEA", "Bikepacking"],
         photos=[("fork-mount-1", "Printed mount installed on the fork", "fit"), ("fork-mount-2", "CAD model: shelled body with window cutouts to save weight", "fit")]),
    dict(slug="wurlitzer", cat="coursework", status="Complete", title="Wurlitzer 112A Restoration",
         hook="Brought a dead 1955 electric piano back to life.",
         card="Reverse-engineering a 1955 electric piano.",
         specs=[("Type", "Independent study (coursework)"), ("School", "Washington and Lee"), ("Year", "2023"), ("Goal", "Performance condition"), ("Result", "Fully playing, sold to a friend")],
         story=[("The problem", "I bought a non-working 1955 Wurlitzer 112A online. It had a 2-prong cord, tired electronics and a pedal dampener that had stretched out over 70 years."),
                ("Approach", "The goal was to get the keyboard back into performance condition. I rewired it with a grounded cord, rebuilt the amplifier, cleaned and resealed the pickup and tuned the tines. Original parts were hard to source, so I modeled and 3D printed a new dampening mechanism, two hammers and a pedal tensioner."),
                ("Where it stands", "It plays well, and it sold to a close friend.")],
         design=[("Hardest problem: a buzzing pickup", "The existing pickup was very susceptible to buzzing caused by dust and debris. I cleaned it with a combination of isopropyl alcohol and DI water to get a clean signal without replacing the part."),
                 ("Reverse-engineered from the originals", "I recreated each replacement part from a CAD sketch of the existing one. The originals were thin wood, so strength was a key check when translating that geometry into a printed part."),
                 ("Matched weight to protect the action", "I kept the printed parts at the same weight as the originals, so the replacements wouldn't throw off how the keyboard action feels and responds."),
                 ("Real felts for a realistic sound", "The printed parts are adapted to take actual felts, so the hammers and dampers sound like the original instrument rather than plastic."),
                 ("Print vs. source", "Original parts are hard to find for a 70-year-old instrument. Given the budget and availability, reverse-engineering and printing replacements was the practical path.")],
         tags=["Reverse engineering", "Electronics repair", "CAD", "3D printing"],
         photos=[("wurlitzer-1", "Wurlitzer 112A as bought"), ("wurlitzer-2", "Action and tines exposed during the rebuild"), ("wurlitzer-3", "Amplifier and output jack housing")]),
    dict(slug="gi-stethoscope", cat="coursework", status="Complete", title="GI Tract Digital Stethoscope",
         hook="A low-cost digital stethoscope for linking digestive sounds to GI conditions.",
         card="Low-cost device for recording GI sounds.",
         specs=[("Type", "Engineering design"), ("School", "Washington and Lee"), ("Years", "2022 to 2023"), ("Role", "Product design lead, team of 4")],
         story=[("Approach", "Existing stethoscope technology drove the design. We designed and prototyped the device with Arduino and Teensy signal processing and a 3D-printed skin attachment modeled in Inventor."),
                ("Where it stands", "The prototype worked, and a new team carried the project through 2024.")],
         design=[("Built on proven stethoscope acoustics", "Rather than start from scratch, the design builds on an existing stethoscope head. Its conical shape provides acoustic amplification, which gives faint GI sounds a stronger signal before they reach the electronics."),
                 ("MEMS microphone at the head", "The MEMS microphone mounts directly to the stethoscope head, where the cone has already amplified the sound. Holding the microphone in that exact spot made the attachment method the main design constraint."),
                 ("Slide-in attachment", "The 3D-printed attachment uses the existing mounting holes on the MEMS board, so the microphone slides easily into place on the stethoscope head."),
                 ("Four sensors to cover the GI tract", "Four sensors are spaced to cover the majority of the GI tract across the abdomen, so one placement captures sounds from most of the digestive system.")],
         tags=["Inventor", "Arduino", "MEMS microphones", "Prototyping", "Team lead"],
         photos=[("gi-stethoscope-1", "Four-sensor array with Teensy board and battery", "fit"), ("gi-stethoscope-2", "Sensor test on a skin phantom", "fit"),
                 ("gi-stethoscope-3", "3D-printed skin attachment, modeled in Inventor", "fit")]),
    dict(slug="pulse-ox", cat="coursework", status="Complete", title="Pulse Oximeter",
         hook="A working finger-sensor prototype that reads heart rate and blood oxygen over Bluetooth.",
         card="Finger sensor with Bluetooth output.",
         specs=[("Type", "Engineering design"), ("School", "Washington and Lee"), ("Term", "Spring 2021")],
         story=[("Approach", "I built and tested an LED and photodiode finger sensor with Arduino signal processing and Bluetooth data transfer to iOS."),
                ("Where it stands", "The prototype read heart rate accurately.")],
         design=[("Standard sensing approach", "The sensor uses an LED and photodiode, the standard setup for pulse oximetry. Signal processing on the Arduino filters out noise so heart rate reads cleanly."),
                 ("Bluetooth for remote monitoring", "Bluetooth output was chosen with future versions in mind. Once a later version shrinks the footprint, the device could monitor a patient from a distance."),
                 ("Hardest part: the Bluetooth link", "Writing the script to pass data from the Arduino to the Bluetooth module was the most difficult part of the build.")],
         tags=["Arduino", "Sensors", "Signal processing", "Circuit design", "Bluetooth"],
         photos=[("pulse-ox-1", "Working prototype: finger sensor and Bluetooth board", "fit"), ("pulse-ox-2", "Photodiode amplifier and LED driver schematic", "fit"),
                 ("pulse-ox-3", "Pulse waveform from the sensor", "fit")]),
    dict(slug="hammock", cat="personal", quiet=True, status="In progress", title="Sewn Camping Hammock",
         hook="A camping hammock I'm sewing to learn soft-goods construction from the ground up.",
         card="Learning soft goods: fabric, webbing and load-bearing seams.",
         specs=[("Type", "Personal project"), ("Timeline", "2026 to present"), ("Category", "Soft goods")],
         story=[("The idea", "The goal is to build soft-goods fundamentals on a project that has to hold real weight, including fabric and webbing selection, seam construction and load-bearing stitching."),
                ("Where it stands", "The hammock is in progress, and build photos are coming soon.")],
         tags=["Sewing", "Soft goods", "Load testing"], photos=[]),
    dict(slug="frame-bag", cat="personal", quiet=True, status="Planned", title="Triangle Frame Bag",
         hook="A custom-sewn frame bag that fills my bike's main triangle for bikepacking.",
         card="Custom-sewn bag for the main triangle.",
         specs=[("Type", "Personal project"), ("Status", "Planned"), ("Category", "Soft goods"), ("Target", "Fully off the bike in under 20 seconds")],
         story=[("The idea", "The bag will be patterned to my frame so it uses the whole triangle without rubbing my knees."),
                ("Approach", "Attachment and gear access are my main pain points with existing frame bags. The design goals are a bag that comes off fast, keeps small gear organized and can't bulge into my knees."),
                ("Where it stands", "This project is in the planning stage. Patterning, fabric choices and build photos are coming soon.")],
         design=[("Off the bike in under 20 seconds", "The Velcro and bungee connections on existing frame bags are too slow to deal with on a trip. The goal is an attachment system that lets me pull the whole bag off the bike in under 20 seconds."),
                 ("Item-specific pockets", "Organization becomes critical when small things are packed into a frame bag. Dedicated pockets for toiletries, a down jacket and off-bike clothes will keep each item easy to find and reach."),
                 ("Limited bulge to prevent chafe", "An accidentally overstuffed frame bag bulges outward and chafes. The bag will be built to limit how far it can bulge, even when it's packed full.")],
         tags=["Patterning", "Sewing", "Soft goods"], photos=[]),
    dict(slug="bottle-cage", cat="personal", quiet=True, status="In design", title="Bottle Cage + Repellent Mount",
         hook="A bike bottle cage that also holds a dog repellent canister within reach while riding.",
         card="Bottle cage with a quick-reach repellent holder.",
         specs=[("Type", "Personal project"), ("Status", "Modeled in CAD"), ("Mounts to", "Standard bottle cage bosses on the seat tube"), ("Fits", "Standard 1 in. diameter spray canister"), ("Target", "One-handed draw in under 5 seconds")],
         story=[("The idea", "On rural roads a loose dog can show up fast. This keeps a repellent canister where your hand already goes for a bottle."),
                ("Approach", "The canister has to be reachable in an emergency without stopping or looking down. The goal is a one-handed draw in under 5 seconds, from a holder that keeps the canister secure on rough roads and doesn't snag on anything."),
                ("Where it stands", "The holder is modeled in CAD. Prototypes and ride testing are coming soon.")],
         design=[("One-handed draw in under 5 seconds", "A loose dog leaves very little time to react. The target is to draw the canister with one hand, while still riding, in under 5 seconds."),
                 ("Placed where riders already reach", "Cyclists already reach for their water bottle without looking. Putting the canister next to the bottle uses that habit, so the draw feels natural instead of something the rider has to think about."),
                 ("Shaped to the seat tube and cage", "The holder is designed around the seat tube and follows the existing radius of standard water bottle cages. Keeping it within that profile ensures it doesn't snag on legs, clothing or gear."),
                 ("Secure hold with a clipped bungee", "A clipped bungee holds the canister securely so it stays put on rough roads. The release mechanism has to be just as fast as the draw, so that is a key focus as the design develops."),
                 ("Built around a standard canister", "The holder is sized for a standard 1 in. diameter spray canister, so it works with off-the-shelf repellent rather than a custom refill.")],
         tags=["CAD", "Cycling", "Hardgoods"], photos=[("bottle-cage-1", "CAD model: bottle cage with side-mounted repellent holder", "fit")]),
]

FEATURED = ["solar-mouse", "fork-mount", "wurlitzer"]

FIT = ' class="fit"'  # a photo listed as (stem, caption, "fit") is shown whole

# CC Design logo: two short Bebas-style Cs whose bases are cut by a ridgeline silhouette,
# with the ridge continuing just past the letters as a thin line. Drawn as paths so it
# needs no web font. Coordinates: letters fill x 0-118, y 0-80 (baseline at 80).
def _c(x):
    w, h, t = 56, 80, 17   # letter width, height, stroke
    r, ri = w / 2, w / 2 - t
    yt, yb = 32, h - 32    # where the C's arms end (its opening)
    return (f"M{x+w} {yt}L{x+w} {r}A{r} {r} 0 0 0 {x} {r}L{x} {h-r}A{r} {r} 0 0 0 {x+w} {h-r}"
            f"L{x+w} {yb}L{x+w-t} {yb}L{x+w-t} {h-r}A{ri} {ri} 0 0 1 {x+t} {h-r}L{x+t} {r}"
            f"A{ri} {ri} 0 0 1 {x+w-t} {r}L{x+w-t} {yt}Z")


RIDGE = [(-12, 79), (-2, 77), (9, 65), (20, 72), (30, 68), (44, 77), (60, 74), (78, 60), (96, 72), (106, 68), (122, 79), (130, 79)]
LETTERS = _c(0) + _c(62)
RIDGE_LINE = "M" + "L".join(f"{x} {y}" for x, y in RIDGE)
ABOVE_RIDGE = "M-20 -10L140 -10L140 79" + "".join(f"L{x} {y}" for x, y in reversed(RIDGE)) + "L-20 79Z"


def logo(uid, label=""):
    """The CC mark in currentColor. uid keeps the clip id unique when a page shows it twice."""
    a11y = f'role="img" aria-label="{label}"' if label else 'aria-hidden="true"'
    return (f'<svg class="cc-mark" viewBox="-14 -2 146 84" {a11y}>'
            f'<clipPath id="cc-{uid}"><path d="{ABOVE_RIDGE}"/></clipPath>'
            f'<path d="{LETTERS}" fill="currentColor" clip-path="url(#cc-{uid})"/>'
            f'<path d="{RIDGE_LINE}" fill="none" stroke="currentColor" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/></svg>')


def write_favicon():
    """Cream tile with the navy CC mark, for the browser tab."""
    (ROOT / "assets" / "favicon.svg").write_text(
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32">'
        '<rect width="32" height="32" rx="6" fill="#F4F1EA"/>'
        '<g transform="translate(4.2 8) scale(0.2)">'
        f'<clipPath id="r"><path d="{ABOVE_RIDGE}"/></clipPath>'
        f'<path d="{LETTERS}" fill="#1E2D4A" clip-path="url(#r)"/>'
        f'<path d="{RIDGE_LINE}" fill="none" stroke="#1E2D4A" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"/>'
        '</g></svg>\n')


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
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bebas+Neue&family=Barlow+Condensed:wght@600;700&family=Barlow:wght@400;500;600&display=swap">
<link rel="stylesheet" href="{up}assets/style.css">
</head>
<body>
<header class="site-head"><div class="wrap">
  <a class="brand" href="{up}index.html" aria-label="Charley Colby, home">{logo("head")}</a>
  <nav class="site-nav" aria-label="Main">{nav}</nav>
</div></header>
<main>
{body}
</main>
<footer class="site-foot"><div class="wrap">
  <a class="foot-logo" href="{up}index.html" aria-label="CC Design, home">{logo("foot")}<span aria-hidden="true">Design</span></a>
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
    <div class="lockup">{logo("hero", "CC Design")}<span aria-hidden="true">Design</span></div>
    <span class="kicker">Mechanical engineer · Outdoor product design</span>
    <h1>Charley Colby</h1>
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
    if p.get("design"):
        items = "".join(f"<details><summary>{e(h)}</summary><p>{e(t)}</p></details>" for h, t in p["design"])
        dsec = f'<section class="design"><h2>Design considerations</h2><div class="dc">{items}</div></section>'
        secs = [f"<section><h2>{e(h)}</h2><p>{e(t)}</p></section>" for h, t in p["story"]]
        at = next((i + 1 for i, (h, _) in enumerate(p["story"]) if h == "Approach"), len(secs))
        story = "".join(secs[:at] + [dsec] + secs[at:])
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
    write_favicon()
    (ROOT / "index.html").write_text(build_home())
    (ROOT / "work.html").write_text(build_work())
    (ROOT / "about.html").write_text(build_about())
    (ROOT / "contact.html").write_text(build_contact())
    for i, p in enumerate(PROJECTS):
        (ROOT / "projects" / f"{p['slug']}.html").write_text(build_project(i))
    print("Built", 4 + len(PROJECTS), "pages")


if __name__ == "__main__":
    main()
