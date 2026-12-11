"""50 original 'Tenglamani yeching' items.

Each item: level, prompt, equation (HTML), correct option, 4 distractors, brief solution, and a
`check` that verifies the answer with exact arithmetic. Running this module asserts every check
and also confirms that each equation has exactly one solution among candidate values.
"""
from fractions import Fraction as F


def fr(a, b):
    return f'<span class="fr"><span>{a}</span><span>{b}</span></span>'


def mx(w, a, b):
    return f'{w}{fr(a, b)}'


Q = []


def q(level, prompt, eq, correct, dist, sol, check, family):
    assert check(), (len(Q) + 1, eq)
    assert len(dist) == 4 and correct not in dist and len(set(dist)) == 4, (len(Q) + 1, eq)
    Q.append(dict(level=level, prompt=prompt, eq=eq, correct=correct, dist=dist,
                  sol=sol, family=family))


def unique_root(f, root, lo=-3000, hi=3000, den=12):
    """f(x) is True exactly at x == root among all multiples of 1/den in [lo, hi]."""
    roots = [F(k, den) for k in range(lo * den, hi * den + 1) if f(F(k, den))]
    return roots == [F(root)]


TY = "Tenglamani yeching:"
E, M, H = "A", "B", "C"  # A — oson, B — o'rta, C — murakkab

# ============================ A. OSON (1–10) ==============================
q(E, TY, "x + x + x + 18 = 81", "21", ["27", "63", "33", "26"],
  "3x = 63 ⇒ x = 21",
  lambda: unique_root(lambda x: x + x + x + 18 == 81, 21), "noma'lum bir necha marta")
q(E, TY, "x · 25 · 4 = 3700", "37", ["370", "148", "925", "74"],
  "25·4 = 100 ⇒ 100x = 3700 ⇒ x = 37",
  lambda: unique_root(lambda x: x * 25 * 4 == 3700, 37), "qulay usul")
q(E, TY, "1000 − (x + 375) = 250", "375", ["1125", "750", "625", "875"],
  "x + 375 = 750 ⇒ x = 375",
  lambda: unique_root(lambda x: 1000 - (x + 375) == 250, 375), "ayriluvchi qavs")
q(E, TY, "156 − x · 4 = 64", "23", ["140", "55", "92", "22"],
  "Avval ko'paytirish: 4x = 156 − 64 = 92 ⇒ x = 23",
  lambda: unique_root(lambda x: 156 - x * 4 == 64, 23), "amallar tartibi")
q(E, TY, "720 : x + 15 = 63", "15", ["48", "12", "10", "16"],
  "720 : x = 48 ⇒ x = 720 : 48 = 15",
  lambda: unique_root(lambda x: x != 0 and F(720) / x + 15 == 63, 15), "bo'luvchi noma'lum")
q(E, TY, "8 · x − 3 · x + x = 102", "17", ["34", "12", "51", "18"],
  "8x − 3x + x = 6x = 102 ⇒ x = 17",
  lambda: unique_root(lambda x: 8 * x - 3 * x + x == 102, 17), "o'xshash hadlar")
q(E, TY, "(x + 28) · 6 = 400 − 40", "32", ["60", "88", "38", "28"],
  "x + 28 = 360 : 6 = 60 ⇒ x = 32",
  lambda: unique_root(lambda x: (x + 28) * 6 == 400 - 40, 32), "teskari amal")
q(E, TY, "96 : (x : 2) = 12", "16", ["4", "8", "24", "192"],
  "x : 2 = 96 : 12 = 8 ⇒ x = 16",
  lambda: unique_root(lambda x: x != 0 and F(96) / (x / 2) == 12, 16), "ichma-ich bo'lish")
q(E, TY, f"x + {mx(2,3,5)} = {mx(6,1,5)}", mx(3, 3, 5),
  [mx(4, 3, 5), mx(8, 4, 5), mx(3, 2, 5), mx(4, 2, 5)],
  "x = 6⅕ − 2⅗ = 31/5 − 13/5 = 18/5 = 3⅗",
  lambda: unique_root(lambda x: x + F(13, 5) == F(31, 5), F(18, 5), den=10), "aralash son")
q(E, TY, "x : 4 · 2 = 50", "100", ["400", "25", "200", "50"],
  "Chapdan o'ngga: (x : 4)·2 = 50 ⇒ x : 4 = 25 ⇒ x = 100  (x : 8 = 50 deb o'ylash — xato)",
  lambda: unique_root(lambda x: x / 4 * 2 == 50, 100), "amallar tartibi")

