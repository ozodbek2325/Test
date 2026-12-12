"""Write the three HTML documents; render.js turns them into PDFs."""
import html, pathlib
from collections import Counter
from questions import Q, LEVELS, LET, fr, mx
import re

_VAR = re.compile(r'(?<![A-Za-z<>/="\'])([xyab])(?![A-Za-z"=])')


def var(s):
    """Set single-letter variables in math italic, outside of HTML tags."""
    return "".join(part if part.startswith("<") else _VAR.sub(r'<i>\1</i>', part)
                   for part in re.split(r'(<[^>]+>)', s))

HERE = pathlib.Path(__file__).parent
OUT = HERE / "html"
OUT.mkdir(exist_ok=True)
BRAND = "Iqidorlab"
TITLE = "TENGLAMANI YECHING"
SUB = "Prezident maktabiga kirish imtihonlariga tayyorgarlik"

# English version: BANK_LANG=en python3 build.py  (writes html/questions_en.html only)
import os, sys
EN = os.environ.get("BANK_LANG") == "en"
if EN:
    sys.path.insert(0, str(HERE.parent / "English"))
    import en
    Q = en.items(Q)
    LEVELS = {k: en.LEVELS[k] + v[2:] for k, v in LEVELS.items()}
    TITLE, SUB = "SOLVE THE EQUATION", en.SUB

BASE_CSS = """
* { box-sizing: border-box; }
html, body { margin: 0; padding: 0; }
body { font-family: "FreeSerif", "DejaVu Serif", serif; color: #14171c; -webkit-print-color-adjust: exact; print-color-adjust: exact; }
.sans { font-family: "Inter", "DejaVu Sans", sans-serif; }
.fr { display: inline-flex; flex-direction: column; vertical-align: middle; text-align: center; font-size: 80%; line-height: 1.08; margin: 0 2px; }
.fr span:first-child { border-bottom: 1px solid currentColor; padding: 0 2px 1px; }
.fr span:last-child { padding-top: 1px; }
:root { --ink: #1f3a5f; --muted: #5b6472; --rule: #c9d1dc; --soft: #eef2f7; }
"""

# ------------------------------------------------------------------ student booklet
STUDENT_CSS = BASE_CSS + """
@page { size: A4; margin: 0; }
.page { width: 210mm; height: 297mm; padding: 12mm 12mm 9mm; display: flex; flex-direction: column; break-after: page; overflow: hidden; position: relative; }
.page:last-child { break-after: auto; }
.mast { border-bottom: 2px solid var(--ink); padding-bottom: 3.2mm; margin-bottom: 3.5mm; }
.mast .row { display: flex; justify-content: space-between; align-items: flex-end; }
.mast h1 { font-family: "Inter", sans-serif; font-weight: 800; font-size: 23pt; letter-spacing: .04em; color: var(--ink); margin: 0; line-height: 1; }
.mast .sub { font-family: "Inter", sans-serif; font-size: 10.5pt; color: var(--muted); margin-top: 1.6mm; }
.mast .tag { font-family: "Inter", sans-serif; font-size: 8pt; color: var(--muted); text-align: right; line-height: 1.5; }
.mast .tag b { color: var(--ink); }
.fields { display: flex; gap: 6mm; margin-top: 3mm; font-family: "Inter", sans-serif; font-size: 8.5pt; color: var(--muted); }
.fields span { flex: 1; border-bottom: 1px solid var(--rule); padding-bottom: 1mm; }
.fields span.s { flex: .45; }
.run { display: flex; justify-content: space-between; font-family: "Inter", sans-serif; font-size: 8pt; color: var(--muted);
       border-bottom: 1px solid var(--rule); padding-bottom: 1.6mm; margin-bottom: 3.5mm; letter-spacing: .03em; }
.run b { color: var(--ink); font-weight: 700; letter-spacing: .06em; }
.grid { flex: 1; display: flex; gap: 0; min-height: 0; }
.col { flex: 1; display: flex; flex-direction: column; min-height: 0; }
.col:first-child { padding-right: 5mm; border-right: 1px solid var(--rule); }
.col:last-child { padding-left: 5mm; }
.band { font-family: "Inter", sans-serif; font-size: 8.4pt; font-weight: 700; letter-spacing: .05em; text-transform: uppercase;
        color: var(--ink); background: var(--soft); border-left: 3px solid var(--ink); padding: 1.3mm 2.5mm; margin: 0 0 2.2mm; }
.band span { font-weight: 500; color: var(--muted); text-transform: none; letter-spacing: 0; }
.q { flex: 1 1 auto; border-bottom: 1px dashed #d5dbe3; padding: 0 0 2mm; margin-bottom: 2.6mm; display: flex; flex-direction: column; }
.col > .q:last-child { border-bottom: none; margin-bottom: 0; }
.qh { font-size: 11.2pt; line-height: 1.36; }
.num { font-family: "Inter", sans-serif; font-weight: 700; font-size: 10pt; color: #fff; background: var(--ink);
       display: inline-block; min-width: 6.4mm; text-align: center; border-radius: 1.2mm; padding: .2mm 1mm; margin-right: 1.6mm; }
.eq { text-align: center; font-size: 13pt; margin: 2.2mm 0 2.4mm; white-space: nowrap; }
.opts { display: flex; flex-wrap: wrap; justify-content: space-between; column-gap: 2mm; row-gap: 1mm; font-size: 11pt; margin-top: 1.2mm; }
.opt { white-space: nowrap; }
.opt b { font-family: "Inter", sans-serif; font-weight: 600; font-size: 9pt; color: var(--ink); margin-right: .8mm; }
footer { display: flex; justify-content: space-between; align-items: center; margin-top: 3mm; padding-top: 1.8mm; border-top: 1px solid var(--rule);
         font-family: "Inter", sans-serif; font-size: 7.6pt; color: #8a93a0; }
footer .brand { font-weight: 700; letter-spacing: .14em; text-transform: uppercase; color: #8a9bb3; }
footer .pg { font-weight: 600; color: var(--muted); }
"""

