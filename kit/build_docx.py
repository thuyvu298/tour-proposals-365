"""Build an editable Word version of one tour, with the brand fonts embedded.

Usage:  python3 kit/build_docx.py tours/<key>        -> output/word/<TOUR["file"]>.docx

Same content as the PDF (both read tours/<key>/data.py through kit/common.py), laid out with
Word tables and named styles so it stays editable. Montserrat, Roboto and a 5-glyph symbol font
(★ → ⇄ ✓ ✕, which the brand fonts lack) are embedded, so the layout holds on machines without them.
"""
import re, sys, uuid, zipfile
from pathlib import Path
from lxml import etree
from PIL import Image
from docx import Document
from docx.enum.section import WD_ORIENT
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.table import WD_CELL_VERTICAL_ALIGNMENT, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK, WD_TAB_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Mm, Pt, RGBColor

KIT = Path(__file__).parent.resolve()
sys.path.insert(0, str(KIT))
import common  # noqa: E402
from common import meal_codes, meals_label, plural  # noqa: E402

# ---------------------------------------------------------------- brand tokens (same as style.css)
BRAND, BRAND_DK, AMBER = "BF673A", "A3532A", "F7A600"
INK, MUTED, LINE, SOFT, WARM = "1F1B19", "6B5F58", "E8DFD6", "F3F4F8", "FBF5EF"
CHIP_MEAL, FLIGHT_ROW, INC_BG, GREEN, RED, WHITE = "FFF1D1", "FFF8E8", "F4FAF3", "48B848", "E84020", "FFFFFF"
BODY, HEAD, HEAVY, SYM = "Roboto", "Montserrat", "Montserrat ExtraBold", "Tour Symbols"
SYMBOLS = set("→⇄★✓✕")
FONTS = {  # family -> faces embedded in the .docx
    BODY: {"Regular": "Roboto-400.ttf", "Bold": "Roboto-700.ttf", "Italic": "Roboto-400i.ttf"},
    HEAD: {"Regular": "Montserrat-400.ttf", "Bold": "Montserrat-700.ttf"},
    HEAVY: {"Regular": "Montserrat-800.ttf"},
    SYM: {"Regular": "TourSymbols.ttf"},
}
PAGE_W = 182  # mm of usable width (A4 210 - 2 x 14)
DPI = 220


# ---------------------------------------------------------------- low-level helpers
def el(tag, **attrs):
    e = OxmlElement(tag)
    for k, v in attrs.items():
        e.set(qn(k), str(v))
    return e


def set_rfonts(rpr, name):
    rf = rpr.find(qn("w:rFonts"))
    if rf is None:
        rf = el("w:rFonts")
        rpr.insert(0, rf)
    for a in list(rf.attrib):
        del rf.attrib[a]
    for a in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        rf.set(qn(a), name)


def fmt_run(run, font=None, size=None, bold=None, italic=None, color=None, caps=None, spacing=None, shade=None):
    f = run.font
    if font:
        f.name = font
        set_rfonts(run._r.get_or_add_rPr(), font)
    if size:
        f.size = Pt(size)
    if bold is not None:
        f.bold = bold
    if italic is not None:
        f.italic = italic
    if color:
        f.color.rgb = RGBColor.from_string(color)
    if caps:
        f.all_caps = True
    rpr = run._r.get_or_add_rPr()
    if spacing:
        rpr.append(el("w:spacing", **{"w:val": int(spacing * 20)}))
    if shade:
        rpr.append(el("w:shd", **{"w:val": "clear", "w:color": "auto", "w:fill": shade}))
    return run


def add_text(par, text, **fmt):
    """Add text, routing the few symbols the brand fonts lack to the embedded symbol font."""
    text = text.replace("⁠", "")
    for chunk in re.split(r"([→⇄★✓✕]+)", text):
        if not chunk:
            continue
        r = par.add_run(chunk)
        if chunk[0] in SYMBOLS:
            fmt_run(r, **{**fmt, "font": SYM, "bold": False})
        else:
            fmt_run(r, **fmt)
    return par


def pfmt(par, before=0, after=None, align=None, keep=False, line=None, page_break_before=False):
    pf = par.paragraph_format
    pf.space_before = Pt(before)
    if after is not None:
        pf.space_after = Pt(after)
    if align is not None:
        pf.alignment = align
    if keep:
        pf.keep_with_next = True
    if line:
        pf.line_spacing = line
    if page_break_before:
        pf.page_break_before = True
    return par


def border_bottom(par, color, sz=8, space=4):
    ppr = par._p.get_or_add_pPr()
    bdr = el("w:pBdr")
    bdr.append(el("w:bottom", **{"w:val": "single", "w:sz": sz, "w:space": space, "w:color": color}))
    ppr.append(bdr)


def cell_bg(cell, fill):
    tcpr = cell._tc.get_or_add_tcPr()
    tcpr.append(el("w:shd", **{"w:val": "clear", "w:color": "auto", "w:fill": fill}))


