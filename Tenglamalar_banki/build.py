"""Build the 50-question 'Tenglamani yeching' bank as HTML (rendered to PDF by render.js).

Every answer is checked with exact Fraction arithmetic before the HTML is written.
"""
from fractions import Fraction as F
import random, html, pathlib

HERE = pathlib.Path(__file__).parent


def fr(a, b):
    return f'<span class="fr"><span>{a}</span><span>{b}</span></span>'


def mx(w, a, b):
    return f'{w}{fr(a, b)}'


# ---------------------------------------------------------------- questions
# (prompt, equation_html, correct, [4 distractors], short_solution, check)
# check(): returns True when `correct` really solves the task.
Q = []


def q(prompt, eq, correct, dist, sol, check, new=False):
    assert check(), eq
    assert len(dist) == 4 and correct not in dist and len(set(dist)) == 4, eq
    Q.append(dict(prompt=prompt, eq=eq, correct=correct, dist=dist, sol=sol, new=new))


TY = "Tenglamani yeching:"

# I. Qavsli, ikki tomonli tenglamalar ------------------------------------
q(TY, "6·(7 − x) + 5 = 4·(8 − x) + 3", "6", ["4", "8", "12", "3"],
  "47 − 6x = 35 − 4x ⇒ 2x = 12 ⇒ x = 6",
  lambda: (x := 6) and 6*(7-x)+5 == 4*(8-x)+3)
q(TY, "9·(x − 4) − 7 = 5·(x + 3) + 2", "15", ["13", "17", "60", "11"],
  "9x − 43 = 5x + 17 ⇒ 4x = 60 ⇒ x = 15",
  lambda: (x := 15) and 9*(x-4)-7 == 5*(x+3)+2)
q(TY, "8·(12 − x) + 3·x = 2·(x + 20) + 7", "7", ["9", "5", "49", "8"],
  "96 − 5x = 2x + 47 ⇒ 7x = 49 ⇒ x = 7",
  lambda: (x := 7) and 8*(12-x)+3*x == 2*(x+20)+7)
q(TY, "3·(2·x + 5) − 4·(x − 1) = 37", "9", ["7", "11", "18", "5"],
  "6x + 15 − 4x + 4 = 37 ⇒ 2x = 18 ⇒ x = 9",
  lambda: (x := 9) and 3*(2*x+5)-4*(x-1) == 37)
q(TY, "5·(9 − x) + 3·(x + 7) = 50", "8", ["6", "33", "4", "16"],
  "66 − 2x = 50 ⇒ 2x = 16 ⇒ x = 8",
  lambda: (x := 8) and 5*(9-x)+3*(x+7) == 50)
q(TY, "11·(x − 3) = 7·(x + 5) − 4·(x − 1)", "9", ["8", "11", "12", "7"],
  "11x − 33 = 3x + 39 ⇒ 8x = 72 ⇒ x = 9  (−4·(−1) = +4 ga e'tibor!)",
  lambda: (x := 9) and 11*(x-3) == 7*(x+5)-4*(x-1))
q(TY, "4·(25 − 2·x) + 6 = 3·(20 − x) + 11", "7", ["9", "5", "35", "13"],
  "106 − 8x = 71 − 3x ⇒ 5x = 35 ⇒ x = 7",
  lambda: (x := 7) and 4*(25-2*x)+6 == 3*(20-x)+11)
q(TY, "12·(x + 1) − 5·(2·x − 3) = 47", "10", ["4", "20", "8", "7"],
  "12x + 12 − 10x + 15 = 47 ⇒ 2x = 20 ⇒ x = 10",
  lambda: (x := 10) and 12*(x+1)-5*(2*x-3) == 47)
q(TY, "2·(3·(x − 1) + 4) = 5·x + 9", "7", ["5", "9", "1", "3"],
  "2·(3x + 1) = 6x + 2 = 5x + 9 ⇒ x = 7",
  lambda: (x := 7) and 2*(3*(x-1)+4) == 5*x+9, new=True)
q(TY, "100 − 3·(x + 2·(x − 5)) = 31", "11", ["9", "13", "7", "23"],
  "x + 2(x − 5) = 3x − 10;  3(3x − 10) = 69 ⇒ 3x − 10 = 23 ⇒ x = 11",
  lambda: (x := 11) and 100-3*(x+2*(x-5)) == 31, new=True)