# ============================ B. O'RTA (11–30) ============================
q(M, TY, "5 · (x − 12) + 7 = 72", "25", ["13", "27", "23", "15"],
  "5(x − 12) = 65 ⇒ x − 12 = 13 ⇒ x = 25",
  lambda: unique_root(lambda x: 5 * (x - 12) + 7 == 72, 25), "qavs, teskari amal")
q(M, TY, "4 · x + 3 · (x + 6) = 81", "9", ["11", "7", "21", "63"],
  "4x + 3x + 18 = 81 ⇒ 7x = 63 ⇒ x = 9",
  lambda: unique_root(lambda x: 4 * x + 3 * (x + 6) == 81, 9), "taqsimot qonuni")
q(M, TY, "840 : (x + 2 · x) = 7", "40", ["120", "60", "80", "280"],
  "3x = 840 : 7 = 120 ⇒ x = 40",
  lambda: unique_root(lambda x: x != 0 and F(840) / (x + 2 * x) == 7, 40), "bo'luvchida noma'lum")
q(M, TY, "9 · x − (2 · x + 15) = 55", "10", ["70", "8", "12", "6"],
  "9x − 2x − 15 = 55 ⇒ 7x = 70 ⇒ x = 10  (qavs oldidagi «−» ishorasi!)",
  lambda: unique_root(lambda x: 9 * x - (2 * x + 15) == 55, 10), "qavs oldida minus")
q(M, TY, "x : 3 + x : 6 = 18", "36", ["12", "54", "108", "27"],
  "x/3 + x/6 = x/2 ⇒ x/2 = 18 ⇒ x = 36",
  lambda: unique_root(lambda x: x / 3 + x / 6 == 18, 36), "kasr qismlar")
q(M, TY, f"x − {fr('x',4)} = 36", "48", ["27", "9", "45", "144"],
  "¾·x = 36 ⇒ x = 48",
  lambda: unique_root(lambda x: x - x / 4 == 36, 48), "sonning qismi")
q(M, TY, "(x − 4) · 8 = (x + 2) · 2 + 36", "12", ["10", "6", "14", "8"],
  "8x − 32 = 2x + 40 ⇒ 6x = 72 ⇒ x = 12",
  lambda: unique_root(lambda x: (x - 4) * 8 == (x + 2) * 2 + 36, 12), "ikki tomonda noma'lum")
q(M, TY, "2 · (x + 15) = 3 · (x − 5)", "45", ["15", "9", "30", "25"],
  "2x + 30 = 3x − 15 ⇒ x = 45",
  lambda: unique_root(lambda x: 2 * (x + 15) == 3 * (x - 5), 45), "ikki tomonda qavs")
q(M, TY, "3,6 + 0,4 · x = 1,2 · x − 2", "7", ["2", "4,5", "0,7", "70"],
  "3,6 + 2 = 1,2x − 0,4x ⇒ 5,6 = 0,8x ⇒ x = 7",
  lambda: unique_root(lambda x: F(18, 5) + F(2, 5) * x == F(6, 5) * x - 2, 7, den=10), "o'nli kasr")
q(M, TY, f"(x + {fr(1,2)}) · 4 = {mx(3,1,3)} · 6", mx(4, 1, 2),
  ["5", mx(5, 1, 2), "4", mx(2, 1, 2)],
  "3⅓·6 = 20 ⇒ x + ½ = 5 ⇒ x = 4½",
  lambda: unique_root(lambda x: (x + F(1, 2)) * 4 == F(10, 3) * 6, F(9, 2)), "aralash son")
q(M, TY, f"{mx(2,1,4)} · x − {mx(1,1,2)} = {fr(3,4)}", "1",
  [fr(1, 3), "2", fr(3, 4), mx(1, 1, 2)],
  "2¼·x = ¾ + 1½ = 2¼ ⇒ x = 1",
  lambda: unique_root(lambda x: F(9, 4) * x - F(3, 2) == F(3, 4), 1), "aralash son")
q(M, TY, f"(x − {mx(2,1,3)}) · 3 = 5", "4", [mx(2, 2, 3), mx(7, 1, 3), mx(3, 2, 3), "1"],
  "x − 2⅓ = 5/3 ⇒ x = 5/3 + 7/3 = 12/3 = 4",
  lambda: unique_root(lambda x: (x - F(7, 3)) * 3 == 5, 4), "aralash son")