def cell_borders(cell, **sides):
    """sides: top/bottom/left/right = (color, eighths-of-a-point)"""
    tcpr = cell._tc.get_or_add_tcPr()
    b = el("w:tcBorders")
    for side in ("top", "left", "bottom", "right"):
        if side in sides:
            color, sz = sides[side]
            b.append(el(f"w:{side}", **{"w:val": "single", "w:sz": sz, "w:space": 0, "w:color": color}))
    tcpr.append(b)


def cell_margins(cell, top=None, bottom=None, left=None, right=None):
    tcpr = cell._tc.get_or_add_tcPr()
    m = el("w:tcMar")
    for side, v in (("top", top), ("left", left), ("bottom", bottom), ("right", right)):
        if v is not None:
            m.append(el(f"w:{side}", **{"w:w": int(v * 56.7), "w:type": "dxa"}))
    tcpr.append(m)


def new_table(container, rows, widths, pad=1.6):
    """Borderless fixed-width table; widths in mm."""
    try:
        t = container.add_table(rows=rows, cols=len(widths))
    except TypeError:                     # header/footer containers also need a width
        t = container.add_table(rows, len(widths), Mm(sum(widths)))
    t.alignment = WD_TABLE_ALIGNMENT.LEFT
    t.autofit = False
    tblpr = t._tbl.tblPr
    for tag in ("w:tblStyle", "w:tblW", "w:tblLook"):
        for e in tblpr.findall(qn(tag)):
            tblpr.remove(e)
    tblpr.append(el("w:tblW", **{"w:w": int(sum(widths) * 56.7), "w:type": "dxa"}))
    tblpr.append(el("w:tblLayout", **{"w:type": "fixed"}))
    b = el("w:tblBorders")
    for side in ("top", "left", "bottom", "right", "insideH", "insideV"):
        b.append(el(f"w:{side}", **{"w:val": "nil"}))
    tblpr.append(b)
    mar = el("w:tblCellMar")
    for side, v in (("top", 1.0), ("left", pad), ("bottom", 1.0), ("right", pad)):
        mar.append(el(f"w:{side}", **{"w:w": int(v * 56.7), "w:type": "dxa"}))
    tblpr.append(mar)
    grid = t._tbl.tblGrid
    for gc, w in zip(grid.findall(qn("w:gridCol")), widths):
        gc.set(qn("w:w"), str(int(w * 56.7)))
    for row in t.rows:
        for c, w in zip(row.cells, widths):
            c.width = Mm(w)
    return t


def no_split(row, header=False):
    trpr = row._tr.get_or_add_trPr()
    trpr.append(el("w:cantSplit"))
    if header:
        trpr.append(el("w:tblHeader"))


def first_par(cell):
    return cell.paragraphs[0]


def cell_par(cell, first=False):
    return cell.paragraphs[0] if first else cell.add_paragraph()


# ---------------------------------------------------------------- images
def pic(D, ref, w_mm, aspect=None):
    """Cropped, print-sized copy of a photo (cached in tours/<key>/_docx/); returns its path."""
    srcp = common.img_path(D, ref)
    cache = D.TDIR / "_docx"
    cache.mkdir(exist_ok=True)
    is_png = srcp.suffix.lower() == ".png"
    tag = f"{w_mm}_{aspect:.3f}" if aspect else f"{w_mm}"
    out = cache / f"{srcp.stem}_{tag}{'.png' if is_png else '.jpg'}"
    if not out.exists() or out.stat().st_mtime < srcp.stat().st_mtime:
        im = Image.open(srcp)
        if aspect:
            w, h = im.size
            if w / h > aspect:
                nw = int(h * aspect); x = (w - nw) // 2; im = im.crop((x, 0, x + nw, h))
            else:
                nh = int(w / aspect); y = (h - nh) // 2; im = im.crop((0, y, w, y + nh))
        px = int(w_mm / 25.4 * DPI)
        im.thumbnail((px, px * 3))
        if is_png:
            im.convert("RGBA").save(out, optimize=True)
        else:
            im.convert("RGB").save(out, quality=80, optimize=True, progressive=True)
    return out


def add_pic(par, path, w_mm):
    par.add_run().add_picture(str(path), width=Mm(w_mm))