# II. Ko'p xonali sonlar, bo'lish, qulay usul ---------------------------
q(TY, "(4500 − x) : 6 = 35 · 20", "300", ["8700", "200", "1200", "3000"],
  "4500 − x = 700·6 = 4200 ⇒ x = 300",
  lambda: (x := 300) and F(4500-x, 6) == 35*20)
q(TY, "(x + 1250) : 25 = 18 · 9", "2800", ["4050", "5300", "2700", "2900"],
  "x + 1250 = 162·25 = 4050 ⇒ x = 2800",
  lambda: (x := 2800) and F(x+1250, 25) == 18*9)
q(TY, "7200 : (x − 40) = 48 · 5", "70", ["30", "10", "110", "60"],
  "7200 : (x − 40) = 240 ⇒ x − 40 = 30 ⇒ x = 70",
  lambda: (x := 70) and F(7200, x-40) == 48*5)
q(TY, "(3·x − 150) : 15 = 2400 : 48", "300", ["200", "250", "350", "150"],
  "2400 : 48 = 50 ⇒ 3x − 150 = 750 ⇒ 3x = 900 ⇒ x = 300",
  lambda: (x := 300) and F(3*x-150, 15) == F(2400, 48))
q(TY, "9600 : (x : 4) = 16 · 15", "160", ["40", "10", "640", "120"],
  "x : 4 = 9600 : 240 = 40 ⇒ x = 160",
  lambda: (x := 160) and F(9600, F(x, 4)) == 16*15)
q(TY, "(x : 8 + 125) · 4 = 1300", "1600", ["200", "2600", "800", "1200"],
  "x : 8 + 125 = 325 ⇒ x : 8 = 200 ⇒ x = 1600",
  lambda: (x := 1600) and (F(x, 8)+125)*4 == 1300)
q(TY, "5040 : (130 − x) = 7 · 8", "40", ["90", "220", "50", "30"],
  "130 − x = 5040 : 56 = 90 ⇒ x = 40",
  lambda: (x := 40) and F(5040, 130-x) == 7*8)
q(TY, "(x − 375) : 25 + 48 = 6 · 17", "1725", ["1350", "1500", "1975", "2125"],
  "(x − 375) : 25 = 102 − 48 = 54 ⇒ x − 375 = 1350 ⇒ x = 1725",
  lambda: (x := 1725) and F(x-375, 25)+48 == 6*17)
q("Qulay usul bilan yeching:", "25·x − 25·36 + 25·11 = 2500", "125", ["100", "75", "150", "136"],
  "25·(x − 36 + 11) = 2500 ⇒ x − 25 = 100 ⇒ x = 125",
  lambda: (x := 125) and 25*x-25*36+25*11 == 2500, new=True)
q("Qulay usul bilan yeching:", "48·x + 52·x = 37·240 + 63·240", "240", ["100", "120", "200", "480"],
  "100·x = 100·240 ⇒ x = 240",
  lambda: (x := 240) and 48*x+52*x == 37*240+63*240, new=True)

# III. Kasr va o'nli kasrli tenglamalar ---------------------------------
q(TY, f"x − {mx(2,1,3)} = {mx(1,1,2)} + {fr(3,4)}", mx(4, 7, 12),
  [mx(3, 1, 12), mx(4, 5, 12), mx(2, 7, 12), mx(5, 1, 12)],
  "x = 2⅓ + 1½ + ¾ = 28/12 + 18/12 + 9/12 = 55/12 = 4 7/12",
  lambda: (x := F(55, 12)) and x - F(7, 3) == F(3, 2)+F(3, 4))
q(TY, f"{fr(3,4)} · x = {mx(2,1,4)} + {mx(1,1,2)}", "5",
  [mx(2, 13, 16), "4", "3", "6"],
  "¾·x = 15/4 ⇒ x = 15/4 · 4/3 = 5",
  lambda: (x := 5) and F(3, 4)*x == F(9, 4)+F(3, 2))