PAGES = [(1, 6, 12), (13, 19, 25), (26, 32, 38), (39, 44, 50)]  # (first, last of left col, last)
LEVEL_START = {LEVELS[k][2]: k for k in LEVELS}


def q_block(n):
    it = Q[n - 1]
    out = ""
    if n in LEVEL_START:
        name, word, a, b = LEVELS[LEVEL_START[n]]
        out += f'<div class="band">{name} · {word} <span>({a}–{b}-savollar)</span></div>'
    eq = f'<div class="eq">{var(it["eq"])}</div>' if it["eq"] else ""
    opts = "".join(f'<span class="opt"><b>{LET[i]})</b>{o}</span>' for i, o in enumerate(it["opts"]))
    out += (f'<div class="q" id="q{n}"><div class="qh"><span class="num">{n}</span>{var(it["prompt"])}</div>'
            f'{eq}<div class="opts">{opts}</div></div>')
    return out


def footer(p):
    return (f'<footer><span class="brand">{BRAND}</span><span>{TITLE.title()} · 50 ta test</span>'
            f'<span class="pg">{p} / 4</span></footer>')


pages = []
for p, (a, m, b) in enumerate(PAGES, 1):
    if p == 1:
        top = (f'<div class="mast"><div class="row"><div><h1>{TITLE}</h1><div class="sub">{SUB}</div></div>'
               f'<div class="tag"><b>50 ta test</b> · 3 daraja<br>Har bir savolda bitta to\'g\'ri javob</div></div>'
               '<div class="fields"><span>F.I.Sh.:</span><span class="s">Sinf:</span><span class="s">Sana:</span><span class="s">Natija: &nbsp;&nbsp;&nbsp;/ 50</span></div></div>')
    else:
        top = f'<div class="run"><b>{TITLE}</b><span>{SUB}</span></div>'
    left = "".join(q_block(n) for n in range(a, m + 1))
    right = "".join(q_block(n) for n in range(m + 1, b + 1))
    pages.append(f'<section class="page">{top}<div class="grid"><div class="col">{left}</div>'
                 f'<div class="col">{right}</div></div>{footer(p)}</section>')