q(M, TY, f"{fr('x + 3',8)} = {fr(15,24)}", "2", ["5", "8", "12", "3"],
  "15/24 = 5/8 ⇒ x + 3 = 5 ⇒ x = 2",
  lambda: unique_root(lambda x: (x + 3) / 8 == F(15, 24), 2), "kasrlar tengligi")
q(M, TY, "(75 · x − 25 · x) : 10 = 125", "25", ["250", "125", "50", "20"],
  "50x : 10 = 5x = 125 ⇒ x = 25",
  lambda: unique_root(lambda x: (75 * x - 25 * x) / 10 == 125, 25), "qulay usul")
q(M, TY, "37 · x + 63 · x − x = 1980", "20", ["198", "22", "18", "19"],
  "(37 + 63 − 1)·x = 99x = 1980 ⇒ x = 20",
  lambda: unique_root(lambda x: 37 * x + 63 * x - x == 1980, 20), "qulay usul")
q(M, TY, "3 · (x − 1) − 2 · (x − 3) = 2 · (x − 4)", "11", ["5", "1", "7", "13"],
  "3x − 3 − 2x + 6 = 2x − 8 ⇒ x + 3 = 2x − 8 ⇒ x = 11",
  lambda: unique_root(lambda x: 3 * (x - 1) - 2 * (x - 3) == 2 * (x - 4), 11), "uchta qavs")
q(M, TY, "500 − 4 · (x + 2 · x) = 140", "30", ["10", "120", "40", "53"],
  "4·3x = 360 ⇒ 12x = 360 ⇒ x = 30",
  lambda: unique_root(lambda x: 500 - 4 * (x + 2 * x) == 140, 30), "ayriluvchi ifoda")
q(M, TY, "(3 · x + 5) : 4 = (x + 13) : 2", "21", ["7", "8", "31", "11"],
  "Ikkala tomonni 4 ga ko'paytiramiz: 3x + 5 = 2(x + 13) = 2x + 26 ⇒ x = 21",
  lambda: unique_root(lambda x: (3 * x + 5) / 4 == (x + 13) / 2, 21), "ikki tomonda bo'lish")
q(M, "To'rtta ketma-ket natural sonning yig'indisi 2026 ga teng. Ulardan eng kichigini toping.",
  "", "505", ["506", "504", "507", "501"],
  "x + (x+1) + (x+2) + (x+3) = 2026 ⇒ 4x + 6 = 2026 ⇒ x = 505",
  lambda: unique_root(lambda x: 4 * x + 6 == 2026, 505), "ketma-ket sonlar")
q(M, "Bir son o'ylandi. Uni 3 ga ko'paytirib, natijadan 14 ni ayirishdi va hosil bo'lgan sonni 5 ga bo'lishdi. Natijada 11 chiqdi. Qanday son o'ylangan?",
  "", "23", ["13", "69", "27", "41"],
  "(3x − 14) : 5 = 11 ⇒ 3x − 14 = 55 ⇒ 3x = 69 ⇒ x = 23",
  lambda: unique_root(lambda x: (3 * x - 14) / 5 == 11, 23), "tenglama tuzish")

# ============================ C. MURAKKAB (31–50) =========================
q(H, TY, "((x : 2 − 5) · 4 + 12) : 8 = 9", "40", ["20", "30", "50", "24"],
  "(…)·4 + 12 = 72 ⇒ (x : 2 − 5)·4 = 60 ⇒ x : 2 − 5 = 15 ⇒ x : 2 = 20 ⇒ x = 40",
  lambda: unique_root(lambda x: ((x / 2 - 5) * 4 + 12) / 8 == 9, 40), "ko'p qatlamli")
q(H, TY, "60 : x + 40 : x = 25", "4", ["5", "20", "100", "2"],
  "60 : x + 40 : x = 100 : x ⇒ 100 : x = 25 ⇒ x = 4",
  lambda: unique_root(lambda x: x != 0 and F(60) / x + F(40) / x == 25, 4), "bo'lishda qulay usul")
q(H, "Tenglamani yeching (javobni arab raqamlarida yozing):", "XL · x − IX · x = CCXVII", "7",
  ["31", "9", "5", "8"],
  "XL = 40, IX = 9, CCXVII = 217 ⇒ 31x = 217 ⇒ x = 7",
  lambda: unique_root(lambda x: 40 * x - 9 * x == 217, 7), "Rim raqamlari")
