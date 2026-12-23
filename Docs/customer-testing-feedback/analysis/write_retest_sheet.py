"""Adds the R133 retest columns to a COPY of the customer's workbook.
Usage: python write_retest_sheet.py <original.xlsx> <figs.json> <enrol_results.json> <search_results.json> <new.xlsx> [tested_on_text]
figs.json: figures measured on the customer's original photos (written by the project's gate; customer data, not in the repo).
Green = the result is different from the customer's run and correct. Yellow = the new header cells."""
import json, sys
import openpyxl
from openpyxl.styles import Alignment, Font, PatternFill
orig, figs, enr, sea, dest = sys.argv[1:6]
where = sys.argv[6] if len(sys.argv) > 6 else "Railway (recognition API production), 23 December 2026"
F, ER, SR = json.load(open(figs)), json.load(open(enr)), json.load(open(sea))
GREEN, RED, GREY, HEAD = (PatternFill("solid", fgColor=c) for c in ("C6EFCE", "FFC7CE", "EDEDED", "FFFF99"))
STD = dict(height=20.0, px=80, centre=25.0, yaw=25.0, pitch=20.0, roll=20.0, live=0.58, match=0.42)
NEW = dict(height=15.0, px=60, centre=35.0, yaw=35.0, pitch=35.0, roll=25.0, live=0.50, match=0.50)
PLAIN = {"SPOOF_DETECTED_PASSIVE_PAD": "live-face check", "HEAD_TILTED_AWAY": "head tilted up/down", "ROAMING_TOO_FAR": "face too far / too small", "FACE_OFF_CENTER": "face off centre",
         "HEAD_TURNED_AWAY": "head turned left/right", "HEAD_TILTED_ROLL": "head tilted to a shoulder", "MULTIPLE_FACES": "several faces", "TOO_BLURRY": "too blurry", "TOO_BRIGHT": "too bright",
         "TOO_DARK": "too dark", "NO_FACE": "no face found", "DUPLICATE_FACE": "already enrolled (duplicate)", "RATE_LIMITED": "rate limit (retest again)"}
def changed(f):
    """The parameters whose old limit refused the photo and whose new value lets it through: list of (name, old, new, figure text)."""
    out = []
    if "height_pct" not in f: return out
    if NEW["height"] <= f["height_pct"] < STD["height"]: out.append(("Smallest face height (percent of the picture)", "20", "15", f"face is {f['height_pct']:.1f}% of the picture height"))
    if NEW["px"] <= f["height_px"] < STD["px"]: out.append(("Minimum face size (pixels)", "80", "60", f"face is {f['height_px']:.0f} px tall"))
    if STD["centre"] < f["centre"] <= NEW["centre"]: out.append(("Largest distance from the centre (percent)", "25", "35", f"face is {f['centre']:.1f}% from the centre"))
    if STD["yaw"] < abs(f["yaw"]) <= NEW["yaw"]: out.append(("Largest head turn left or right (degrees)", "25", "35", f"head turned {abs(f['yaw']):.1f} degrees"))
    if STD["pitch"] < abs(f["pitch"]) <= NEW["pitch"]: out.append(("Largest head nod up or down (degrees)", "20", "35", f"head nodded {abs(f['pitch']):.1f} degrees"))
    if STD["roll"] < abs(f["roll"]) <= NEW["roll"]: out.append(("Largest head roll (degrees)", "20", "25", f"head rolled {abs(f['roll']):.1f} degrees"))
    if f.get("live") is not None and NEW["live"] <= f["live"] < STD["live"]: out.append(("Live-person pass mark", "0.58", "0.50", f"live score {f['live']:.2f}"))
    return out
def still(f):
    """What still stops the photo with the new values (our measurement)."""
    why = []
    if "height_pct" not in f: return ["no face found"]
    if f["faces"] > 1: why.append("several faces")
    if f["height_pct"] < NEW["height"]: why.append(f"face only {f['height_pct']:.1f}% of the height (limit 15)")
    if f["height_px"] < NEW["px"]: why.append(f"face {f['height_px']:.0f} px (limit 60)")
    if f["centre"] > NEW["centre"]: why.append(f"{f['centre']:.1f}% from the centre (limit 35)")
    if abs(f["yaw"]) > NEW["yaw"]: why.append(f"head turn {abs(f['yaw']):.1f} (limit 35)")
    if abs(f["pitch"]) > NEW["pitch"]: why.append(f"head nod {abs(f['pitch']):.1f} (limit 35)")
    if abs(f["roll"]) > NEW["roll"]: why.append(f"head roll {abs(f['roll']):.1f} (limit 25)")
    if f.get("live") is not None and f["live"] < NEW["live"]: why.append(f"live score {f['live']:.2f} (pass mark 0.50)")
    return why
wb = openpyxl.load_workbook(orig)
def headers(ws, names):
    c0 = ws.max_column + 1
    for i, n in enumerate(names):
        c = ws.cell(1, c0 + i, n); c.fill = HEAD; c.font = Font(bold=True); c.alignment = Alignment(wrap_text=True, vertical="top")
        ws.column_dimensions[c.column_letter].width = 26 if i == 0 else 46
    return c0
def put(ws, r, c0, vals, fill):
    for i, v in enumerate(vals):
        c = ws.cell(r, c0 + i, v); c.alignment = Alignment(wrap_text=True, vertical="top")
        if fill is not None and i in (0, 1): c.fill = fill
        if fill is GREEN and i in (3, 4): c.fill = GREEN
