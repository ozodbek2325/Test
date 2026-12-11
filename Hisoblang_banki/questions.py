"""50 original 'Hisoblang' items.

Pure numeric items are written once, in a small Python-syntax notation, and that same text is
both evaluated (exactly, with Fractions) and turned into the printed expression, so what the
student sees is what was checked:
    F(a, b)    fraction a/b          M(w, a, b)  mixed number w a/b
    D('2,5')   decimal 2,5           *  ->  ·     /  ->  :     -  ->  −
Each item also carries the setter's own hand answer (`ans`), which must agree with the evaluation.
Items that cannot be written that way (sequences with "…", Roman numerals, new operations,
units) carry a printed form and an independent Python computation of the value.
"""
import ast, re, random
from fractions import Fraction


def fr(a, b):
    return f'<span class="fr"><span>{a}</span><span>{b}</span></span>'


def mx(w, a, b):
    return f'{w}{fr(a, b)}'


# --------------------------------------------------------------- notation → value / HTML
def F(a, b):
    return Fraction(a, b)


def M(w, a, b):
    return Fraction(w * b + a, b)


def D(s):
    return Fraction(s.replace(",", "."))


class _Exact(ast.NodeTransformer):
    def visit_Constant(self, node):
        if isinstance(node.value, int):
            return ast.Call(ast.Name("Fraction", ast.Load()), [node], [])
        return node


def evaluate(expr):
    tree = _Exact().visit(ast.parse(expr, mode="eval"))
    ast.fix_missing_locations(tree)
    return eval(compile(tree, "<expr>", "eval"), {"Fraction": Fraction, "F": F, "M": M, "D": D})


def render(expr):
    s = expr
    s = re.sub(r"M\((\d+),\s*(\d+),\s*(\d+)\)", lambda m: "\0" + mx(*m.groups()) + "\1", s)
    s = re.sub(r"F\((\d+),\s*(\d+)\)", lambda m: "\0" + fr(*m.groups()) + "\1", s)
    s = re.sub(r"D\('([\d,]+)'\)", r"\1", s)
    parts = re.split("(\x00[^\x01]*\x01)", s)
    out = []
    for p in parts:
        if p.startswith("\0"):
            out.append(p[1:-1])
            continue
        p = re.sub(r"\s*\*\s*", " · ", p)
        p = re.sub(r"\s*/\s*", " : ", p)
        p = re.sub(r"\s*-\s*", " − ", p)
        p = re.sub(r"\s*\+\s*", " + ", p)
        p = re.sub(r"(?<![\d,])\d{5,}(?![\d,])", lambda m: f"{int(m.group()):,}".replace(",", "\u202f"), p)
        out.append(p)
    return "".join(out).replace("( ", "(").replace(" )", ")").strip()


def fmt(v, mode):
    """Print a value the way the options show it."""
    if isinstance(v, str):
        return v
    v = Fraction(v)
    if mode == "dec":
        s = f"{float(v):.4f}".rstrip("0").rstrip(".")
        assert Fraction(s) == v, v
        return s.replace(".", ",")
    if v.denominator == 1:
        n = v.numerator
        return f"{n:,}".replace(",", " ") if abs(n) >= 10000 else str(n)
    w, r = divmod(v.numerator, v.denominator)
    return mx(w, r, v.denominator) if w else fr(r, v.denominator)


# --------------------------------------------------------------- the bank
Q = []
H_ = "Hisoblang:"
QU = "Qulay usul bilan hisoblang:"


def q(level, prompt, ans, dist, sol, family, expr=None, shown=None, value=None, mode="auto"):
    """expr: evaluable notation; or shown (HTML) + value (independently computed)."""
    n = len(Q) + 1
    if expr is not None:
        value, shown = evaluate(expr), render(expr)
    if mode == "auto":
        mode = "dec" if (expr and "D(" in expr) else "frac"
    if not isinstance(ans, str):
        assert Fraction(value) == Fraction(ans), (n, value, ans)
    else:
        assert value == ans, (n, value, ans)
    opts_vals = [ans] + list(dist)
    printed = [fmt(v, mode) for v in opts_vals]
    assert len(dist) == 4 and len(set(printed)) == 5, (n, printed)
    Q.append(dict(level=level, prompt=prompt, eq=shown, correct=printed[0], dist=printed[1:],
                  sol=sol, family=family, expr=expr))