_page = (
    f'<!DOCTYPE html><html lang="uz"><head><meta charset="utf-8"><title>{TITLE.title()} — 50 ta savol</title>'
    f'<style>{STUDENT_CSS}</style></head><body>{"".join(pages)}</body></html>')
if EN:
    (OUT / "questions_en.html").write_text(en.html(_page), encoding="utf-8")
    raise SystemExit(0)
(OUT / "questions.html").write_text(_page, encoding="utf-8")

# ------------------------------------------------------------------ flowing documents (key, analysis)
DOC_CSS = BASE_CSS + """
@page { size: A4; margin: 15mm 15mm 16mm; }
body { font-size: 10.2pt; line-height: 1.45; }
.mast { border-bottom: 2px solid var(--ink); padding-bottom: 3mm; margin-bottom: 5mm; display: flex; justify-content: space-between; align-items: flex-end; }
.mast h1 { font-family: "Inter", sans-serif; font-weight: 800; font-size: 19pt; letter-spacing: .03em; color: var(--ink); margin: 0; }
.mast .sub { font-family: "Inter", sans-serif; font-size: 9.5pt; color: var(--muted); margin-top: 1mm; }
.mast .brand { font-family: "Inter", sans-serif; font-weight: 700; letter-spacing: .14em; font-size: 8pt; color: #8a9bb3; text-transform: uppercase; }
h2 { font-family: "Inter", sans-serif; font-size: 11.5pt; color: var(--ink); margin: 6mm 0 2.5mm; break-after: avoid; }
h3 { font-family: "Inter", sans-serif; font-size: 10pt; color: var(--ink); margin: 4mm 0 1.5mm; break-after: avoid; }
p { margin: 0 0 2.2mm; }
table { width: 100%; border-collapse: collapse; font-size: 9.2pt; }
th { font-family: "Inter", sans-serif; font-size: 8.2pt; text-align: left; color: var(--ink); background: var(--soft); padding: 1.6mm 2mm; border-bottom: 1px solid var(--rule); }
td { padding: 1.4mm 2mm; border-bottom: 1px solid #e1e6ed; vertical-align: top; }
tr { break-inside: avoid; }
.lvl { font-family: "Inter", sans-serif; font-size: 7.6pt; font-weight: 700; color: var(--ink); background: var(--soft); border-radius: 1mm; padding: .2mm 1.4mm; white-space: nowrap; }
.k { font-family: "Inter", sans-serif; font-weight: 700; color: #fff; background: var(--ink); border-radius: 1mm; padding: .2mm 1.6mm; }
.grid5 { display: grid; grid-template-columns: repeat(5, 1fr); gap: 0; border: 1px solid var(--rule); margin-bottom: 4mm; }
.grid5 div { border: .5px solid #dde3ea; padding: 1.3mm 2mm; font-size: 9.6pt; display: flex; align-items: center; gap: 2mm; }
.grid5 .n { font-family: "Inter", sans-serif; font-size: 8pt; color: var(--muted); min-width: 5mm; }
.sol-list { columns: 2; column-gap: 8mm; }
.sol { break-inside: avoid; margin-bottom: 2.4mm; font-size: 9.4pt; }
.sol .n { font-family: "Inter", sans-serif; font-weight: 700; color: var(--ink); }
.note { font-size: 8.8pt; color: var(--muted); }
.box { background: var(--soft); border-left: 3px solid var(--ink); padding: 2.5mm 3.5mm; margin: 2mm 0 3mm; break-inside: avoid; }
ul { margin: 0 0 2mm; padding-left: 5mm; } li { margin-bottom: 1mm; }
.eqs { white-space: nowrap; }
"""


def doc(title, sub, body):
    return (f'<!DOCTYPE html><html lang="uz"><head><meta charset="utf-8"><title>{title}</title><style>{DOC_CSS}</style></head><body>'
            f'<div class="mast"><div><h1>{title}</h1><div class="sub">{sub}</div></div><div class="brand">{BRAND}</div></div>{body}</body></html>')


# ---- answer key
grid = "".join(f'<div><span class="n">{n}.</span><span class="k">{it["key"]}</span> {it["correct"]}</div>'
               for n, it in enumerate(Q, 1))