q(TY, f"(x + {fr(1,2)}) : {fr(2,3)} = {mx(2,1,4)}", "1",
  ["2", mx(1, 1, 2), mx(1, 1, 4), mx(2, 7, 8)],
  "x + ½ = 9/4 · 2/3 = 3/2 ⇒ x = 1",
  lambda: (x := 1) and (x+F(1, 2))/F(2, 3) == F(9, 4))
q(TY, f"{mx(2,1,2)} − {fr('x',4)} = {mx(1,3,4)}", "3", ["1", "4", fr(3, 4), "17"],
  "x/4 = 2½ − 1¾ = ¾ ⇒ x = 3",
  lambda: (x := 3) and F(5, 2)-F(x, 4) == F(7, 4))
q(TY, "0,6·x + 1,8 = 0,9·x − 0,3", "7", ["5", "6", "3,5", "21"],
  "1,8 + 0,3 = 0,9x − 0,6x ⇒ 2,1 = 0,3x ⇒ x = 7",
  lambda: (x := 7) and F(6, 10)*x+F(18, 10) == F(9, 10)*x-F(3, 10))
q(TY, "3,5·(x − 2) = 2,5·x + 1", "8", ["6", "1", "4", "9"],
  "3,5x − 7 = 2,5x + 1 ⇒ x = 8",
  lambda: (x := 8) and F(7, 2)*(x-2) == F(5, 2)*x+1)
q(TY, "x : 0,25 − 1,5 = 10,5", "3", ["48", "0,75", "2,25", "12"],
  "x : 0,25 = 12 ⇒ x = 12 · 0,25 = 3",
  lambda: (x := 3) and x/F(1, 4)-F(3, 2) == F(21, 2))
q(TY, f"{fr(2,3)}·(x − 6) = {fr(1,2)}·(x + 2)", "30", ["18", "6", "12", "24"],
  "Ikkala tomonni 6 ga ko'paytiramiz: 4(x − 6) = 3(x + 2) ⇒ 4x − 24 = 3x + 6 ⇒ x = 30",
  lambda: (x := 30) and F(2, 3)*(x-6) == F(1, 2)*(x+2))
q(TY, f"{fr('2·x + 1',5)} = {fr('x + 5',3)}", "22", ["28", "20", "11", "4"],
  "3(2x + 1) = 5(x + 5) ⇒ 6x + 3 = 5x + 25 ⇒ x = 22",
  lambda: (x := 22) and F(2*x+1, 5) == F(x+5, 3))
q(TY, f"{fr('x',2)} + {fr('x',3)} + {fr('x',6)} = 14", "14", ["7", "12", "28", "21"],
  "½ + ⅓ + ⅙ = 1 ⇒ x = 14",
  lambda: (x := 14) and F(x, 2)+F(x, 3)+F(x, 6) == 14, new=True)

# IV. Nostandart (yangi turdagi) tenglamalar -----------------------------
q("Tenglamani yeching (javobni arab raqamlarida yozing):", "XIV · (x − IX) = CXL", "19",
  ["10", "9", "29", "24"],
  "14·(x − 9) = 140 ⇒ x − 9 = 10 ⇒ x = 19",
  lambda: (x := 19) and 14*(x-9) == 140, new=True)
q("a ⊕ b = 3·a − 2·b amali berilgan. Tenglamani yeching:", "x ⊕ 6 = 27", "13",
  ["5", "11", "7", "15"],
  "3x − 12 = 27 ⇒ 3x = 39 ⇒ x = 13",
  lambda: (x := 13) and 3*x-2*6 == 27, new=True)
q("a ∗ b = a·b + a + b amali berilgan. Tenglamani yeching:", "4 ∗ x = 39", "7",
  ["5", "8", "9", "35"],
  "4x + 4 + x = 39 ⇒ 5x = 35 ⇒ x = 7",
  lambda: (x := 7) and 4*x+4+x == 39, new=True)
OPTS_ROOTS = ["ildizi yo'q", "1 ta", "2 ta", "7 ta", "cheksiz ko'p"]
q("Tenglama nechta ildizga ega?", "7·(x + 3) = 7·x + 21", "cheksiz ko'p",
  ["ildizi yo'q", "1 ta", "2 ta", "7 ta"],
  "7x + 21 = 7x + 21 — har qanday x uchun to'g'ri ⇒ cheksiz ko'p ildiz",
  lambda: all(7*(x+3) == 7*x+21 for x in range(50)), new=True)
