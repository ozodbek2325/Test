"""Check the handwritten working line by line, then write the two solution booklets as HTML."""
import importlib.util, pathlib, random, re, sys
from fractions import Fraction
from solutions import HISOBLANG, TENGLAMA, TENGLAMA_VARS

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent


def load(folder):
    sys.path.insert(0, str(ROOT / folder))
    spec = importlib.util.spec_from_file_location(folder + "_q", ROOT / folder / "questions.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    sys.path.pop(0)
    return m


# ------------------------------------------------------------------ checker
SKIP = re.compile(r"…|soat|min|[IVXLCDM]{2,}|◇|∘")


def to_py(s, names):
    s = s.replace("·", "*").replace(":", "/").replace("−", "-")
    s = re.sub(r"(\d),(\d)", r"\1.\2", s)                       # decimals
    s = re.sub(r"(\d+)\[(\d+)/(\d+)\]", r"(\1+F(\2,\3))", s)     # mixed numbers
    s = re.sub(r"(\d)\s*([a-z(])", r"\1*\2", s)                  # 4x, 5(
    s = re.sub(r"\)\s*\(", ")*(", s)
    s = re.sub(r"(?<![\w.])(\d+\.\d+)", r'F("\1")', s)           # exact decimals
    s = re.sub(r"(?<![\w.\"])(\d+)(?![\w.\"])", r"F(\1)", s)     # exact integers
    return s


def check_line(line, env):
    if SKIP.search(line) or "=" not in line:
        return False
    names = {k: Fraction(v) for k, v in env.items() if v is not None}
    for seg in re.split(r",\s+", line):
        parts = [p for p in seg.split("=")]
        if len(parts) < 2:
            continue
        used = set(re.findall(r"(?<![A-Za-z])[a-z](?![a-z])", seg))
        if not used <= set(names):
            raise AssertionError(f"unknown letter in {line!r}")
        vals = [eval(to_py(p, names), {"F": Fraction}, dict(names)) for p in parts]
        assert all(v == vals[0] for v in vals), (line, vals)
    return True


checked = 0
for n, lines in HISOBLANG.items():
    for ln in lines:
        checked += check_line(ln, {})
for n, lines in TENGLAMA.items():
    for ln in lines:
        checked += check_line(ln, TENGLAMA_VARS[n])
assert set(HISOBLANG) == set(range(1, 51)) and set(TENGLAMA) == set(range(1, 51))
print("lines checked:", checked)


# ------------------------------------------------------------------ rendering
def fr(a, b):
    return f'<span class="fr"><span>{a}</span><span>{b}</span></span>'


def hand(line):
    s = line
    s = re.sub(r"(\d+)\[(\d+)/(\d+)\]", lambda m: m.group(1) + fr(m.group(2), m.group(3)), s)
    s = re.sub(r"(\d*[a-z]?)/(\d+)", lambda m: fr(m.group(1), m.group(2)), s)
    s = re.sub(r"(?<![\d,])\d{5,}(?![\d,])", lambda m: f"{int(m.group()):,}".replace(",", " "), s)
    s = s.replace("   …   ", '<span class="gap">…</span>')
    return s


CSS = """
@font-face { font-family: Hand; src: url('../fonts/Caveat[wght].ttf'); font-weight: 400 700; }
@page { size: A4; margin: 13mm 12mm 14mm; }
* { box-sizing: border-box; }
html { -webkit-print-color-adjust: exact; print-color-adjust: exact; }
body { margin: 0; font-family: Hand, "DejaVu Sans", sans-serif; color: #1b3f9c; }
.mast { display: flex; justify-content: space-between; align-items: flex-end; border-bottom: 2px solid #1f3a5f;
        padding-bottom: 2.5mm; margin-bottom: 4mm; font-family: Inter, sans-serif; color: #1f3a5f; }
.mast h1 { margin: 0; font-size: 21pt; font-weight: 800; letter-spacing: .04em; }
.mast span { font-size: 11pt; font-weight: 700; letter-spacing: .14em; color: #8a9bb3; }
.cols { columns: 2; column-gap: 8mm; column-rule: 1px solid #c9d1dc; }
.s { break-inside: avoid; margin: 0 0 2.6mm; padding: 1.6mm 2.6mm 2mm 2.6mm; border-radius: 1mm;
     background-color: #fff;
     background-image: linear-gradient(#d3deef .7px, transparent .7px), linear-gradient(90deg, #d3deef .7px, transparent .6px);
     background-size: 5mm 5mm; border: 1px solid #d5dde9; }
.s { display: flex; gap: 3mm; }
.w { flex: 1; min-width: 0; }
.n { flex: none; display: inline-flex; align-items: center; justify-content: center; width: 8mm; height: 8mm; border: 1.6px solid #c0392b;
     border-radius: 50%; color: #c0392b; font-weight: 700; font-size: 15pt; margin-top: .5mm; transform: rotate(-4deg); }
.l { font-size: 15.5pt; line-height: 1.2; }
.ans { margin-top: .8mm; font-size: 15.5pt; font-weight: 700; }
.ans b { display: inline-block; border: 1.8px solid #1b3f9c; border-radius: 2.5mm 1.5mm 3mm 1.8mm; padding: .4mm 2mm; }
.fr { display: inline-flex; flex-direction: column; vertical-align: middle; text-align: center; font-size: 78%; line-height: 1; margin: 0 1px; }
.fr span:first-child { border-bottom: 1.4px solid currentColor; padding: 0 2px 1px; }
.gap { margin: 0 4mm; }
"""


def plain_len(line):
    return len(re.sub(r"\[\d+/\d+\]", "ab", line))


def steps(line, limit=27):
    """Break a long '=' chain into handwritten steps: 'A = B', then '= C', '= D' on new lines."""
    if plain_len(line) <= limit or "=" not in line or re.search(r",\s", line):
        return [(line, False)]
    parts = [p.strip() for p in line.split("=")]
    out = [(f"{parts[0]} = {parts[1]}", False)]
    out += [(f"= {p}", True) for p in parts[2:]]
    return out


def booklet(title, Q, sols):
    rnd = random.Random(7)
    blocks = []
    for n, it in enumerate(Q, 1):
        rows = ""
        for line in sols[n]:
            for text, cont in steps(line):
                dx = rnd.uniform(0, 1.0) + (6 if cont else 0)
                rows += (f'<div class="l" style="transform:translateX({dx:.2f}mm) rotate({rnd.uniform(-.5, .5):.2f}deg)">'
                         f'{hand(text)}</div>')
        blocks.append(f'<div class="s" id="s{n}"><span class="n">{n}</span><div class="w">{rows}'
                      f'<div class="ans">Javob: <b>{it["key"]}) {it["correct"]}</b></div></div></div>')
    return (f'<!DOCTYPE html><html lang="uz"><head><meta charset="utf-8"><title>{title}</title><style>{CSS}</style></head>'
            f'<body><div class="mast"><h1>{title}</h1><span>IQIDORLAB</span></div><div class="cols">{"".join(blocks)}</div></body></html>')


(HERE / "html").mkdir(exist_ok=True)
hq = load("Hisoblang_banki").Q
tq = load("Tenglamalar_banki").Q
(HERE / "html" / "hisoblang.html").write_text(booklet("HISOBLANG · YECHIMLAR", hq, HISOBLANG), encoding="utf-8")
(HERE / "html" / "tenglama.html").write_text(booklet("TENGLAMANI YECHING · YECHIMLAR", tq, TENGLAMA), encoding="utf-8")
print("html written")

# English versions (same working, English number conventions and wording)
sys.path.insert(0, str(ROOT / "English"))
import en
(HERE / "html" / "hisoblang_en.html").write_text(en.html(booklet("CALCULATE · SOLUTIONS", hq, HISOBLANG)), encoding="utf-8")
(HERE / "html" / "tenglama_en.html").write_text(en.html(booklet("SOLVE THE EQUATION · SOLUTIONS", tq, TENGLAMA)), encoding="utf-8")
print("english html written")