A, B, C = "A", "B", "C"

# ============================ A. OSON (1–10) ==============================
q(A, H_, 90, [10, 300, 9, 270], "Bir bosqichli amallar chapdan o'ngga: 900 : 30 = 30, 30 · 3 = 90",
  "chapdan o'ngga", expr="900 / 30 * 3")
q(A, H_, 700, [100, 1080, 710, 360], "Avval qavs ichida bo'lish: 60 : 6 = 10;  (360 − 10) · 2 = 700",
  "qavs ichida tartib", expr="(360 - 60 / 6) * 2")
q(A, H_, 179, [50, 204, 175, 26], "52 · 3 = 156, 100 : 4 = 25;  48 + 156 − 25 = 179",
  "amallar tartibi", expr="48 + 52 * 3 - 100 / 4")
q(A, QU, 49, [7, 343, 294, 0], "7 · 7 · (7 − 6) = 49",
  "umumiy ko'paytuvchi", expr="7 * 7 * 7 - 7 * 7 * 6")
q(A, QU, 37000, [3700, 370000, 29600, 37125], "8 · 125 = 1000 ⇒ 37 · 1000 = 37 000",
  "o'rin almashtirish", expr="8 * 37 * 125")
q(A, QU, 5600, [5544, 5656, 6000, 5500], "56 · 99 + 56 · 1 = 56 · 100 = 5 600",
  "yashirin ko'paytuvchi 1", expr="56 * 99 + 56")
q(A, H_, 20, [11, 2, 200, 15], "2,5 · 4 = 10;  0,25 · 40 = 10;  10 + 10 = 20",
  "o'nli kasr", expr="D('2,5') * 4 + D('0,25') * 40")
q(A, H_, Fraction(7, 2), [Fraction(17, 4), 3, Fraction(13, 4), Fraction(5, 2)],
  "2¾ − ¾ = 2;  2 + 1½ = 3½", "aralash son", expr="M(2, 3, 4) + M(1, 1, 2) - F(3, 4)")
q(A, "Hisoblang (javobni arab raqamlarida yozing):", 59, [41, 79, 141, 61],
  "XC = 90, XL = 40, IX = 9 ⇒ 90 − 40 + 9 = 59", "Rim raqamlari",
  shown="XC − XL + IX", value=90 - 40 + 9)
q(A, H_, 10, [9010, 0, 1990, 100], "1 000 000 : 1000 = 1000;  99 · 10 = 990;  1000 − 990 = 10",
  "katta sonlar", expr="1000000 / 1000 - 99 * 10")

# ============================ B. O'RTA (11–30) ============================
q(B, H_, 8, [40, 320, 16, 5], "15 · 8 + 8 · 25 = 8 · 40 = 320;  320 : 40 = 8",
  "umumiy ko'paytuvchi", expr="(15 * 8 + 8 * 25) / 40")
q(B, H_, 5, [80, 20, 30, 120], "2 · 3 · 4 · 5 = 120;  6 · 4 = 24;  120 : 24 = 5",
  "qavsdagi bo'luvchi", expr="2 * 3 * 4 * 5 / (6 * 4)")
q(B, H_, 60, [4, 40, 600, 30], "48 : 8 = 6;  12 − 4 : 2 = 10;  6 · 10 = 60",
  "amallar tartibi", expr="48 / (3 + 5) * (12 - 4 / 2)")
q(B, H_, 328, [256, 344, 392, 320], "20 − 14 = 6;  100 − 18 = 82;  4 · 82 = 328",
  "ichma-ich qavslar", expr="4 * (100 - 3 * (20 - 2 * 7))")
q(B, QU, 4000, [4700, 3300, 4050, 3600], "47 · (36 + 64) − 700 = 4 700 − 700 = 4 000",
  "umumiy ko'paytuvchi", expr="36 * 47 + 47 * 64 - 700")
q(B, H_, 45, [720, 450, Fraction(9, 2), 180], "4500 : 25 : 4 = 4500 : (25 · 4) = 4500 : 100 = 45",
  "ketma-ket bo'lish", expr="4500 / 25 / 4")