q("Tenglama nechta ildizga ega?", "5·(x − 2) = 5·x − 8", "ildizi yo'q",
  ["1 ta", "2 ta", "5 ta", "cheksiz ko'p"],
  "5x − 10 = 5x − 8 ⇒ −10 = −8 — noto'g'ri ⇒ ildizi yo'q",
  lambda: all(5*(x-2) != 5*x-8 for x in range(-50, 50)), new=True)
q("Tenglama ildizining raqamlari yig'indisini toping:", "(x − 1234) : 9 = 111 · 3", "10",
  ["17", "12", "13", "8"],
  "x − 1234 = 333·9 = 2997 ⇒ x = 4231 ⇒ 4 + 2 + 3 + 1 = 10",
  lambda: (x := 4231) and F(x-1234, 9) == 333 and sum(map(int, str(x))) == 10, new=True)
q("Tenglama ildizini toping va 2·x − 5 ifodaning qiymatini hisoblang:", "8·(x − 5) = 3·(x + 5)", "17",
  ["11", "15", "21", "6"],
  "8x − 40 = 3x + 15 ⇒ 5x = 55 ⇒ x = 11 ⇒ 2·11 − 5 = 17",
  lambda: (x := 11) and 8*(x-5) == 3*(x+5) and 2*x-5 == 17, new=True)
q("Agar 4·x − 7 = 29 bo'lsa, 12·x − 21 ifodaning qiymatini toping.", "", "87",
  ["29", "81", "95", "108"],
  "12x − 21 = 3·(4x − 7) = 3·29 = 87  (x ni topish shart emas!)",
  lambda: (x := 9) and 4*x-7 == 29 and 12*x-21 == 87, new=True)
q(TY, "((x : 3 + 12) · 5 − 40) : 6 = 15", "42", ["14", "126", "30", "18"],
  "(…)·5 − 40 = 90 ⇒ (x : 3 + 12)·5 = 130 ⇒ x : 3 + 12 = 26 ⇒ x : 3 = 14 ⇒ x = 42",
  lambda: (x := 42) and (((F(x, 3)+12)*5-40)/6) == 15)
q("a ning qanday qiymatida tenglamaning ildizi x = 8 bo'ladi?", "3·(x + a) = 2·x + 20", "4",
  ["2", "6", "12", "8"],
  "x = 8 ni qo'yamiz: 3(8 + a) = 36 ⇒ 8 + a = 12 ⇒ a = 4",
  lambda: (a := 4) and 3*(8+a) == 2*8+20, new=True)
q("5·x − 13 = 2·x + 14 va a·x + 3 = 66 tenglamalar bir xil ildizga ega. a ni toping.", "", "7",
  ["9", "4", "63", "6"],
  "3x = 27 ⇒ x = 9;  9a + 3 = 66 ⇒ 9a = 63 ⇒ a = 7",
  lambda: (x := 9) and 5*x-13 == 2*x+14 and 7*x+3 == 66, new=True)
q("Tenglama ildizlari yig'indisini toping:", "(x − 6) · (2·x − 14) = 0", "13",
  ["20", "6", "42", "7"],
  "Ko'paytma 0 ga teng ⇒ x − 6 = 0 yoki 2x − 14 = 0 ⇒ x = 6, x = 7 ⇒ 6 + 7 = 13",
  lambda: (6-6)*(2*6-14) == 0 and (7-6)*(2*7-14) == 0, new=True)
q("Tenglamaning barcha ildizlari yig'indisini toping:", "x · x = 7 · x", "7",
  ["0", "14", "2", "49"],
  "x·x − 7x = 0 ⇒ x·(x − 7) = 0 ⇒ x = 0 yoki x = 7 ⇒ 0 + 7 = 7",
  lambda: [x for x in range(-100, 100) if x*x == 7*x] == [0, 7], new=True)