# ---------------------------------------------------------------- styles
def setup_styles(doc):
    st = doc.styles
    # document defaults: Roboto everywhere unless a style says otherwise
    rpr_default = doc.styles.element.find(qn("w:docDefaults")).find(qn("w:rPrDefault")).find(qn("w:rPr"))
    set_rfonts(rpr_default, BODY)
    normal = st["Normal"]
    normal.font.name, normal.font.size = BODY, Pt(9.5)
    normal.font.color.rgb = RGBColor.from_string(INK)
    set_rfonts(normal.element.get_or_add_rPr(), BODY)
    normal.paragraph_format.space_after = Pt(3)
    normal.paragraph_format.line_spacing = 1.15

    def ps(name, font, size, color=INK, bold=False, caps=False, after=3, before=0, outline=None, spacing=None):
        s = st.add_style(name, WD_STYLE_TYPE.PARAGRAPH)
        s.base_style = normal
        s.font.name, s.font.size, s.font.bold = font, Pt(size), bold
        s.font.color.rgb = RGBColor.from_string(color)
        s.font.all_caps = caps
        set_rfonts(s.element.get_or_add_rPr(), font)
        if spacing:
            s.element.get_or_add_rPr().append(el("w:spacing", **{"w:val": int(spacing * 20)}))
        s.paragraph_format.space_after, s.paragraph_format.space_before = Pt(after), Pt(before)
        if outline is not None:
            s.element.get_or_add_pPr().append(el("w:outlineLvl", **{"w:val": outline}))
        s.quick_style = True
        return s

    h1 = ps("Tour Heading", HEAVY, 15, BRAND, caps=True, after=8, before=14, outline=0, spacing=0.3)
    h1.paragraph_format.keep_with_next = True
    ps("Tour Subheading", HEAD, 10.5, INK, bold=True, caps=True, after=5, before=10, outline=1, spacing=0.6)
    ps("Day Title", HEAD, 11, INK, bold=True, after=3, before=8, outline=1)
    ps("Eyebrow", HEAD, 7.5, BRAND, bold=True, caps=True, after=2, spacing=1.4)
    ps("Cover Title Small", HEAD, 17, INK, bold=True, caps=True, after=0, spacing=1.8)
    ps("Cover Title Big", HEAVY, 40, BRAND, caps=True, after=4)
    ps("Lead", BODY, 10, MUTED, after=4)
    ps("Photo Caption", BODY, 7.2, MUTED, after=0)
    ps("Small Note", BODY, 8, MUTED, after=2, before=3)
    ps("Table Text", BODY, 8.6, INK, after=0)
    ps("Table Head", HEAD, 7, MUTED, bold=True, caps=True, after=0, spacing=1)


# ---------------------------------------------------------------- page furniture
def setup_page(doc, D):
    sec = doc.sections[0]
    sec.orientation = WD_ORIENT.PORTRAIT
    sec.page_width, sec.page_height = Mm(210), Mm(297)
    sec.top_margin, sec.bottom_margin = Mm(14), Mm(16)
    sec.left_margin = sec.right_margin = Mm(14)
    sec.footer_distance = Mm(7)
    sec.different_first_page_header_footer = True     # clean cover
    sec._sectPr.append(el("w:pgNumType", **{"w:start": 0}))  # first page after the cover is page 1
    # footer as a 2-column table: tour name left, page number right (no reliance on Footer style tab stops)
    ft = sec.footer
    t = new_table(ft, 1, [150, 32], pad=0)
    add_text(first_par(t.cell(0, 0)), f'{D.NAME} · {D.TOUR["duration"]} · 365 Travel', font=BODY, size=7.5, color=MUTED)
    p = first_par(t.cell(0, 1)); p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    r = p.add_run()
    fmt_run(r, font=BODY, size=7.5, color=MUTED)
    for kind, text in (("begin", None), (None, " PAGE "), ("end", None)):
        if kind:
            r._r.append(el("w:fldChar", **{"w:fldCharType": kind}))
        else:
            it = el("w:instrText"); it.set("{http://www.w3.org/XML/1998/namespace}space", "preserve"); it.text = text
            r._r.append(it)
    empty = ft.paragraphs[0]                      # Word needs a paragraph after a table; keep it tiny
    empty.paragraph_format.space_after = Pt(0)
    fmt_run(empty.add_run(""), size=1)


def heading(doc, text, page_break=False):
    p = doc.add_paragraph(style="Tour Heading")
    add_text(p, text)
    border_bottom(p, AMBER, sz=12, space=4)
    if page_break:
        p.paragraph_format.page_break_before = True
    return p


def sub(doc, text):
    p = doc.add_paragraph(style="Tour Subheading")
    p.paragraph_format.keep_with_next = True
    add_text(p, text)
    return p


def head_row(t, labels, align_right_from=None):
    row = t.rows[0]
    no_split(row, header=True)
    for i, (c, lab) in enumerate(zip(row.cells, labels)):
        cell_bg(c, SOFT)
        p = first_par(c); p.style = "Table Head"
        if align_right_from is not None and i >= align_right_from:
            p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        add_text(p, lab)