q(B, H_, 1110, [1100, 1107, 1010, 1111], "999 + 1 = 1000, 99 + 1 = 100, 9 + 1 = 10 ⇒ 1110",
  "yaxlitlash", expr="999 + 99 + 9 + 3")
q(B, QU, 100000, [10000, 1000000, 80000, 100800], "125 · 32 · 25 = (125 · 8) · (4 · 25) = 1000 · 100",
  "ko'paytuvchini ajratish", expr="125 * 32 * 25")
q(B, QU, 250, [25, 2500, 100, 205], "25 · (3,6 + 6,4) = 25 · 10 = 250",
  "o'nli kasr + qulay usul", expr="D('3,6') * 25 + D('6,4') * 25")
q(B, H_, Fraction(53, 10), [Fraction(22, 5), Fraction(51, 10), 10, Fraction(97, 20)],
  "7,2 − 2,35 = 4,85;  4,85 + 0,45 = 5,3", "o'nli kasr", expr="D('7,2') - D('2,35') + D('0,45')")
q(B, H_, 63, [81, 54, 60, 72], "60 · ¾ = 45;  45 · ⅖ = 18;  45 + 18 = 63", "sonning qismi",
  shown=f"60 ning {fr(3,4)} qismi + 45 ning {fr(2,5)} qismi",
  value=60 * Fraction(3, 4) + 45 * Fraction(2, 5))
q(B, H_, 4, [Fraction(47, 12), Fraction(49, 12), Fraction(17, 6), Fraction(26, 3)],
  "63/12 − 28/12 + 13/12 = 48/12 = 4", "aralash sonlar", expr="M(5, 1, 4) - M(2, 1, 3) + M(1, 1, 12)")
q(B, H_, Fraction(15, 16), [Fraction(2, 15), 1, Fraction(7, 8), Fraction(31, 32)],
  "8/16 + 4/16 + 2/16 + 1/16 = 15/16  (1 dan 1/16 kam)", "kasrlar yig'indisi",
  expr="F(1, 2) + F(1, 4) + F(1, 8) + F(1, 16)")
q(B, "Hisoblang (javobni soat va minutlarda yozing):", "3 soat 40 min",
  ["4 soat 40 min", "3 soat 30 min", "2 soat 40 min", "3 soat 50 min"],
  "165 + 110 − 55 = 220 min = 3 soat 40 min", "vaqt birliklari",
  shown="2 soat 45 min + 1 soat 50 min − 55 min",
  value=(lambda m: f"{m // 60} soat {m % 60} min")(2 * 60 + 45 + 1 * 60 + 50 - 55))
q(B, H_, 13, [10, 130, 1, 26], "13 · (7 + 3) = 130;  5 · (9 − 7) = 10;  130 : 10 = 13",
  "ikki tomonlama qulay usul", expr="(13 * 7 + 13 * 3) / (9 * 5 - 5 * 7)")
q(B, QU, 1000, [740, 1370, 1100, 630], "37 · (3 + 7) + 63 · 10 = 370 + 630 = 1000",
  "ikki bosqichli qulay usul", expr="37 * 3 + 37 * 7 + 63 * 10")
q(B, H_, 23, [1, 11, 22, 265], "144 − 121 = 23", "kvadratlar", expr="12 * 12 - 11 * 11")
q(B, H_, 210, [200, 220, 190, 420], "(1 + 20) + (2 + 19) + … — 10 ta juftlik, har biri 21 ⇒ 210",
  "ketma-ketlik yig'indisi", shown="1 + 2 + 3 + … + 19 + 20", value=sum(range(1, 21)))
q(B, H_, 650, [625, 1300, 600, 676], "25 ta qo'shiluvchi; (2 + 50) · 25 : 2 = 650",
  "juft sonlar yig'indisi", shown="2 + 4 + 6 + … + 48 + 50", value=sum(range(2, 51, 2)))
q(B, H_, 100, [0, 200, 99, 101], "100 ta juftlik (200 − 199), (198 − 197), …, (2 − 1), har biri 1 ⇒ 100",
  "juftlab guruhlash", shown="200 − 199 + 198 − 197 + … + 2 − 1",
  value=sum(k if k % 2 == 0 else -k for k in range(1, 201)))

