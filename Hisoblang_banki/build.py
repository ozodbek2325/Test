"""Write the three HTML documents; render.js turns them into PDFs."""
import html, pathlib
from collections import Counter
from questions import Q, LEVELS, LET, fr, mx, num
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
TITLE = "HISOBLANG"
SUB = "Prezident maktabiga kirish imtihonlariga tayyorgarlik"

# English version: BANK_LANG=en python3 build.py  (writes html/questions_en.html only)
import os, sys
EN = os.environ.get("BANK_LANG") == "en"
if EN:
    sys.path.insert(0, str(HERE.parent / "English"))
    import en
    Q = en.items(Q)
    LEVELS = {k: en.LEVELS[k] + v[2:] for k, v in LEVELS.items()}
    TITLE, SUB = "CALCULATE", en.SUB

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
    return (f'<footer><span class="brand">{BRAND}</span><span>{TITLE.capitalize()} · 50 ta test</span>'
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
    f'<!DOCTYPE html><html lang="uz"><head><meta charset="utf-8"><title>{TITLE.capitalize()} — 50 ta savol</title>'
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
(OUT / "answer_key.html").write_text(doc("Javoblar kaliti", f"{TITLE.capitalize()} · 50 ta test · {SUB}", key_body), encoding="utf-8")

# ---- design analysis


def refs(*families):
    ns = sorted({n for f in families for n in num(f)})
    assert ns, families
    return ", ".join(map(str, ns))


orig = """
<table class="tight"><thead><tr><th style="width:21%">Asl savol</th><th>Tushuncha va tuzilish</th><th>Sonlar</th><th>Qadam</th>
<th>Amallar</th><th>Hisob / mantiq</th><th>Bola uchun qiyin joyi</th><th>Daraja</th></tr></thead><tbody>
<tr><td>275·41 + 275·31 + 275·28 = 27 500</td><td>Umumiy ko'paytuvchi, 41 + 31 + 28 = 100</td><td>3 va 2 xonali</td><td>2</td><td>·, +</td><td>Mantiq</td><td>Qulay usulni ko'rmay uch marta ko'paytirish va xato qilish</td><td>O'rta</td></tr>
<tr><td>(24·5 + 15·24)·55 − (8·24 + 24·12)·45 = 4 800</td><td>Ikki qatlamli qulay usul: ikkala qavs ham 24·20 = 480</td><td>2 xonali</td><td>5</td><td>qavs, ·, +, −</td><td>Chuqur mantiq</td><td>Qavslar tengligini sezmaslik; 480·55 va 480·45 ni alohida hisoblash</td><td>Murakkab</td></tr>
<tr><td>36 : (9 − 5) + 4·(2 + 3·(5 − 1)) − 32 = 33</td><td>Ichma-ich qavslar, amallar tartibi</td><td>1–2 xonali</td><td>6</td><td>to'rt amal, qavs</td><td>Hisob</td><td>2 + 3·4 ni 20 deb hisoblash; ichki qavsdan boshlamaslik</td><td>O'rta</td></tr>
<tr><td>23·25 − 23·22 + 3·7 = 90 (2024)</td><td>Ikki bosqichli: 23·3 + 3·7 = 3·(23 + 7)</td><td>2 xonali</td><td>3</td><td>·, −, +</td><td>Mantiq</td><td>Birinchi qulay usuldan keyin to'xtab qolish</td><td>O'rta</td></tr>
<tr><td>12 + 8 : (4 − 2) = 16 (2023)</td><td>Amallar tartibi</td><td>1–2 xonali</td><td>2</td><td>+, :, qavs</td><td>Hisob</td><td>(12 + 8) : 2 = 10 deb o'qish</td><td>Oson</td></tr>
<tr><td>120·100 : 10·100 = 120 000 (2023)</td><td>Bir bosqichli amallar chapdan o'ngga</td><td>3 xonali, yaxlit</td><td>3</td><td>·, :</td><td>Hisob + qoida</td><td>10·100 ni avval hisoblab 12 javobini olish</td><td>Oson–o'rta</td></tr>
</tbody></table>
<p class="note">Kontekst: «Ifodaning qiymatini toping: ½ + 2⅓ + 3¼ − ⅓» (javob 5¾) — imtihonda turli maxrajli aralash sonlar borligini ko'rsatadi.
Birinchi rasmdagi kasrli «Hisoblang» savoli rasm sifati past bo'lgani uchun o'qilmadi.</p>"""

blueprint = """
<div class="box"><b>Imtihon portreti.</b> «Hisoblang» savollari tezkor, lekin «aqlli» hisobni tekshiradi: to'g'ridan-to'g'ri hisoblash mumkin,
ammo uzoq va xatoga moyil; tuzilishni ko'rgan o'quvchi esa 2–3 qadamda yechadi. Sonlar natural, oddiy va o'nli kasrlar; manfiy sonlar yo'q.
Javob odatda «chiroyli» son (27 500, 4 800, 90) — bu ham o'quvchiga qulay usul borligini bildiruvchi ishora.</div>
<ul>
<li><b>Asosiy tuzilmalar:</b> umumiy ko'paytuvchini qavsdan chiqarish (bir va ikki qatlamli); ichma-ich qavslar; bir bosqichli amallar zanjiri.</li>
<li><b>Ko'nikmalar:</b> taqsimot qonuni, o'rin almashtirish va guruhlash, amallar tartibi, kasrlarni umumiy maxrajga keltirish.</li>
<li><b>Tipik tuzoqlar:</b> qo'shishni bo'lishdan oldin bajarish; «·» va «:» zanjirida o'ngdan boshlash; ichki qavsni o'tkazib yuborish; qulay usulni yarmida to'xtatish.</li>
<li><b>Hisob / mantiq muvozanati:</b> taxminan 50/50 — yarmi amallar tartibini aniq bajarish, yarmi ifoda tuzilishini ko'rish.</li>
</ul>"""

dist_rows = "".join(
    f'<tr><td><span class="lvl">{LEVELS[k][0]}</span> {LEVELS[k][1]}</td><td>{LEVELS[k][2]}–{LEVELS[k][3]}</td>'
    f'<td>{LEVELS[k][3] - LEVELS[k][2] + 1}</td><td>{d}</td></tr>'
    for k, d in [("A", "1–3 qadam. Bitta g'oya: amallar tartibi, chapdan o'ngga, bitta qulay usul, oddiy kasr va o'nli kasr, Rim raqamlari."),
                 ("B", "3–6 qadam. Qulay usulni bo'lish bilan birlashtirish, ichma-ich qavslar, aralash sonlar, vaqt birliklari, oddiy ketma-ketliklar."),
                 ("C", "Tuzilishni ko'rish shart: ikki yig'indi ayirmasi, 1001 ga ko'paytirish, yaqin sonlar ko'paytmasi, guruhlash, teleskopik kasrlar, yangi amal.")])

variation = f"""
<table><thead><tr><th style="width:30%">Asl g'oya</th><th>Yangi savollardagi o'zgarish (savol raqamlari)</th></tr></thead><tbody>
<tr><td>Umumiy ko'paytuvchi (275·41 + …)</td><td>Ko'paytuvchi yashiringan («56·99 + 56» — 1 ga ko'paytirilgan) ({refs("yashirin ko'paytuvchi 1")});
ayirma, bo'lish va qo'shimcha had bilan birga ({refs("umumiy ko'paytuvchi")}); o'nli kasrlar bilan ({refs("o'nli kasr + qulay usul")}).</td></tr>
<tr><td>Ikki qatlamli qulay usul ((24·5 + 15·24)·55 − …, 23·25 − 23·22 + 3·7)</td><td>Bo'linuvchi va bo'luvchida alohida qulay usul ({refs("ikki tomonlama qulay usul")});
ketma-ket ikki bosqich ({refs("ikki bosqichli qulay usul")}); to'rt hadni juftlab guruhlash ({refs("guruhlash")}).</td></tr>
<tr><td>Ichma-ich qavslar, amallar tartibi (36 : (9 − 5) + …, 12 + 8 : (4 − 2))</td><td>Qavs ichida bo'lish ({refs("qavs ichida tartib")}), uch amalli zanjir ({refs("amallar tartibi")}),
uch qatlamli qavs ({refs("ichma-ich qavslar")}), bo'luvchi qavs ichida ({refs("qavsdagi bo'luvchi")}).</td></tr>
<tr><td>Chapdan o'ngga (120·100 : 10·100)</td><td>Qisqa zanjir ({refs("chapdan o'ngga")}); ketma-ket bo'lishni bitta bo'lishga almashtirish ({refs("ketma-ket bo'lish")});
o'rin almashtirish va ko'paytuvchini ajratish ({refs("o'rin almashtirish", "ko'paytuvchini ajratish", "o'nli kasrlarni juftlash")}).</td></tr>
<tr><td>Aralash sonlar (½ + 2⅓ + 3¼ − ⅓)</td><td>Aralash sonlar ({refs("aralash son", "aralash sonlar")}), sonning qismi ({refs("sonning qismi")}),
yarimlar yig'indisi ({refs("kasrlar yig'indisi")}), teleskopik yig'indi ({refs("teleskopik yig'indi")}).</td></tr>
<tr><td>Rim raqamlari (P = XLV … savoli)</td><td>Rim raqamlarida berilgan ayirma va yig'indi ({refs("Rim raqamlari")}).</td></tr>
<tr><td>Yangi elementlar (kelgusi yil uchun)</td><td>«…» li ketma-ketliklar ({refs("ketma-ketlik yig'indisi", "juft sonlar yig'indisi", "toq sonlar yig'indisi", "«tog'» yig'indi", "o'nli kasrli ketma-ketlik")});
juftlab va uchlab guruhlash ({refs("juftlab guruhlash", "uchlab guruhlash")}); ikki yig'indi ayirmasi va nisbati ({refs("ikki yig'indi ayirmasi", "yig'indilar nisbati")});
1001 ga ko'paytirish ({refs("1001 ga ko'paytirish")}); yaqin sonlar ko'paytmasi ({refs("yaqin sonlar ko'paytmasi", "katta sonlar tuzilishi")});
son naqshlari ({refs("xona birliklari", "son naqshi")}); yangi amal ({refs("yangi amal")}); vaqt birliklari ({refs("vaqt birliklari")});
o'nli kasrga bo'lish ({refs("o'nli kasrga bo'lish")}).</td></tr>
</tbody></table>"""

qc = """
<ul>
<li>Sof sonli ifodalar bitta yozuvdan ham <b>hisoblanadi</b> (aniq kasr arifmetikasi), ham <b>chop etiladi</b> — talabaga ko'rsatilgan ifoda aynan tekshirilgan ifodadir.
Har bir savolda tuzuvchining qo'lda topgan javobi dastur natijasi bilan solishtirildi (questions.py).</li>
<li>«…» li, Rim raqamli, yangi amalli va birlikli savollar uchun qiymat mustaqil dastur hisobi bilan tekshirildi.</li>
<li>Barcha javoblar natural son, musbat oddiy yoki o'nli kasr; manfiy son yo'q. Har savolda 5 ta turli variant; to'g'ri javoblar A–E bo'yicha 10 tadan.</li>
<li>Oltita asl savolning hech biri (hatto sonlari bilan ham) bankda takrorlanmaganligi dasturda tekshirildi; tuzilmalar ham «faqat sonlarni almashtirish» emas.</li>
<li>Talabalar varianti: aniq 4 sahifa, A4, ikki ustun, sahifalarda 12 / 13 / 13 / 12 ta savol; javoblar alohida faylda.</li>
</ul>"""

an_body = (f'<h2>1. Asl imtihon savollari tahlili — «Hisoblang»</h2>{orig}'
           f'<h2>2. Imtihon chizmasi (blueprint)</h2>{blueprint}'
           f'<h2>3. Qiyinlik taqsimoti</h2><table><thead><tr><th>Daraja</th><th>Savollar</th><th>Soni</th><th>Qiyinlik manbai</th></tr></thead><tbody>{dist_rows}</tbody></table>'
           f'<p class="note" style="margin-top:2mm">Har bir daraja ichida savollar qiyinlashib boradi. Murakkab savollarda sonlar katta bo\'lsa ham, ularni hisoblash emas — tuzilishini ko\'rish talab qilinadi.</p>'
           f'<h2>4. Yangi savollar asl savollardan qanday farq qiladi</h2>{variation}'
           f'<h2>5. Sifat nazorati</h2>{qc}')
(OUT / "analysis.html").write_text(
    doc("Savollar dizayni tahlili", f"{TITLE.capitalize()} · {SUB}", an_body).replace(
        "</style>", "table.tight { font-size: 8.4pt; } table.tight td, table.tight th { padding: 1.2mm 1.4mm; }</style>", 1),
    encoding="utf-8")
print("html written")