sols = ""
for n, it in enumerate(Q, 1):
    eq = f' <span class="eqs">{it["eq"]}</span>.' if it["eq"] else ""
    sols += (f'<div class="sol"><span class="n">{n}.</span> <span class="k">{it["key"]}</span> '
             f'{var(html.escape(it["sol"], quote=False))}</div>')
key_body = (f'<h2>Javoblar jadvali</h2><div class="grid5">{grid}</div>'
            '<p class="note">Har bir katakda: savol raqami, to\'g\'ri variant harfi va javob qiymati. '
            'Javoblar A–E variantlari bo\'yicha teng taqsimlangan (har biri 10 tadan).</p>'
            f'<h2>Qisqa yechimlar</h2><div class="sol-list">{sols}</div>')
(OUT / "answer_key.html").write_text(doc("Javoblar kaliti", f"{TITLE.title()} · 50 ta test · {SUB}", key_body), encoding="utf-8")

# ---- design analysis
orig = """
<table><thead><tr><th style="width:24%">Mezon</th><th>1-savol: 7·(5 − x) + 2 = 5·(6 − x) + 1</th><th>2-savol (2024): (2300 − x) : 3 = 42 · 10</th></tr></thead><tbody>
<tr><td>Tekshiriladigan tushuncha</td><td>Taqsimot qonuni, o'xshash hadlarni ixchamlash, noma'lumni bir tomonga yig'ish</td><td>Teskari amallar: noma'lum bo'linuvchi ichida, ayriluvchi sifatida</td></tr>
<tr><td>Tenglama tuzilishi</td><td>a·(b − x) + c = d·(e − x) + f — noma'lum ikki tomonda, qavs ichida</td><td>(a − x) : b = c · d — o'ng tomon hisoblanadigan ifoda</td></tr>
<tr><td>Sonlar turi va murakkabligi</td><td>Bir xonali natural sonlar; javob 3</td><td>To'rt xonali natural son; javob 1040</td></tr>
<tr><td>Fikrlash qadamlari</td><td>4–5: qavs ochish → ixchamlash → ko'chirish → bo'lish</td><td>3: o'ng tomonni hisoblash → 3 ga ko'paytirish → ayiriluvchini topish</td></tr>
<tr><td>Qavs / kasr / ko'paytirish / bo'lish</td><td>Qavs bor, ko'paytirish bor, kasr yo'q</td><td>Qavs, ko'paytirish va bo'lish bor, kasr yo'q</td></tr>
<tr><td>Hisoblash yoki chuqur fikrlash</td><td>Asosan algoritmik, lekin «−x» koeffitsiyent tufayli ishora nazorati talab qilinadi</td><td>Hisoblash + teskari amal mantig'i</td></tr>
<tr><td>Bola uchun qiyin joyi</td><td>−7x va −5x ni to'g'ri ko'chirish (2x = 6, x = −3 emas); +2 va +1 ni unutish</td><td>x ayriluvchi: x = 2300 − 1260, 2300 + 1260 emas; 42·10 ni oldin hisoblash</td></tr>
<tr><td>Taxminiy qiyinlik</td><td>O'rta</td><td>Oson–o'rta</td></tr>
</tbody></table>"""

context = """
<table><thead><tr><th>«Hisoblang» savoli (kontekst uchun)</th><th>Javob</th><th>Tekshiriladigan ko'nikma</th></tr></thead><tbody>
<tr><td>275·41 + 275·31 + 275·28</td><td>27 500</td><td>Umumiy ko'paytuvchini qavsdan chiqarish (qulay usul)</td></tr>
<tr><td>(24·5 + 15·24)·55 − (8·24 + 24·12)·45</td><td>4 800</td><td>Ikki qatlamli qulay usul: 480·(55 − 45)</td></tr>
<tr><td>36 : (9 − 5) + 4·(2 + 3·(5 − 1)) − 32</td><td>33</td><td>Ichma-ich qavslar, amallar tartibi</td></tr>
<tr><td>23·25 − 23·22 + 3·7 (2024)</td><td>90</td><td>Qulay usul + qo'shimcha had</td></tr>
<tr><td>12 + 8 : (4 − 2) (2023)</td><td>16</td><td>Amallar tartibi (chalg'ituvchi: 10)</td></tr>
<tr><td>120·100 : 10·100 (2023)</td><td>120 000</td><td>Bir bosqichli amallar chapdan o'ngga (chalg'ituvchi: 120)</td></tr>
</tbody></table>
<p class="note">Birinchi rasmdagi kasrli «Hisoblang» savoli rasm sifati past bo'lgani uchun o'qilmadi va tahlilga kiritilmadi. Boshqa bo'limlar
(Rim raqamlari, kasrlar yig'indisi, o'nli kasrlar) imtihon sonlar doirasini aniqlash uchun hisobga olindi.</p>"""

