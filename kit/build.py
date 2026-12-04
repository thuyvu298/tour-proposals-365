"""Build a partner pitch PDF for one tour.

Usage:  python3 kit/build.py tours/<key>            -> output/<TOUR["file"]>.pdf
The tour folder holds data.py (content) and img/ (photos). Layout lives in this kit.
Photo refs in data.py: an int N means img/imgN.jpg (from the original .docx); a str means img/<str>.
"""
import html, importlib.util, itertools, json, subprocess, sys
from pathlib import Path

KIT = Path(__file__).parent.resolve()
TDIR = Path(sys.argv[1]).resolve()
spec = importlib.util.spec_from_file_location("data", TDIR / "data.py")
D = importlib.util.module_from_spec(spec)
spec.loader.exec_module(D)
TOUR, DAYS, STAYS, PRICES, HOTELS = D.TOUR, D.DAYS, D.STAYS, D.PRICES, D.HOTELS
COMPANY = D.COMPANY
# Price currency. Defaults to GBP so tours that do not set it render exactly as before;
# a tour quoted in another currency sets CURRENCY_SYMBOL / CURRENCY_CODE in its data.py.
CUR_SYM = getattr(D, "CURRENCY_SYMBOL", "£")
CUR_CODE = getattr(D, "CURRENCY_CODE", "GBP")

H = html.escape
MEAL = {"B": "Breakfast", "L": "Lunch", "D": "Dinner", "Br": "Brunch"}


from PIL import Image

OPT = TDIR / "_opt"          # email-weight copies, sized to how big each photo prints (~220 dpi)
OPT.mkdir(exist_ok=True)


def src(ref, width=560):
    """Path of an optimised copy of a photo. width: hero 1400, day/highlight photos 560, map 900."""
    orig = TDIR / (f"img/img{ref}.jpg" if isinstance(ref, int) else f"img/{ref}")
    is_png = orig.suffix.lower() == ".png"
    out = OPT / f"{orig.stem}_{width}{'.png' if is_png else '.jpg'}"
    if not out.exists() or out.stat().st_mtime < orig.stat().st_mtime:
        im = Image.open(orig)
        im.thumbnail((width, width * 2))
        if is_png:   # flat-colour map: a 64-colour palette keeps it crisp at a fraction of the size
            im.convert("RGBA").quantize(64, method=Image.Quantize.FASTOCTREE).save(out, optimize=True)
        else:
            im.convert("RGB").save(out, quality=78, optimize=True, progressive=True)
    return out.as_uri()


def meal_codes(m):
    return m.split(",") if "," in m else list(m)


def meals_label(m):
    return " · ".join(MEAL[c] for c in meal_codes(m)) or "No meals"


def money(v):
    return f"{CUR_SYM}{v:,}"


def plural(n, w):
    return f'{n} {w}{"s" if n != 1 else ""}'


meal_count = {k: sum(meal_codes(d["meals"]).count(k) for d in DAYS) for k in "BLD"}
lowest = min((p, r[0], i, s) for s in PRICES for r in s["rows"] for i, p in enumerate(r[1]))
lowest_for_2 = min(r[1][0] for s in PRICES for r in s["rows"])
CATS = D.HOTEL_CATS          # [(short label, column title)], e.g. [("3★", "First Class 3★"), ...]


# ---------------------------------------------------------------- pieces
def section(title, body, cls=""):
    return f'<section class="sec {cls}"><h2>{H(title)}</h2>{body}</section>'


def stat(num, label):
    return f'<div class="stat"><b>{num}</b><span>{H(label)}</span></div>'


def photos(ph):
    if not ph:
        return ""
    return '<div class="photos">' + "".join(
        f'<figure><img src="{src(i)}"><figcaption>{H(c)}</figcaption></figure>' for i, c in ph) + "</div>"


def day_block(d, head=""):
    """head (section title / stay banner) is kept on the same page as the day title and first paragraph;
    the rest of the day may continue on the next page."""
    meta = f'<span class="chip meal">{meals_label(d["meals"])}</span>'
    if d["night"]:
        meta += f'<span class="chip">Overnight: {H(d["night"])}</span>'
    first, *more = [f"<p>{H(t)}</p>" for t in d["text"]]
    end = '<p class="end">*** End of the trip</p>' if d is DAYS[-1] else ""
    return f'''<div class="keep">{head}<div class="day first"><div class="badge"><small>DAY</small><b>{d["n"]:02d}</b></div>
      <div class="dbody"><h3>{H(d["title"])}</h3><div class="meta">{meta}</div>{first}</div></div></div>
      <div class="day-rest dbody">{"".join(more)}{end}{photos(d["photos"])}</div>'''


def hotels_for(stay):
    return next((h for c, _, h in HOTELS if c == stay or c.startswith(stay) or stay.startswith(c)), None)