q(H, TY, "36 · x − 36 · (x − 5) = 12 · x", "15", ["5", "3", "30", "180"],
  "Chap tomon: 36x − 36x + 180 = 180 ⇒ 12x = 180 ⇒ x = 15",
  lambda: unique_root(lambda x: 36 * x - 36 * (x - 5) == 12 * x, 15), "noma'lum qisqarib ketadi")
q(H, "Tenglama ildizining raqamlari yig'indisini toping:", "x : 25 − 48 = 2026 − 1999", "21",
  ["18", "3", "12", "24"],
  "x : 25 = 27 + 48 = 75 ⇒ x = 1875 ⇒ 1 + 8 + 7 + 5 = 21",
  lambda: unique_root(lambda x: x / 25 - 48 == 2026 - 1999, 1875), "ildiz ustida amal")
q(H, TY, f"x − {fr('x',2)} − {fr('x',3)} = 12", "72", ["12", "36", "60", "2"],
  "x·(1 − ½ − ⅓) = x/6 ⇒ x/6 = 12 ⇒ x = 72",
  lambda: unique_root(lambda x: x - x / 2 - x / 3 == 12, 72), "sonning qismlari")
q(H, "x = 6 soni quyidagi tenglamaning ildizi bo'lsa, a ni toping:", "4 · (x + a) − 3 · a = 2 · x + 25", "13",
  ["5", "7", "37", "6"],
  "x = 6: 4(6 + a) − 3a = 37 ⇒ 24 + a = 37 ⇒ a = 13",
  lambda: 4 * (6 + 13) - 3 * 13 == 2 * 6 + 25 and unique_root(lambda a: 4 * (6 + a) - 3 * a == 37, 13), "ildiz berilgan")
q(H, "2 · (x + 9) = 5 · x − 3 va a · x − 20 = 50 tenglamalar bir xil ildizga ega. a ni toping.", "", "10",
  ["7", "50", "3", "70"],
  "2x + 18 = 5x − 3 ⇒ 3x = 21 ⇒ x = 7;  7a − 20 = 50 ⇒ 7a = 70 ⇒ a = 10",
  lambda: unique_root(lambda x: 2 * (x + 9) == 5 * x - 3, 7) and unique_root(lambda a: a * 7 - 20 == 50, 10), "umumiy ildiz")
q(H, "Agar 3 · a + 2 · b = 17 bo'lsa, 6 · a + 4 · b + 5 ifodaning qiymatini toping.", "", "39",
  ["34", "17", "22", "44"],
  "6a + 4b = 2·(3a + 2b) = 34 ⇒ 34 + 5 = 39  (a va b ni alohida topish shart emas)",
  lambda: all(6 * a + 4 * b + 5 == 39 for a in range(6) for b in range(9) if 3 * a + 2 * b == 17), "teng kuchli ifoda")
q(H, TY, "x + 2 · x + 3 · x + … + 10 · x = 1100", "20", ["110", "10", "100", "55"],
  "(1 + 2 + … + 10)·x = 55x = 1100 ⇒ x = 20",
  lambda: unique_root(lambda x: sum(k * x for k in range(1, 11)) == 1100, 20), "sonlar ketma-ketligi")
q(H, TY, "(x − 1) + (x − 3) + (x − 5) + … + (x − 19) = 150", "25", ["15", "20", "30", "35"],
  "10 ta qo'shiluvchi: 10x − (1 + 3 + … + 19) = 10x − 100 = 150 ⇒ x = 25",
  lambda: unique_root(lambda x: sum(x - k for k in range(1, 20, 2)) == 150, 25), "sonlar ketma-ketligi")
q(H, "Beshta ketma-ket juft sonning yig'indisi 2030 ga teng. Ulardan eng kichigini toping.", "", "402",
  ["406", "410", "398", "404"],
  "x + (x+2) + (x+4) + (x+6) + (x+8) = 5x + 20 = 2030 ⇒ x = 402",
  lambda: unique_root(lambda x: 5 * x + 20 == 2030, 402) and 402 % 2 == 0, "ketma-ket juft sonlar")
q(H, "Kitobning birinchi kuni " + fr(1, 3) + " qismi, ikkinchi kuni qolgan qismining " + fr(1, 4) +
  " qismi o'qildi. Shundan so'ng 90 bet o'qilmay qoldi. Kitob necha betdan iborat?", "", "180",
  ["270", "135", "360", "120"],
  "Qoldiq: x·⅔·¾ = x/2 = 90 ⇒ x = 180",
  lambda: unique_root(lambda x: x * F(2, 3) * F(3, 4) == 90, 180), "qoldiqdan qism")