# ============================ C. MURAKKAB (31–50) =========================
q(C, QU, 80, [8, 800, Fraction(4, 5), 64], "(0,125 · 8) · (3,2 · 25) = 1 · 80 = 80",
  "o'nli kasrlarni juftlash", expr="D('0,125') * D('3,2') * 25 * 8")
q(C, H_, 44, [Fraction(22, 5), 440, 30, 49], "4,8 : 0,16 = 480 : 16 = 30;  0,7 : 0,05 = 70 : 5 = 14;  30 + 14 = 44",
  "o'nli kasrga bo'lish", expr="D('4,8') / D('0,16') + D('0,7') / D('0,05')")
q(C, H_, Fraction(11, 2), [Fraction(21, 4), Fraction(13, 2), Fraction(9, 2), Fraction(43, 8)],
  "Birinchi qavs: 8⅛;  ikkinchi qavs: 2⅝;  8⅛ − 2⅝ = 5½", "aralash sonlar",
  expr="(M(5, 3, 8) + M(2, 3, 4)) - (M(1, 7, 8) + F(3, 4))")
q(C, "Hisoblang (javobni arab raqamlarida yozing):", 27, [127, 37, 1027, 73],
  "MMXXVI = 2026, MCMXCIX = 1999 ⇒ 27", "Rim raqamlari",
  shown="MMXXVI − MCMXCIX", value=2026 - 1999)
q(C, H_, 12345, [11111, 12355, 12245, 54321],
  "Birlar: 5 ta 1, o'nlar: 4 ta, yuzlar: 3 ta, minglar: 2 ta, o'n minglar: 1 ta ⇒ 12 345",
  "xona birliklari", expr="1 + 11 + 111 + 1111 + 11111")
q(C, H_, 400, [380, 420, 390, 800], "20 ta toq son; (1 + 39) · 20 : 2 = 400",
  "toq sonlar yig'indisi", shown="1 + 3 + 5 + … + 37 + 39", value=sum(range(1, 40, 2)))
q(C, H_, 10000, [10100, 9900, 5050, 20000],
  "2 · (1 + … + 99) + 100 = 2 · 4 950 + 100 = 10 000", "«tog'» yig'indi",
  shown="1 + 2 + 3 + … + 99 + 100 + 99 + … + 3 + 2 + 1",
  value=2 * sum(range(1, 100)) + 100)
q(C, H_, 50, [0, 100, 2550, 49], "50 ta juftlik: (2 − 1) + (4 − 3) + … + (100 − 99) = 50",
  "ikki yig'indi ayirmasi", shown="(2 + 4 + 6 + … + 100) − (1 + 3 + 5 + … + 99)",
  value=sum(range(2, 101, 2)) - sum(range(1, 100, 2)))
q(C, H_, 3, [1, 20, 60, 6], "Har bir qo'shiluvchi 3 marta katta: 3 + 6 + … + 60 = 3 · (1 + 2 + … + 20) ⇒ 3",
  "yig'indilar nisbati", shown="(3 + 6 + 9 + … + 60) : (1 + 2 + 3 + … + 20)",
  value=Fraction(sum(range(3, 61, 3)), sum(range(1, 21))))
q(C, H_, 9900, [99, 9999, 10000, 9800], "100 ta juftlik: (100 − 1) + (101 − 2) + … + (199 − 100), har biri 99 ⇒ 9 900",
  "ikki yig'indi ayirmasi", shown="(100 + 101 + … + 199) − (1 + 2 + … + 100)",
  value=sum(range(100, 200)) - sum(range(1, 101)))
q(C, H_, 579, [1001, 597, 975, 5790], "123123 = 123 · 1001, 456456 = 456 · 1001 ⇒ 123 + 456 = 579",
  "1001 ga ko'paytirish", expr="123123 / 1001 + 456456 / 1001")
q(C, H_, 2026, [0, 456, 2482, 1570], "1001 · 456 = 456 456 ⇒ 456 456 − 456 456 + 2026 = 2026",
  "1001 ga ko'paytirish", expr="1001 * 456 - 456456 + 2026")
q(C, H_, 1, [0, 49, 2, 25], "24 · 26 = (25 − 1)(25 + 1) = 625 − 1 = 624 ⇒ 625 − 624 = 1",
  "yaqin sonlar ko'paytmasi", expr="25 * 25 - 24 * 26")