blueprint = """
<div class="box"><b>Imtihon portreti.</b> Savollar 4-sinf bitiruvchisi uchun mo'ljallangan: faqat natural sonlar, oddiy va o'nli kasrlar; manfiy sonlar,
kvadrat tenglamalar, modul yo'q. Qiyinlik katta sonlardan emas, <i>tuzilishdan</i> kelib chiqadi: ishora, amallar tartibi, qavs oldidagi minus,
ayriluvchi/bo'luvchi o'rnidagi noma'lum. Har savolda 4–5 ta variant bo'lib, chalg'ituvchilar tipik xatolardan tuziladi.</div>
<ul>
<li><b>Asosiy tuzilmalar:</b> qavsli chiziqli tenglama (ikki tomonda noma'lum); teskari amallar zanjiri; o'ng tomoni ifoda bo'lgan tenglama.</li>
<li><b>Ko'nikmalar:</b> taqsimot qonuni, qulay usul, amallar tartibi, teskari amallar, kasrlar bilan amallar.</li>
<li><b>Tipik tuzoqlar:</b> «−» ishorasini yo'qotish; x : 4 · 2 ni x : 8 deb o'qish; ayriluvchini topishda qo'shish o'rniga ayirish; o'ng tomonni hisoblamay qoldirish.</li>
<li><b>Hisob / mantiq muvozanati:</b> taxminan 60% algoritmik hisob, 40% tuzilishni ko'ra bilish (qulay usul, ifodani butunligicha ko'rish).</li>
</ul>"""

fam = Counter(it["family"] for it in Q)
dist_rows = "".join(
    f'<tr><td><span class="lvl">{LEVELS[k][0]}</span> {LEVELS[k][1]}</td><td>{LEVELS[k][2]}–{LEVELS[k][3]}</td>'
    f'<td>{LEVELS[k][3] - LEVELS[k][2] + 1}</td><td>{d}</td></tr>'
    for k, d in [("A", "1–3 qadam. Bitta g'oya: o'xshash hadlar, teskari amal, amallar tartibi, aralash son. Tuzoq bitta."),
                 ("B", "3–5 qadam. Ikki tomonda noma'lum, qavs oldida minus, kasr va o'nli kasrlar, qulay usul, tenglama tuzish."),
                 ("C", "Tuzilishni ko'rish talab qilinadi: noma'lum qisqarishi, ketma-ketlik yig'indisi, parametr, umumiy ildiz, yangi amal, teleskopik kasrlar.")])