q(TY, "(x − 1) + (x − 2) + (x − 3) + … + (x − 10) = 45", "10",
  ["5", "9", "45", "11"],
  "10·x − (1 + 2 + … + 10) = 45 ⇒ 10x − 55 = 45 ⇒ x = 10",
  lambda: (x := 10) and sum(x-k for k in range(1, 11)) == 45, new=True)
q("Proporsiyadan x ni toping:", f"{fr(24,'x')} = {fr(36,45)}", "30",
  ["20", "54", "32", "27"],
  "24·45 = 36·x ⇒ x = 1080 : 36 = 30",
  lambda: (x := 30) and F(24, x) == F(36, 45))

# V. Tenglama tuzib yechiladigan masalalar --------------------------------
q("Uchta ketma-ket natural sonning yig'indisi 156 ga teng. Ularning eng kattasini toping.", "",
  "53", ["51", "52", "54", "55"],
  "x + (x + 1) + (x + 2) = 156 ⇒ 3x = 153 ⇒ x = 51 ⇒ eng kattasi 53",
  lambda: (x := 51) and 3*x+3 == 156 and x+2 == 53)
q("Ota o'g'lidan 4 marta katta. 20 yildan keyin ota o'g'lidan 2 marta katta bo'ladi. O'g'il hozir necha yoshda?", "",
  "10", ["20", "8", "5", "40"],
  "4x + 20 = 2(x + 20) ⇒ 4x + 20 = 2x + 40 ⇒ x = 10",
  lambda: (x := 10) and 4*x+20 == 2*(x+20))
q("Tenglamani yeching (x — minutlarda):", "2 soat 15 min + x min = 3 soat 40 min", "85",
  ["205", "125", "25", "95"],
  "x = 220 − 135 = 85 minut (1 soat 25 min)",
  lambda: (x := 85) and 135+x == 220, new=True)
q("To'g'ri to'rtburchakning bo'yi enidan 7 sm uzun, perimetri 58 sm. Uning enini toping (sm).", "",
  "11", ["18", "14", "7", "22"],
  "2·(x + x + 7) = 58 ⇒ 2x + 7 = 29 ⇒ x = 11",
  lambda: (x := 11) and 2*(x+x+7) == 58)
q("3 ta daftar va 2 ta ruchka birgalikda 19&nbsp;000 so'm turadi. Ruchka daftardan 1&nbsp;500 so'm qimmat. Bitta daftar necha so'm?", "",
  "3 200", ["3 800", "4 700", "3 500", "2 900"],
  "3x + 2(x + 1500) = 19000 ⇒ 5x = 16000 ⇒ x = 3200",
  lambda: (x := 3200) and 3*x+2*(x+1500) == 19000)

assert len(Q) == 50, len(Q)

SECTIONS = {
    1: "I. Qavsli va ikki tomonli tenglamalar",
    11: "II. Ko'p xonali sonlar, bo'lish va qulay usul",
    21: "III. Oddiy va o'nli kasrli tenglamalar",
    31: "IV. Nostandart (yangi turdagi) tenglamalar",
    46: "V. Tenglama tuzib yechiladigan masalalar",
}

# ---------------------------------------------------------------- letters
LET = "ABCDE"
rng = random.Random(2027)
slots = [i % 5 for i in range(50)]
rng.shuffle(slots)
for item, s in zip(Q, slots):
    opts = list(item["dist"])
    opts.insert(s, item["correct"])
    item["opts"] = opts
    item["key"] = LET[s]

# ---------------------------------------------------------------- review of real exam items
REAL = [
    ("Tenglamani yeching", "7·(5 − x) + 2 = 5·(6 − x) + 1", "37 − 7x = 31 − 5x ⇒ x = 3"),
    ("Tenglamani yeching", "(2300 − x) : 3 = 42 · 10", "2300 − x = 1260 ⇒ x = 1040"),
    ("Hisoblang", "275·41 + 275·31 + 275·28", "275·100 = 27 500"),
    ("Hisoblang", "(24·5 + 15·24)·55 − (8·24 + 24·12)·45", "480·55 − 480·45 = 4 800"),
    ("Hisoblang", "36 : (9 − 5) + 4·(2 + 3·(5 − 1)) − 32", "9 + 56 − 32 = 33"),
    ("Hisoblang (2024)", "23·25 − 23·22 + 3·7", "23·3 + 21 = 90"),
    ("Hisoblang (2023)", "12 + 8 : (4 − 2)", "12 + 4 = 16"),
    ("Hisoblang (2023)", "120·100 : 10·100", "chapdan o'ngga ⇒ 120 000"),
]
assert 7*(5-3)+2 == 5*(6-3)+1 and (2300-1040)//3 == 420
assert 275*41+275*31+275*28 == 27500
assert (24*5+15*24)*55-(8*24+24*12)*45 == 4800
assert 36//(9-5)+4*(2+3*(5-1))-32 == 33
assert 23*25-23*22+3*7 == 90 and 12+8//(4-2) == 16 and 120*100//10*100 == 120000