# ---------------------------------------------------------------- sections
def cover(doc, D):
    T = D.TOUR
    t = new_table(doc, 1, [90, 92], pad=0)
    lp = first_par(t.cell(0, 0))
    add_pic(lp, KIT / "assets/logo.png", 33)
    rp = first_par(t.cell(0, 1)); rp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    t.cell(0, 1).vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
    add_text(rp, "Tour Proposal", font=BODY, size=8.5, bold=True)
    p2 = t.cell(0, 1).add_paragraph(); p2.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    add_text(p2, "Prepared for our trade partners", font=BODY, size=8.5, color=MUTED)
    rule = doc.add_paragraph(); pfmt(rule, after=6); border_bottom(rule, AMBER, sz=12, space=1)

    hp = pfmt(doc.add_paragraph(), after=6)
    add_pic(hp, pic(D, T["hero"], PAGE_W, PAGE_W / 84), PAGE_W)
    add_text(doc.add_paragraph(style="Eyebrow"), f'{T["style"]} · {T["theme"]} · {T["duration"]}')
    add_text(doc.add_paragraph(style="Cover Title Small"), T["title_small"])
    add_text(doc.add_paragraph(style="Cover Title Big"), T["title_big"])
    add_text(pfmt(doc.add_paragraph(), after=6), " – ".join(T["route"]), size=10.5)

    facts = [("Duration", T["duration"]), ("Group", T["group"]),
             ("Hotels", " / ".join(t_ for t_, _ in D.HOTEL_CATS) + " options"), ("Currency", T["currency"])]
    ft = new_table(doc, 1, [45.5] * 4, pad=2.2)
    for c, (lab, val) in zip(ft.rows[0].cells, facts):
        cell_bg(c, WARM); cell_borders(c, top=(LINE, 4), bottom=(LINE, 4), left=(WHITE, 12), right=(WHITE, 12))
        add_text(first_par(c), lab, font=HEAD, size=7, bold=True, color=BRAND, caps=True, spacing=0.6)
        add_text(c.add_paragraph(), val, size=8.3)
    pfmt(doc.add_paragraph(), after=4)

    it = new_table(doc, 1, [128, 54], pad=3)
    add_text(first_par(it.cell(0, 0)), T["intro"], size=10, color=MUTED)
    pc = it.cell(0, 1); cell_bg(pc, AMBER); pc.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
    add_text(first_par(pc), "Price from", font=HEAD, size=7, bold=True, caps=True, spacing=1.4)
    add_text(pc.add_paragraph(), common.money(D, D.lowest[0]), font=HEAVY, size=24)
    add_text(pc.add_paragraph(), "per person, net", size=8)
    pfmt(doc.add_paragraph(), after=6)

    stt = new_table(doc, 1, [PAGE_W / 3] * 3, pad=1)
    w = PAGE_W / 3 - 2
    for c, ref in zip(stt.rows[0].cells, T["strip"]):
        add_pic(first_par(c), pic(D, ref, round(w), w / 33), w)
    pfmt(doc.add_paragraph(), after=4)

    bar = new_table(doc, 1, [PAGE_W], pad=3)
    c = bar.cell(0, 0); cell_bg(c, INK); cell_margins(c, top=3, bottom=3)
    p = first_par(c); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    C = D.COMPANY
    add_text(p, f'{C["name"]} · {C["web"]} · Tel {C["tel"]}', size=7.8, color=WHITE, spacing=0.4)
    doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)