# ---- enrolment
ws = wb["Enrollment - Errors"]
c0 = headers(ws, ["R133 retest result (" + where + ")", "Retest: plain words", "Parameter that changed the result (old -> new)", "Photo figure behind it", "Retest request ID", "Still refused because (our measurement)"])
n_pass = 0
for r in range(2, ws.max_row + 1):
    p = ws.cell(r, 3).value
    if not p or p not in ER: continue
    x, f = ER[p], F["enrol"].get(p, {})
    ok = x["http"] == 200 and x["outcome"] == "enrolled"
    ch = changed(f) if ok else []
    if ok:
        n_pass += 1
        vals = ["PASS - now enrolled", "Accepted and enrolled.", "; ".join(f"{a}: {o} -> {n}" for a, o, n, _ in ch) or "None (the photo also passes the standard values; the live score varies from run to run)", "; ".join(t for *_, t in ch) or "-", x["request_id"], "-"]
        put(ws, r, c0, vals, GREEN)
    else:
        code = x.get("code") or x.get("outcome")
        vals = ["FAIL - still refused", f"Refused: {PLAIN.get(code, code)}", "None (no parameter change makes this photo pass)", "; ".join(still(f)) or "-", x["request_id"], "; ".join(still(f)) or PLAIN.get(code, code)]
        put(ws, r, c0, vals, GREY)
# ---- search
ws2 = wb["Search - Errors"]
d0 = headers(ws2, ["R133 retest result (" + where + ")", "Retest: plain words", "Parameter that changed the result (old -> new)", "Photo figure behind it", "Similarity now", "Found as now", "Retest request ID"])
n_found = n_wrong = 0
for r in range(2, ws2.max_row + 1):
    p = ws2.cell(r, 3).value
    if not p or p not in SR: continue
    x, f = SR[p], F["probe"].get(p, {})
    sim = x.get("similarity")
    if x["http"] == 200 and x.get("found"):
        good = x["found"] == "S-" + p
        ch = changed(f)
        if good:
            n_found += 1
            vals = ["PASS - right person found", "Photo accepted by the checks and the right person was found.", "; ".join(f"{a}: {o} -> {n}" for a, o, n, _ in ch) or "None (the photo also passes the standard values)", "; ".join(t for *_, t in ch) or "-", f"{sim:.2f}" if sim is not None else "-", x["found"], x["request_id"]]
            put(ws2, r, d0, vals, GREEN)
        else:
            n_wrong += 1
            put(ws2, r, d0, ["FAIL - WRONG PERSON", f"Found {x['found']} instead.", "-", "; ".join(still(f)) or "-", f"{sim:.2f}", x["found"], x["request_id"]], RED)
    elif x["http"] == 200:
        s0 = F["sim"].get(p)
        note = "Photo accepted by the checks; nobody reached the match line 0.50." + (f" Own-photo similarity {s0:.2f}: a stricter match line (0.42 -> 0.50) is why." if s0 is not None and 0.42 <= s0 < 0.50 else "")
        put(ws2, r, d0, ["FAIL - nobody found", note, "Match strictness: 0.42 -> 0.50 (only if the similarity is between 0.42 and 0.50)" if s0 is not None and 0.42 <= s0 < 0.50 else "None", "; ".join(t for *_, t in changed(f)) or "-", f"{sim:.2f}" if sim is not None else "-", "-", x["request_id"]], GREY)
    else:
        code = x.get("code")
        put(ws2, r, d0, ["FAIL - still refused", f"Refused: {PLAIN.get(code, code)}", "None (no parameter change makes this photo pass)", "; ".join(still(f)) or "-", "-", "-", x["request_id"]], GREY)
# ---- summary
s = wb["Overall Summary"]; r0 = s.max_row + 2
rows = [("R133 retest on " + where, ""), ("Enrolment: refused in the customer's run", f"=COUNTA('Enrollment - Errors'!C2:C{wb['Enrollment - Errors'].max_row})"),
        ("Enrolment: now enrolled", f"=COUNTIF('Enrollment - Errors'!{openpyxl.utils.get_column_letter(c0)}2:{openpyxl.utils.get_column_letter(c0)}{wb['Enrollment - Errors'].max_row},\"PASS*\")"),
        ("Search: failed in the customer's run", f"=COUNTA('Search - Errors'!C2:C{ws2.max_row})"),
        ("Search: now the right person found", f"=COUNTIF('Search - Errors'!{openpyxl.utils.get_column_letter(d0)}2:{openpyxl.utils.get_column_letter(d0)}{ws2.max_row},\"PASS*\")"),
        ("Search: wrong person found", f"=COUNTIF('Search - Errors'!{openpyxl.utils.get_column_letter(d0)}2:{openpyxl.utils.get_column_letter(d0)}{ws2.max_row},\"*WRONG*\")"),
        ("Colour key", "Green = the result is different from the customer's run and correct; grey = unchanged (still refused or nobody found); red = wrong person. Yellow headers = new columns.")]
for i, (a, b) in enumerate(rows):
    s.cell(r0 + i, 1, a).font = Font(bold=(i == 0)); s.cell(r0 + i, 2, b)
    for c in (1, 2): s.cell(r0 + i, c).fill = HEAD
wb.save(dest); print("enrolled now", n_pass, "found now", n_found, "wrong", n_wrong)