# ---------------------------------------------------------------- HTML
def qhtml(n, it):
    star = '<span class="new">★ yangi</span>' if it["new"] else ""
    eq = f'<div class="eq">{it["eq"]}</div>' if it["eq"] else ""
    opts = "".join(f'<span class="opt"><b>{LET[i]})</b> {o}</span>' for i, o in enumerate(it["opts"]))
    return (f'<div class="q"><div class="qh"><span class="num">{n}.</span> '
            f'<span class="pr">{it["prompt"]}</span> {star}</div>{eq}<div class="opts">{opts}</div></div>')


parts = []
for n, it in enumerate(Q, 1):
    if n in SECTIONS:
        parts.append(f'<div class="sec">{SECTIONS[n]}</div>')
    parts.append(qhtml(n, it))
questions_html = "\n".join(parts)

real_rows = "".join(f"<tr><td>{h}</td><td>{e}</td><td>{s}</td></tr>" for h, e, s in REAL)

key_cells = ""
for row in range(5):
    key_cells += "<tr>" + "".join(
        f'<td><span class="kn">{row*10+c+1}</span>{Q[row*10+c]["key"]}</td>' for c in range(10)) + "</tr>"

sol_html = "".join(
    f'<div class="sol"><b>{n}.</b> <span class="kk">{it["key"]}</span> {html.escape(it["sol"])}</div>'
    for n, it in enumerate(Q, 1))

css = (HERE / "style.css").read_text()
doc = f"""<!DOCTYPE html><html lang="uz"><head><meta charset="utf-8">
<title>Tenglamani yeching — 50 ta test savoli</title><style>{css}</style></head><body>
<header>
  <div class="kicker">Prezident maktablari 1-bosqich imtihoniga tayyorlov · Matematika</div>
  <h1>TENGLAMANI YECHING — Savollar banki (50 ta test)</h1>
  <div class="meta">Har bir savolda bitta to'g'ri javob bor · ★ — yangi turdagi (kelgusi yil kutilayotgan) savollar · Javoblar va qisqa yechimlar oxirida</div>
</header>
<section class="review">
  <h2>Haqiqiy imtihon savollari tahlili («Hisoblang» va «Tenglamani yeching»)</h2>
  <table class="real"><thead><tr><th>Turi</th><th>Savol</th><th>Yechim / javob</th></tr></thead><tbody>{real_rows}</tbody></table>
  <p class="trend"><b>Kuzatuv:</b> savollar ① distributiv qonun (umumiy ko'paytuvchini qavsdan chiqarish), ② amallar tartibi,
  ③ noma'lum qavs ichida va ikki tomonda turgan tenglamalar, ④ o'ng tomoni ifoda bo'lgan bo'lish tenglamalari asosida tuzilgan.
  Har yili turi saqlanib, yangi element qo'shiladi: shuning uchun bankda ildizlar soni, yangi amal, Rim raqamlari, ildiz bo'yicha ifoda qiymati,
  parametr va tenglama tuzishga oid savollar ham berilgan.</p>
</section>
<main class="cols">
{questions_html}
</main>
<section class="answers">
  <h2>Javoblar kaliti</h2>
  <table class="key">{key_cells}</table>
  <h2>Qisqa yechimlar</h2>
  <div class="sols">{sol_html}</div>
</section>
</body></html>"""
(HERE / "tenglamalar.html").write_text(doc, encoding="utf-8")
from collections import Counter
print("ok", Counter(it["key"] for it in Q))
