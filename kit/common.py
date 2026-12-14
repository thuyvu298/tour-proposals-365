"""Shared tour logic for the PDF builder (build.py) and the Word builder (build_docx.py).

load(tour_dir) returns the tour's data module with derived values attached, so both outputs
read the same numbers (meal counts, lowest price, currency) from one place.
"""
import importlib.util
from pathlib import Path

MEAL = {"B": "Breakfast", "L": "Lunch", "D": "Dinner", "Br": "Brunch"}


def meal_codes(m):
    return m.split(",") if "," in m else list(m)


def meals_label(m):
    return " · ".join(MEAL[c] for c in meal_codes(m)) or "No meals"


def plural(n, w):
    return f'{n} {w}{"s" if n != 1 else ""}'


def load(tdir):
    tdir = Path(tdir).resolve()
    spec = importlib.util.spec_from_file_location("data", tdir / "data.py")
    D = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(D)
    D.TDIR = tdir
    # Price currency defaults to GBP; a tour quoted in another currency sets CURRENCY_SYMBOL / CURRENCY_CODE.
    D.CUR_SYM = getattr(D, "CURRENCY_SYMBOL", "£")
    D.CUR_CODE = getattr(D, "CURRENCY_CODE", "GBP")
    D.meal_count = {k: sum(meal_codes(d["meals"]).count(k) for d in D.DAYS) for k in "BLD"}
    D.lowest = min((p, r[0], i, s) for s in D.PRICES for r in s["rows"] for i, p in enumerate(r[1]))
    D.lowest_for_2 = min(r[1][0] for s in D.PRICES for r in s["rows"])
    D.NAME = D.TOUR.get("name", f'{D.TOUR["title_small"]} {D.TOUR["title_big"]}')
    return D


def money(D, v):
    return f"{D.CUR_SYM}{v:,}"


def img_path(D, ref):
    """An int N means img/imgN.jpg (from the original .docx); a str means img/<str>."""
    return D.TDIR / (f"img/img{ref}.jpg" if isinstance(ref, int) else f"img/{ref}")


def hotels_for(D, stay):
    return next((h for c, _, h in D.HOTELS if c == stay or c.startswith(stay) or stay.startswith(c)), None)


def stay_info(D, name):
    return next(((n, r) for s, n, r in D.STAYS if s == name), None)


def price_from_text(D):
    g0 = D.GROUPS[0]
    return (f'Based on {D.lowest[1]}, {D.GROUPS[D.lowest[2]]} travellers, {D.lowest[3]["validity"]}. '
            f'Rates for {g0} traveller{"" if g0 == "1" else "s"} start at {money(D, D.lowest_for_2)} per person. '
            f'Full price grid on the Price page.')