q(H, "Tenglamani yeching (x — minutlarda):", f"x min + 1 soat 35 min = 3 soatning {fr(5,6)} qismi", "55",
  ["65", "25", "125", "85"],
  "3 soat·5/6 = 150 min;  1 soat 35 min = 95 min ⇒ x = 150 − 95 = 55",
  lambda: unique_root(lambda x: x + 95 == 180 * F(5, 6), 55), "vaqt birliklari")
q(H, "5 ta qalam va 3 ta daftar birgalikda 23&nbsp;800 so'm turadi. Bitta daftar 2 ta qalamdan 600 so'm qimmat. Bitta qalam necha so'm?",
  "", "2 000", ["2 600", "4 600", "1 800", "2 200"],
  "Daftar = 2x + 600 ⇒ 5x + 3(2x + 600) = 23 800 ⇒ 11x = 22 000 ⇒ x = 2 000",
  lambda: unique_root(lambda x: 5 * x + 3 * (2 * x + 600) == 23800, 2000, lo=0, hi=5000, den=1), "tenglama tuzish")
q(H, "Hozir ona qizidan 3 marta katta, 12 yil oldin esa 7 marta katta bo'lgan. Qiz hozir necha yoshda?",
  "", "18", ["54", "12", "6", "24"],
  "3x − 12 = 7(x − 12) ⇒ 3x − 12 = 7x − 84 ⇒ 4x = 72 ⇒ x = 18",
  lambda: unique_root(lambda x: 3 * x - 12 == 7 * (x - 12), 18), "yoshga doir")
q(H, "a ∘ b = a · b − a − b amali berilgan. Tenglamani yeching:", "(x ∘ 3) ∘ 4 = 53", "11",
  ["8", "13", "7", "9"],
  "x ∘ 3 = 3x − x − 3 = 2x − 3;  (2x − 3) ∘ 4 = 3(2x − 3) − 4 = 6x − 13 = 53 ⇒ x = 11",
  lambda: unique_root(lambda x: (lambda u: u * 4 - u - 4)(x * 3 - x - 3) == 53, 11), "yangi amal")
q(H, "x va y — natural sonlar, 2 · x + y = 23 va x + 2 · y = 25. x + y ni toping.", "", "16",
  ["48", "7", "9", "23"],
  "Tengliklarni qo'shamiz: 3x + 3y = 48 ⇒ x + y = 16  (x = 7, y = 9)",
  lambda: [(x, y) for x in range(1, 30) for y in range(1, 30) if 2 * x + y == 23 and x + 2 * y == 25] == [(7, 9)], "ikki tenglik")
q(H, "Tenglikdan x natural sonni toping:", "2 + 4 + 6 + … + 2 · x = 110", "10",
  ["11", "55", "5", "20"],
  "2(1 + 2 + … + x) = x·(x + 1) = 110 = 10·11 ⇒ x = 10",
  lambda: [x for x in range(1, 200) if sum(range(2, 2 * x + 1, 2)) == 110] == [10], "yig'indi formulasi")
q(H, TY, f"x · ({fr(1,2)} + {fr(1,6)} + {fr(1,12)} + {fr(1,20)}) = 24", "30",
  ["24", "20", "36", "60"],
  "½ + ⅙ + 1/12 + 1/20 = (1 − ½) + (½ − ⅓) + (⅓ − ¼) + (¼ − ⅕) = ⅘ ⇒ ⅘x = 24 ⇒ x = 30",
  lambda: unique_root(lambda x: x * (F(1, 2) + F(1, 6) + F(1, 12) + F(1, 20)) == 24, 30), "kasrlar yig'indisi")

assert len(Q) == 50
assert [it["level"] for it in Q] == [E] * 10 + [M] * 20 + [H] * 20
LEVELS = {E: ("A daraja", "Oson", 1, 10), M: ("B daraja", "O'rta", 11, 30), H: ("C daraja", "Murakkab", 31, 50)}

# Spread correct answers evenly over A–E (10 each), fixed seed for reproducibility.
import random
LET = "ABCDE"
_slots = [i % 5 for i in range(50)]
random.Random(2027).shuffle(_slots)
for _it, _s in zip(Q, _slots):
    _o = list(_it["dist"])
    _o.insert(_s, _it["correct"])
    _it["opts"], _it["key"] = _o, LET[_s]

if __name__ == "__main__":
    from collections import Counter
    print("50 items verified;", dict(Counter(it["key"] for it in Q)))