q(C, QU, 5000, [2500, 4500, 10000, 5500],
  "45 · (27 + 23) + 55 · (23 + 27) = (45 + 55) · 50 = 5 000", "guruhlash",
  expr="45 * 27 + 55 * 23 + 45 * 23 + 55 * 27")
q(C, "a ◇ b = a · a − b amali berilgan. Hisoblang:", 71, [6, 81, 9, 61],
  "4 ◇ 7 = 16 − 7 = 9;  9 ◇ 10 = 81 − 10 = 71", "yangi amal",
  shown="(4 ◇ 7) ◇ 10", value=(lambda o: o(o(4, 7), 10))(lambda a, b: a * a - b))
q(C, H_, Fraction(202, 5), [36, Fraction(222, 5), Fraction(207, 5), 41],
  "8 ta qo'shiluvchi, juftlab: (1,2 + 8,9) · 4 = 10,1 · 4 = 40,4", "o'nli kasrli ketma-ketlik",
  shown="1,2 + 2,3 + 3,4 + … + 7,8 + 8,9",
  value=sum(Fraction(12 + 11 * k, 10) for k in range(8)), mode="dec")
q(C, H_, 111111, [111105, 111115, 11111, 1111111], "12345 · 9 = 111 105;  111 105 + 6 = 111 111",
  "son naqshi", expr="12345 * 9 + 6")
q(C, H_, 135, [165, 145, 155, 125],
  "Uchliklar: (1 + 2 − 3) + (4 + 5 − 6) + … = 0 + 3 + 6 + … + 27 = 135", "uchlab guruhlash",
  shown="1 + 2 − 3 + 4 + 5 − 6 + 7 + 8 − 9 + … + 28 + 29 − 30",
  value=sum(-k if k % 3 == 0 else k for k in range(1, 31)))
q(C, H_, Fraction(5, 14), [Fraction(5, 7), Fraction(1, 7), Fraction(1, 2), Fraction(3, 7)],
  "1/6 = 1/2 − 1/3, 1/12 = 1/3 − 1/4, …, 1/42 = 1/6 − 1/7 ⇒ 1/2 − 1/7 = 5/14", "teleskopik yig'indi",
  expr="F(1, 6) + F(1, 12) + F(1, 20) + F(1, 30) + F(1, 42)")
q(C, H_, 2, [0, 1, 4, 2026],
  "a = 2026: a · (a + 1) − (a − 1) · (a + 2) = (a·a + a) − (a·a + a − 2) = 2", "katta sonlar tuzilishi",
  expr="2026 * 2027 - 2025 * 2028")

assert len(Q) == 50
assert [it["level"] for it in Q] == [A] * 10 + [B] * 20 + [C] * 20
LEVELS = {A: ("A daraja", "Oson", 1, 10), B: ("B daraja", "O'rta", 11, 30), C: ("C daraja", "Murakkab", 31, 50)}

# None of the five original items may appear, even with spacing changes.
ORIGINAL = ["275*41+275*31+275*28", "(24*5+15*24)*55-(8*24+24*12)*45", "36/(9-5)+4*(2+3*(5-1))-32",
            "23*25-23*22+3*7", "12+8/(4-2)", "120*100/10*100"]
assert not any(it["expr"] and it["expr"].replace(" ", "") in ORIGINAL for it in Q)
_vals = [it["correct"] for it in Q]

LET = "ABCDE"
_slots = [i % 5 for i in range(50)]
random.Random(4096).shuffle(_slots)
for _it, _s in zip(Q, _slots):
    _o = list(_it["dist"])
    _o.insert(_s, _it["correct"])
    _it["opts"], _it["key"] = _o, LET[_s]


def num(family):
    """Question numbers belonging to a family (for cross-references in the analysis)."""
    return [i for i, it in enumerate(Q, 1) if it["family"] == family]


if __name__ == "__main__":
    from collections import Counter
    import html
    for i, it in enumerate(Q, 1):
        print(i, re.sub("<[^>]+>", "|", it["eq"]), "=", re.sub("<[^>]+>", "|", it["correct"]))
    print("50 items verified;", dict(Counter(it["key"] for it in Q)))