def stay_header(name):
    found = next(((n, r) for s, n, r in STAYS if s == name), None)
    right = f'Day {found[1]} · {plural(found[0], "night")}' if found else ""
    hs = hotels_for(name) if found else None
    opts = ""
    if hs and len({h[0] for h in hs}) > 1:
        opts = '<div class="opts">' + "".join(f'<span><i>{t}</i>{H(h[0])}</span>'
                                             for (t, _), h in zip(CATS, hs) if h[0].strip("–- ")) + "</div>"   # skip empty "–" cells
    elif hs:
        opts = f'<div class="opts"><span><i>All</i>{H(hs[0][0])}</span></div>'
    return f'<div class="stay"><div class="stay-top"><h4>{H(name)}</h4><span>{right}</span></div>{opts}</div>'


# ---------------------------------------------------------------- cover
cover = f'''
<div class="cover">
  <header><img class="logo" src="{KIT / 'assets/logo.png'}">
    <div class="doc-meta"><b>Tour Proposal</b><br>Prepared for our trade partners</div></header>
  <div class="hero"><img src="{src(TOUR["hero"], 1400)}"></div>
  <div class="cover-body">
    <div class="eyebrow">{H(TOUR["style"])} · {H(TOUR["theme"])} · {H(TOUR["duration"])}</div>
    <h1><small>{H(TOUR["title_small"])}</small>{H(TOUR["title_big"])}</h1>
    <p class="route">{" – ".join(H(r) for r in TOUR["route"])}</p>
    <div class="facts">
      <span><i>Duration</i>{H(TOUR["duration"])}</span>
      <span><i>Group</i>{H(TOUR["group"])}</span>
      <span><i>Hotels</i>{" / ".join(t for t, _ in CATS)} options</span>
      <span><i>Currency</i>{H(TOUR["currency"])}</span>
    </div>
    <div class="cover-row">
      <p class="lead">{H(TOUR["intro"])}</p>
      <div class="from"><small>Price from</small><b>{money(lowest[0])}</b><span>per person, net</span></div>
    </div>
    <div class="strip">{"".join(f'<img src="{src(i)}">' for i in TOUR["strip"])}</div>
  </div>
  <footer>{H(COMPANY["name"])} · {H(COMPANY["web"])} · Tel {H(COMPANY["tel"])}</footer>
</div>'''

# ---------------------------------------------------------------- body
total_n = sum(n for _, n, _ in STAYS)
stats = "".join(stat(n, l) for n, l in TOUR["stats"]) + stat(
    sum(meal_count.values()), f'meals: {meal_count["B"]}B · {meal_count["L"]}L · {meal_count["D"]}D')
glance = section("Trip at a glance", f'''
  <div class="stats" style="grid-template-columns:repeat({len(TOUR["stats"]) + 1},1fr)">{stats}</div>
  <h3 class="sub">Why your clients will love it</h3>
  <div class="hl">{"".join(f'<div><img src="{src(i)}"><b>{H(t)}</b><p>{H(x)}</p><span>{H(d)}</span></div>' for t, x, d, i in D.HIGHLIGHTS)}</div>
  <h3 class="sub">Where you stay · {total_n} nights</h3>
  <div class="bar" style="grid-template-columns:repeat({len(STAYS)},1fr)">{"".join(f'<div><b>{H(s)}</b><span>{n}N · Day {r}</span></div>' for s, n, r in STAYS)}</div>
  <div class="pricebox">
    <div><small>Price from</small><b>{money(lowest[0])}</b><span>per person, net in {CUR_CODE}</span></div>
    <p>Based on {H(lowest[1])}, {D.GROUPS[lowest[2]]} travellers, {H(lowest[3]["validity"])}.
       Rates for {D.GROUPS[0]} traveller{"" if D.GROUPS[0] == "1" else "s"} start at {money(lowest_for_2)} per person. Full price grid on the Price page.</p>
  </div>''')

prog_rows = "".join(
    f'<tr><td class="dn">{d["n"]:02d}</td><td>{H(d["title"])}</td><td class="ml">{"/".join(meal_codes(d["meals"])) or "–"}</td></tr>'
    for d in DAYS)
programme = section("Tour programme", f'''
  <div class="prog"><div class="map"><img src="{src(TOUR["map"], 900)}"></div>
  <table class="t prog-t"><thead><tr><th>Day</th><th>Itinerary</th><th>Meals</th></tr></thead><tbody>{prog_rows}</tbody></table></div>
  <p class="note">B = Breakfast · L = Lunch · D = Dinner · Br = Brunch</p>''', "page")

leg_rows = "".join(
    f'<tr{" class=fl" if "flight" in m.lower() else ""}><td class="dn">{d:02d}</td><td>{H(l)}</td><td>{H(k)}</td><td>{H(t)}</td><td>{H(m)}</td></tr>'
    for d, l, k, t, m in D.LEGS)
route = section("Route & transfers", f'''
  <table class="t"><thead><tr><th>Day</th><th>Leg</th><th>Distance</th><th>Travel time</th><th>Mode</th></tr></thead><tbody>{leg_rows}</tbody></table>
  <p class="note">{H(D.LEGS_NOTE)}</p>''', "keep")