variation = """
<table><thead><tr><th style="width:30%">Asl g'oya</th><th>Yangi savollardagi o'zgarish (misollar)</th></tr></thead><tbody>
<tr><td>Ikki tomonda qavs, «−x» koeffitsiyent (7·(5 − x)…)</td><td>Qavslar soni va joyi o'zgartirildi: qavs oldida minus (14), uchta qavs (26), noma'lum qisqarib ketadi va qayta paydo bo'ladi (34), ikki tomonda bo'lish (28). Hech biri a·(b − x) + c = d·(e − x) + f shablonida emas.</td></tr>
<tr><td>Teskari amallar, o'ng tomon ifoda ((2300 − x) : 3 = 42·10)</td><td>Noma'lum turli o'rinlarda: ayriluvchi qavs (3), bo'luvchi (5, 13), ichma-ich bo'lish (8), uch qatlamli qavslar zanjiri (31), so'z bilan berilgan «son o'yladim» (30).</td></tr>
<tr><td>Qulay usul («Hisoblang» bo'limidan)</td><td>Qulay usul tenglama ichiga ko'chirildi: 37x + 63x − x (25), 60 : x + 40 : x (32), 3a + 2b = 17 ⇒ 6a + 4b + 5 (39).</td></tr>
<tr><td>Amallar tartibi (120·100 : 10·100)</td><td>Tenglamaga aylantirildi: x : 4 · 2 = 50 (10), 156 − x · 4 = 64 (4).</td></tr>
<tr><td>Rim raqamlari (P = XLV … savoli)</td><td>Tenglama Rim raqamlarida yozildi: XL·x − IX·x = CCXVII (33).</td></tr>
<tr><td>Kasrlar (½ + 2⅓ + 3¼ − ⅓)</td><td>Aralash sonli tenglamalar (9, 20–22), sonning qismlari (16, 36), qoldiqdan qism (43), teleskopik yig'indi ½ + ⅙ + 1/12 + 1/20 (50).</td></tr>
<tr><td>Yangi elementlar (kelgusi yil uchun)</td><td>Ildiz ustida amal (35), ildiz bo'yicha parametr (37), umumiy ildiz (38), ketma-ketlik yig'indilari (40, 41, 49), yangi amal kompozitsiyasi (47), ikki tenglikni qo'shish (48), vaqt birliklari + kasr (44).</td></tr>
</tbody></table>"""

qc = """
<ul>
<li>Har bir javob <b>aniq kasr arifmetikasi</b> bilan dastur orqali tekshirildi (questions.py): javob tenglamani qanoatlantiradi va
keng oraliqda (asosan [−3000; 3000], 1/12 qadam bilan) tekshirilib, <b>yagona ildiz</b> ekani tasdiqlandi.</li>
<li>Barcha ildizlar natural son yoki musbat kasr; manfiy son, ildizsiz yoki cheksiz ko'p ildizli tenglama yo'q. Faqat 49-savolda
x·(x + 1) = 110 ko'rinishi bor — natural sonlar ichida yagona yechim (x = 10) mavjudligi tekshirilgan.</li>
<li>Har savolda 5 ta variant; to'g'ri javob har bir savolda bitta va variantlar takrorlanmaydi. To'g'ri javoblar A–E bo'yicha 10 tadan taqsimlangan.</li>
<li>Asl savollar bilan solishtirildi: hech bir savol asl tuzilmani faqat sonlarni almashtirib takrorlamaydi.</li>
<li>Talabalar varianti: aniq 4 sahifa, A4, ikki ustun, sahifalarda 12 / 13 / 13 / 12 ta savol; javoblar alohida faylda.</li>
</ul>"""

fam_rows = "".join(f"<tr><td>{k}</td><td>{v}</td></tr>" for k, v in sorted(fam.items(), key=lambda t: -t[1]))
an_body = (f'<h2>1. Asl imtihon savollari tahlili — «Tenglamani yeching»</h2>{orig}'
           f'<h3>Kontekst: «Hisoblang» savollari</h3>{context}'
           f'<h2>2. Imtihon chizmasi (blueprint)</h2>{blueprint}'
           f'<h2>3. Qiyinlik taqsimoti</h2><table><thead><tr><th>Daraja</th><th>Savollar</th><th>Soni</th><th>Qiyinlik manbai</th></tr></thead><tbody>{dist_rows}</tbody></table>'
           f'<p class="note" style="margin-top:2mm">Har bir daraja ichida savollar qiyinlashib boradi. Murakkab savollarda sonlar kichik qoldirildi — qiyinlik tuzilishdan keladi.</p>'
           f'<h2>4. Yangi savollar asl savollardan qanday farq qiladi</h2>{variation}'
           f'<h2>5. Sifat nazorati</h2>{qc}')
(OUT / "analysis.html").write_text(doc("Savollar dizayni tahlili", f"{TITLE.title()} · {SUB}", an_body), encoding="utf-8")
print("html written")