def glance(doc, D):
    T = D.TOUR
    heading(doc, "Trip at a glance")
    stats = list(T["stats"]) + [(sum(D.meal_count.values()),
                                 f'meals: {D.meal_count["B"]}B · {D.meal_count["L"]}L · {D.meal_count["D"]}D')]
    n = len(stats); w = PAGE_W / n
    st = new_table(doc, 1, [w] * n, pad=2)
    for c, (num, lab) in zip(st.rows[0].cells, stats):
        cell_bg(c, SOFT); cell_borders(c, left=(WHITE, 24), right=(WHITE, 24)); cell_margins(c, top=2.5, bottom=2.5)
        p = first_par(c); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        add_text(p, str(num), font=HEAVY, size=15, color=BRAND)
        q = c.add_paragraph(); q.alignment = WD_ALIGN_PARAGRAPH.CENTER
        add_text(q, lab, size=8, color=MUTED)

    sub(doc, "Why your clients will love it")
    hl = D.HIGHLIGHTS
    cw = PAGE_W / 3
    ht = new_table(doc, (len(hl) + 2) // 3, [cw] * 3, pad=2.4)
    for i, (title, text, days, ref) in enumerate(hl):
        c = ht.cell(i // 3, i % 3)
        cell_borders(c, top=(BRAND, 24), bottom=(LINE, 6), left=(WHITE, 24), right=(WHITE, 24))
        cell_margins(c, top=0, bottom=2.5)
        add_pic(first_par(c), pic(D, ref, round(cw - 5), (cw - 5) / 28), cw - 5)
        add_text(pfmt(c.add_paragraph(), before=3, after=1), title, font=HEAD, size=9.3, bold=True)
        add_text(pfmt(c.add_paragraph(), after=1), text, size=8.6, color=MUTED)
        add_text(c.add_paragraph(), days, size=7.5, color=BRAND_DK, bold=True)
    for row in ht.rows:
        no_split(row)

    sub(doc, f"Where you stay · {sum(n for _, n, _ in D.STAYS)} nights")
    k = len(D.STAYS); w = PAGE_W / k
    bt = new_table(doc, 1, [w] * k, pad=1.6)
    for i, (c, (s, n_, r)) in enumerate(zip(bt.rows[0].cells, D.STAYS)):
        cell_bg(c, WARM); cell_borders(c, top=(BRAND if i % 2 == 0 else AMBER, 24), left=(WHITE, 12), right=(WHITE, 12))
        cell_margins(c, top=2, bottom=2)
        add_text(first_par(c), s, font=HEAD, size=8.3, bold=True)
        add_text(c.add_paragraph(), f"{n_}N · Day {r}", size=7.5, color=MUTED)
    pfmt(doc.add_paragraph(), after=6)

    pt = new_table(doc, 1, [56, 126], pad=3)
    a, b = pt.cell(0, 0), pt.cell(0, 1)
    cell_bg(a, AMBER); cell_bg(b, SOFT); b.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
    add_text(first_par(a), "Price from", font=HEAD, size=7, bold=True, caps=True, spacing=1.4)
    add_text(a.add_paragraph(), common.money(D, D.lowest[0]), font=HEAVY, size=20)
    add_text(a.add_paragraph(), f"per person, net in {D.CUR_CODE}", size=8)
    add_text(first_par(b), common.price_from_text(D), size=8.8, color=MUTED)


def programme(doc, D):
    heading(doc, "Tour programme", page_break=True)
    t = new_table(doc, 1, [60, 122], pad=0)
    add_pic(first_par(t.cell(0, 0)), pic(D, D.TOUR["map"], 58), 58)
    inner = new_table(t.cell(0, 1), len(D.DAYS) + 1, [11, 96, 15], pad=1.4)
    head_row(inner, ["Day", "Itinerary", "Meals"])
    for row, d in zip(inner.rows[1:], D.DAYS):
        no_split(row)
        for c in row.cells:
            cell_borders(c, bottom=(LINE, 4))
        p0, p1, p2 = (first_par(c) for c in row.cells)
        for p in (p0, p1, p2):
            p.style = "Table Text"
        add_text(p0, f'{d["n"]:02d}', font=HEAD, bold=True, color=BRAND)
        add_text(p1, d["title"])
        add_text(p2, "/".join(meal_codes(d["meals"])) or "–", color=MUTED)
    # python-docx leaves an empty paragraph in the cell before the nested table; drop it
    cell = t.cell(0, 1)
    if cell.paragraphs and not cell.paragraphs[0].text:
        cell._tc.remove(cell.paragraphs[0]._p)
        cell._tc.append(el("w:p"))
    add_text(doc.add_paragraph(style="Small Note"), "B = Breakfast · L = Lunch · D = Dinner · Br = Brunch")


def route(doc, D):
    heading(doc, "Route & transfers")
    widths = [11, 69, 34, 34, 34]
    t = new_table(doc, len(D.LEGS) + 1, widths, pad=1.6)
    head_row(t, ["Day", "Leg", "Distance", "Travel time", "Mode"])
    for row, (day, leg, dist, tm, mode) in zip(t.rows[1:], D.LEGS):
        no_split(row)
        for c in row.cells:
            cell_borders(c, bottom=(LINE, 4))
            if "flight" in mode.lower():
                cell_bg(c, FLIGHT_ROW)
        for i, (c, v) in enumerate(zip(row.cells, (f"{day:02d}", leg, dist, tm, mode))):
            p = first_par(c); p.style = "Table Text"
            add_text(p, v, **({"font": HEAD, "bold": True, "color": BRAND} if i == 0 else {}))
    add_text(doc.add_paragraph(style="Small Note"), D.LEGS_NOTE)


def banner_par(doc, top=False, bottom=False):
    """A paragraph shaded in the brand colour; same-colour borders give it inner padding.
    Paragraphs (not a table) so Word, LibreOffice and Google Docs all keep it with the day below."""
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.space_before, pf.space_after, pf.keep_with_next = Pt(10 if top else 0), Pt(6 if bottom else 0), True
    pf.left_indent = pf.right_indent = Mm(2)
    ppr = p._p.get_or_add_pPr()
    bdr = el("w:pBdr")
    for side in ("top", "left", "bottom", "right"):
        if side in ("left", "right") or (side == "top" and top) or (side == "bottom" and bottom):
            bdr.append(el(f"w:{side}", **{"w:val": "single", "w:sz": 4, "w:space": 4, "w:color": BRAND}))
    ppr.append(bdr)
    ppr.append(el("w:shd", **{"w:val": "clear", "w:color": "auto", "w:fill": BRAND}))
    return p


def stay_banner(doc, D, name):
    found = common.stay_info(D, name)
    hs = common.hotels_for(D, name) if found else None
    p = banner_par(doc, top=True, bottom=not hs)
    p.paragraph_format.tab_stops.add_tab_stop(Mm(PAGE_W - 4), WD_TAB_ALIGNMENT.RIGHT)
    add_text(p, name, font=HEAVY, size=13, color=WHITE, caps=True, spacing=0.5)
    if found:
        add_text(p, f'\tDay {found[1]} · {plural(found[0], "night")}', font=HEAD, size=8.5, bold=True, color=WHITE)
    if hs:
        q = banner_par(doc, bottom=True)
        if len({h[0] for h in hs}) > 1:
            items = [(t_, h[0]) for (t_, _), h in zip(D.HOTEL_CATS, hs) if h[0].strip("–- ")]
        else:
            items = [("All", hs[0][0])]
        for i, (lab, hotel) in enumerate(items):
            add_text(q, f" {lab} ", font=HEAD, size=7, bold=True, color=INK, shade=AMBER)
            add_text(q, f" {hotel}" + ("      " if i < len(items) - 1 else ""), size=8, color=WHITE)


def day(doc, D, d):
    p = doc.add_paragraph(style="Day Title")
    p.paragraph_format.keep_with_next = True
    add_text(p, f'DAY {d["n"]:02d}   ', font=HEAVY, size=12, color=BRAND, bold=False)
    add_text(p, d["title"])
    m = pfmt(doc.add_paragraph(), after=4, keep=True)
    add_text(m, f" {meals_label(d['meals'])} ", size=7.5, shade=CHIP_MEAL)
    if d["night"]:
        add_text(m, "   ", size=7.5)
        add_text(m, f" Overnight: {d['night']} ", size=7.5, color=MUTED, shade=SOFT)
    for i, txt in enumerate(d["text"]):
        q = doc.add_paragraph()
        q.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        q.paragraph_format.widow_control = True
        if i == 0:
            q.paragraph_format.keep_together = True
        if d is D.DAYS[-1] and i == len(d["text"]) - 1:
            q.paragraph_format.keep_with_next = True     # keep the closing line with the last paragraph
        add_text(q, txt)
    if d is D.DAYS[-1]:
        add_text(doc.add_paragraph(), "*** End of the trip", font=HEAD, bold=True, color=BRAND_DK)
    if d["photos"]:
        w = PAGE_W / 3
        t = new_table(doc, 1, [w] * 3, pad=1.2)
        no_split(t.rows[0])
        for c, (ref, cap) in zip(t.rows[0].cells, d["photos"]):
            add_pic(first_par(c), pic(D, ref, round(w - 3), 1.5), w - 3)
            add_text(c.add_paragraph(style="Photo Caption"), cap)
    div = pfmt(doc.add_paragraph(), after=2)
    border_bottom(div, LINE, sz=4, space=1)


def itinerary(doc, D):
    first = True
    prev = None
    for d in D.DAYS:
        if d["stay"] != prev:
            if first:
                h = heading(doc, "Day-by-day itinerary")
                first = False
            stay_banner(doc, D, d["stay"])
            prev = d["stay"]
        day(doc, D, d)


def rich(par, html_text, **fmt):
    """PRICE_NOTE may contain <b>..</b>; render those parts bold."""
    for part in re.split(r"(<b>.*?</b>)", html_text):
        if part.startswith("<b>"):
            add_text(par, re.sub(r"</?b>", "", part), **{**fmt, "bold": True})
        elif part:
            add_text(par, re.sub(r"<[^>]+>", "", part), **fmt)


def price(doc, D):
    heading(doc, "Price", page_break=True)
    note = getattr(D, "PRICE_NOTE", f"All rates are <b>net in {D.CUR_CODE} per person</b>, sharing a double or twin room. "
                                    "Single supplement (S/S) applies per person in a single room.")
    rich(pfmt(doc.add_paragraph(), after=6), note, color=MUTED)
    for s in D.PRICES:
        has_ss = any(ss is not None for _, _, ss in s["rows"])
        hp = pfmt(doc.add_paragraph(), before=4, after=3, keep=True)
        add_text(hp, f' {s["name"].upper()} ', font=HEAD, size=8, bold=True, color=WHITE, shade=BRAND, spacing=0.6)
        add_text(hp, f'   {s["validity"]}', bold=True)
        cols = len(D.GROUPS) + (2 if has_ss else 1)
        first_w = 30
        rest = (PAGE_W - first_w) / (cols - 1)
        t = new_table(doc, len(s["rows"]) + 1, [first_w] + [rest] * (cols - 1), pad=1.4)
        head_row(t, ["Group size"] + list(D.GROUPS) + (["Single suppl."] if has_ss else []), align_right_from=1)
        for ri, (row, (cat, vals, ss)) in enumerate(zip(t.rows[1:], s["rows"])):
            no_split(row)
            cells = row.cells
            values = [cat] + [common.money(D, v) for v in vals] + ([f"+{common.money(D, ss)}"] if has_ss else [])
            for i, (c, v) in enumerate(zip(cells, values)):
                cell_borders(c, bottom=(LINE, 4))
                if ri == 1:
                    cell_bg(c, WARM)
                p = first_par(c); p.style = "Table Text"
                if i:
                    p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
                fmt = {"font": HEAD, "bold": True, "size": 8.3} if i == 0 else (
                      {"color": BRAND_DK, "bold": True} if has_ss and i == len(values) - 1 else {})
                add_text(p, v, **fmt)
        pfmt(doc.add_paragraph(), after=4)


def inclusions(doc, D):
    heading(doc, "Inclusions & exclusions")
    t = new_table(doc, 1, [90, 92], pad=3)
    for c, title, items, mark, color, bg in ((t.cell(0, 0), "Included", D.INCLUDED, "✓", GREEN, INC_BG),
                                             (t.cell(0, 1), "Not included", D.EXCLUDED, "✕", RED, None)):
        if bg:
            cell_bg(c, bg)
        cell_borders(c, top=(LINE, 6), bottom=(LINE, 6), left=(LINE, 6), right=(LINE, 6))
        cell_margins(c, top=3, bottom=3)
        add_text(pfmt(first_par(c), after=4), title, font=HEAD, size=10, bold=True)
        for it in items:
            p = c.add_paragraph()
            pf = p.paragraph_format
            pf.left_indent, pf.first_line_indent, pf.space_after = Mm(4.5), Mm(-4.5), Pt(2.5)
            pf.tab_stops.add_tab_stop(Mm(4.5))
            add_text(p, mark, color=color, size=8.8)
            add_text(p, "\t" + it, size=8.8)
    for title, items in getattr(D, "EXTRA_SECTIONS", []):
        heading(doc, title)
        for it in items:
            p = doc.add_paragraph()
            pf = p.paragraph_format
            pf.left_indent, pf.first_line_indent = Mm(5), Mm(-3.5)
            add_text(p, "•  " + it, size=8.8)


def hotels(doc, D):
    heading(doc, "Hotel category", page_break=True)
    cats = D.HOTEL_CATS
    first_w = 28
    rest = (PAGE_W - first_w) / len(cats)
    t = new_table(doc, len(D.HOTELS) + 1, [first_w] + [rest] * len(cats), pad=1.6)
    head_row(t, ["City"] + [c for _, c in cats])
    for row, (city, n, hs) in zip(t.rows[1:], D.HOTELS):
        no_split(row)
        cells = row.cells
        for c in cells:
            cell_borders(c, bottom=(LINE, 4))
        p = first_par(cells[0]); p.style = "Table Text"
        add_text(p, city, font=HEAD, bold=True, size=8.4)
        add_text(cells[0].add_paragraph(style="Table Text"), plural(n, "night"), color=BRAND_DK, size=8)
        targets = cells[1:]
        if len({h[0] for h in hs}) == 1:
            merged = targets[0].merge(targets[-1])
            for extra in merged.paragraphs[1:]:
                merged._tc.remove(extra._p)
            targets, hs = [merged], hs[:1]
        for c, (hotel, room, url) in zip(targets, hs):
            p = first_par(c); p.style = "Table Text"
            add_text(p, hotel, font=HEAD, bold=True, size=8.4)
            add_text(c.add_paragraph(style="Table Text"), room, color=MUTED, size=8)
            if url:
                add_text(c.add_paragraph(style="Table Text"), url, color=BRAND_DK, size=7.6)


def contact(doc, D):
    C = D.COMPANY
    pfmt(doc.add_paragraph(), after=6)
    t = new_table(doc, 1, [112, 70], pad=3)
    no_split(t.rows[0])
    for c in t.rows[0].cells:
        cell_bg(c, SOFT); cell_borders(c, top=(AMBER, 16)); cell_margins(c, top=3, bottom=3)
    a, b = t.rows[0].cells
    add_text(first_par(a), C["name"], font=HEAD, bold=True, size=8.5)
    add_text(a.add_paragraph(), C["address"], size=8.5, color=MUTED)
    add_text(a.add_paragraph(), C["license"], size=8.5, color=MUTED)
    add_text(first_par(b), "Contact", font=HEAD, bold=True, size=8.5)
    add_text(b.add_paragraph(), f'Tel: {C["tel"]}', size=8.5, color=MUTED)
    add_text(b.add_paragraph(), f'{C["email"]} · {C["web"]}', size=8.5, color=MUTED)
    credits = getattr(D, "PHOTO_CREDITS", [])
    if credits:
        add_text(doc.add_paragraph(style="Small Note"), "Additional photos via Wikimedia Commons: " + "; ".join(credits) + ".",
                 size=7)


# ---------------------------------------------------------------- font embedding
NS_W = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
NS_R = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
REL_FONT = "http://schemas.openxmlformats.org/officeDocument/2006/relationships/font"
CT_FONT = "application/vnd.openxmlformats-officedocument.obfuscatedFont"


def obfuscate(data, guid):
    """ECMA-376 font obfuscation: XOR the first 32 bytes with the GUID key, bytes in reverse order."""
    key = bytes.fromhex(guid.strip("{}").replace("-", ""))[::-1]
    b = bytearray(data)
    for i in range(32):
        b[i] ^= key[i % 16]
    return bytes(b)


def embed_fonts(path):
    zin = zipfile.ZipFile(path)
    files = {n: zin.read(n) for n in zin.namelist()}
    zin.close()
    files.pop("docProps/thumbnail.jpeg", None)   # python-docx template thumbnail
    rels_root = etree.fromstring(files["_rels/.rels"])
    for r in list(rels_root):
        if r.get("Target") == "docProps/thumbnail.jpeg":
            rels_root.remove(r)
    files["_rels/.rels"] = etree.tostring(rels_root, xml_declaration=True, encoding="UTF-8", standalone=True)

    ft = etree.fromstring(files["word/fontTable.xml"])
    rel_lines, n = [], 0
    for family, faces in FONTS.items():
        for f in ft.findall(f"{{{NS_W}}}font"):
            if f.get(f"{{{NS_W}}}name") == family:
                ft.remove(f)
        fe = etree.SubElement(ft, f"{{{NS_W}}}font", {f"{{{NS_W}}}name": family})
        etree.SubElement(fe, f"{{{NS_W}}}charset", {f"{{{NS_W}}}val": "00"})
        etree.SubElement(fe, f"{{{NS_W}}}family", {f"{{{NS_W}}}val": "auto"})
        etree.SubElement(fe, f"{{{NS_W}}}pitch", {f"{{{NS_W}}}val": "variable"})
        for face in ("Regular", "Bold", "Italic", "BoldItalic"):
            if face not in faces:
                continue
            n += 1
            guid = "{" + str(uuid.uuid4()).upper() + "}"
            rid = f"rIdFont{n}"
            files[f"word/fonts/font{n}.odttf"] = obfuscate((KIT / "fonts" / faces[face]).read_bytes(), guid)
            etree.SubElement(fe, f"{{{NS_W}}}embed{face}", {f"{{{NS_R}}}id": rid, f"{{{NS_W}}}fontKey": guid})
            rel_lines.append(f'<Relationship Id="{rid}" Type="{REL_FONT}" Target="fonts/font{n}.odttf"/>')
    files["word/fontTable.xml"] = etree.tostring(ft, xml_declaration=True, encoding="UTF-8", standalone=True)
    files["word/_rels/fontTable.xml.rels"] = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
        '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
        + "".join(rel_lines) + "</Relationships>").encode()

    ct = files["[Content_Types].xml"].decode()
    if 'Extension="odttf"' not in ct:
        ct = ct.replace("<Default ", f'<Default Extension="odttf" ContentType="{CT_FONT}"/><Default ', 1)
    ct = re.sub(r'<Override PartName="/docProps/thumbnail.jpeg"[^>]*/>', "", ct)
    files["[Content_Types].xml"] = ct.encode()

    st = etree.fromstring(files["word/settings.xml"])
    if st.find(f"{{{NS_W}}}embedTrueTypeFonts") is None:
        flag = etree.Element(f"{{{NS_W}}}embedTrueTypeFonts")
        after = [f"{{{NS_W}}}{t}" for t in ("writeProtection", "view", "zoom", "removePersonalInformation",
                                             "removeDateAndTime", "doNotDisplayPageBoundaries", "displayBackgroundShape",
                                             "printPostScriptOverText", "printFractionalCharacterWidth", "printFormsData")]
        idx = max([i + 1 for i, c in enumerate(st) if c.tag in after], default=0)
        st.insert(idx, flag)
    files["word/settings.xml"] = etree.tostring(st, xml_declaration=True, encoding="UTF-8", standalone=True)

    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
        order = ["[Content_Types].xml"] + [k for k in files if k != "[Content_Types].xml"]
        for name in order:
            z.writestr(name, files[name])


# ---------------------------------------------------------------- main
def build(tdir):
    D = common.load(tdir)
    doc = Document()
    setup_styles(doc)
    setup_page(doc, D)
    body = doc.element.body
    for p in list(body.findall(qn("w:p"))):   # template's empty first paragraph
        body.remove(p)
    cover(doc, D)
    glance(doc, D)
    programme(doc, D)
    route(doc, D)
    itinerary(doc, D)
    price(doc, D)
    inclusions(doc, D)
    hotels(doc, D)
    contact(doc, D)
    cp = doc.core_properties
    cp.title, cp.author, cp.subject = f'{D.NAME} – {D.TOUR["duration"]}', "365 Travel", "Tour proposal"
    cp.comments = ""
    out = KIT.parent / "output" / "word" / f'{D.TOUR["file"]}.docx'
    out.parent.mkdir(parents=True, exist_ok=True)
    doc.save(out)
    embed_fonts(out)
    print("wrote", out)
    return out


if __name__ == "__main__":
    for a in sys.argv[1:]:
        build(a)