day_html = []
for stay, grp in itertools.groupby(DAYS, key=lambda d: d["stay"]):
    grp = list(grp)
    title = "" if day_html else "<h2>Day-by-day itinerary</h2>"  # keep the section title with the first day
    day_html.append(day_block(grp[0], title + stay_header(stay)))
    day_html += [day_block(d) for d in grp[1:]]
detail = f'<section class="sec">{"".join(day_html)}</section>'


def price_table(s):
    has_ss = any(ss is not None for _, _, ss in s["rows"])     # single-supplement column only if the tour has one
    head = "".join(f"<th>{g}</th>" for g in D.GROUPS) + ("<th>Single suppl.</th>" if has_ss else "")
    rows = "".join(
        f'<tr><td class="cat">{H(n)}</td>' + "".join(f"<td>{money(v)}</td>" for v in vals)
        + (f'<td class="ss">+{money(ss)}</td>' if has_ss else "") + "</tr>"
        for n, vals, ss in s["rows"])
    return f'''<div class="season"><div class="season-h"><b>{H(s["name"])}</b><span>{H(s["validity"])}</span></div>
      <table class="t price"><thead><tr><th>Group size</th>{head}</tr></thead><tbody>{rows}</tbody></table></div>'''


PRICE_NOTE = getattr(D, "PRICE_NOTE", "All rates are <b>net in GBP per person</b>, sharing a double or twin room. "
                     "Single supplement (S/S) applies per person in a single room.")   # trusted HTML from data.py
price = section("Price", f'''<p class="lead2">{PRICE_NOTE}</p>
  {"".join(price_table(s) for s in PRICES)}''', "keep")

incl = section("Inclusions & exclusions", f'''<div class="ie">
  <div class="inc"><h3>Included</h3><ul>{"".join(f"<li>{H(x)}</li>" for x in D.INCLUDED)}</ul></div>
  <div class="exc"><h3>Not included</h3><ul>{"".join(f"<li>{H(x)}</li>" for x in D.EXCLUDED)}</ul></div></div>''', "keep")
# optional extra lists from the original (e.g. airfare supplements, important notes): [(title, [items])]
incl += "".join(section(t, f'<ul class="notes">{"".join(f"<li>{H(x)}</li>" for x in items)}</ul>', "keep")
                for t, items in getattr(D, "EXTRA_SECTIONS", []))


def hotel_cell(h):
    link = f'<a href="https://{h[2]}">{H(h[2])}</a>' if h[2] else ""
    return f"<b>{H(h[0])}</b><span>{H(h[1])}</span>{link}"


hrows = ""
for city, n, hs in HOTELS:
    first = f'<td class="city"><b>{H(city)}</b><span>{plural(n, "night")}</span></td>'
    if len({h[0] for h in hs}) == 1:
        hrows += f'<tr>{first}<td colspan="{len(CATS)}" class="h">{hotel_cell(hs[0])}</td></tr>'
    else:
        hrows += f'<tr>{first}' + "".join(f'<td class="h">{hotel_cell(h)}</td>' for h in hs) + "</tr>"
hotels = section("Hotel category", f'''<table class="t hotels"><thead><tr><th>City</th>{"".join(f"<th>{H(c)}</th>" for _, c in CATS)}</tr></thead>
  <tbody>{hrows}</tbody></table>''', "keep")

credits = getattr(D, "PHOTO_CREDITS", [])
credit_html = f'<p class="credits">Additional photos via Wikimedia Commons: {H("; ".join(credits))}.</p>' if credits else ""
contact = f'''<div class="contact"><div><b>{H(COMPANY["name"])}</b><p>{H(COMPANY["address"])}<br>{H(COMPANY["license"])}</p></div>
  <div><b>Contact</b><p>Tel: {H(COMPANY["tel"])}<br>{H(COMPANY["email"])} · {H(COMPANY["web"])}</p></div></div>{credit_html}'''

css = (KIT / "style.css").read_text()
fonts = (KIT / "fonts/fonts.css").read_text().replace("url('fonts/", f"url('{KIT}/fonts/")
page = lambda body: f'<!doctype html><html><head><meta charset="utf-8"><style>{fonts}{css}</style></head><body>{body}</body></html>'
(TDIR / "cover.html").write_text(page(cover))
# hotel table + company block travel together so the contact never sits alone on the last page
(TDIR / "body.html").write_text(page(glance + programme + route + detail + price + incl + f'<div class="keep">{hotels}{contact}</div>'))

# ---------------------------------------------------------------- render
from pypdf import PdfWriter

name = TOUR.get("name", f'{TOUR["title_small"]} {TOUR["title_big"]}')
footer = f'{name} · {TOUR["duration"]} · 365 Travel'
subprocess.run(["node", str(KIT / "render.js"), str(TDIR), footer], check=True)
w = PdfWriter()
for f in ("cover.pdf", "body.pdf"):
    w.append(TDIR / f)
out = KIT.parent / "output" / f'{TOUR["file"]}.pdf'   # final PDFs collect in <project>/output/
out.parent.mkdir(exist_ok=True)
w.add_metadata({"/Title": f'{name} – {TOUR["duration"]}', "/Author": "365 Travel"})
w.write(out)
print("wrote", out)
