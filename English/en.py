"""English versions: translations of every Uzbek string in the two banks, plus number formatting.

English conventions applied to all text (never inside HTML tags):
  decimal comma 2,5 -> 2.5   ·   thousands 37 000 -> 37,000   ·   division  a : b -> a ÷ b
Every Uzbek prompt must have a translation here; `items()` fails loudly if one is missing.
"""
import re

FR = '<span class="fr"><span>{}</span><span>{}</span></span>'

PROMPTS = {
    # Tenglamani yeching
    "Tenglamani yeching:": "Solve the equation:",
    "To'rtta ketma-ket natural sonning yig'indisi 2026 ga teng. Ulardan eng kichigini toping.":
        "The sum of four consecutive natural numbers is 2026. Find the smallest of them.",
    "Bir son o'ylandi. Uni 3 ga ko'paytirib, natijadan 14 ni ayirishdi va hosil bo'lgan sonni 5 ga bo'lishdi. Natijada 11 chiqdi. Qanday son o'ylangan?":
        "Someone thought of a number. They multiplied it by 3, subtracted 14 and divided the result by 5. "
        "The answer was 11. What was the number?",
    "Tenglamani yeching (javobni arab raqamlarida yozing):": "Solve the equation (give the answer in ordinary digits):",
    "Tenglama ildizining raqamlari yig'indisini toping:": "Find the sum of the digits of the solution:",
    "x = 6 soni quyidagi tenglamaning ildizi bo'lsa, a ni toping:": "x = 6 is the solution of the equation below. Find a.",
    "2 · (x + 9) = 5 · x − 3 va a · x − 20 = 50 tenglamalar bir xil ildizga ega. a ni toping.":
        "The equations 2 · (x + 9) = 5 · x − 3 and a · x − 20 = 50 have the same solution. Find a.",
    "Agar 3 · a + 2 · b = 17 bo'lsa, 6 · a + 4 · b + 5 ifodaning qiymatini toping.":
        "If 3 · a + 2 · b = 17, find the value of 6 · a + 4 · b + 5.",
    "Beshta ketma-ket juft sonning yig'indisi 2030 ga teng. Ulardan eng kichigini toping.":
        "The sum of five consecutive even numbers is 2030. Find the smallest of them.",
    "Kitobning birinchi kuni " + FR.format(1, 3) + " qismi, ikkinchi kuni qolgan qismining " + FR.format(1, 4) +
    " qismi o'qildi. Shundan so'ng 90 bet o'qilmay qoldi. Kitob necha betdan iborat?":
        "On the first day " + FR.format(1, 3) + " of the book was read, and on the second day " + FR.format(1, 4) +
        " of the rest. After that, 90 pages were still unread. How many pages does the book have?",
    "Tenglamani yeching (x — minutlarda):": "Solve the equation (x is in minutes):",
    "5 ta qalam va 3 ta daftar birgalikda 23&nbsp;800 so'm turadi. Bitta daftar 2 ta qalamdan 600 so'm qimmat. Bitta qalam necha so'm?":
        "5 pens and 3 notebooks cost 23 800 so'm altogether. One notebook costs 600 so'm more than 2 pens. "
        "How much does one pen cost?",
    "Hozir ona qizidan 3 marta katta, 12 yil oldin esa 7 marta katta bo'lgan. Qiz hozir necha yoshda?":
        "A mother is now 3 times as old as her daughter. 12 years ago she was 7 times as old. "
        "How old is the daughter now?",
    "a ∘ b = a · b − a − b amali berilgan. Tenglamani yeching:":
        "The operation a ∘ b = a · b − a − b is defined. Solve the equation:",
    "x va y — natural sonlar, 2 · x + y = 23 va x + 2 · y = 25. x + y ni toping.":
        "x and y are natural numbers, 2 · x + y = 23 and x + 2 · y = 25. Find x + y.",
    "Tenglikdan x natural sonni toping:": "Find the natural number x:",
    # Hisoblang
    "Hisoblang:": "Calculate:",
    "Qulay usul bilan hisoblang:": "Calculate in the most convenient way:",
    "Hisoblang (javobni arab raqamlarida yozing):": "Calculate (give the answer in ordinary digits):",
    "Hisoblang (javobni soat va minutlarda yozing):": "Calculate (give the answer in hours and minutes):",
    "a ◇ b = a · a − b amali berilgan. Hisoblang:": "The operation a ◇ b = a · a − b is defined. Calculate:",
}

EQS = {
    "x min + 1 soat 35 min = 3 soatning " + FR.format(5, 6) + " qismi":
        "x min + 1 h 35 min = " + FR.format(5, 6) + " of 3 h",
    "60 ning " + FR.format(3, 4) + " qismi + 45 ning " + FR.format(2, 5) + " qismi":
        FR.format(3, 4) + " of 60 + " + FR.format(2, 5) + " of 45",
}

LEVELS = {"A": ("Level A", "Easy"), "B": ("Level B", "Medium"), "C": ("Level C", "Hard")}
SUB = "Preparation for the Presidential Schools entrance examination"

UI = [
    (re.compile(r"\((\d+)–(\d+)-savollar\)"), r"(questions \1–\2)"),
    ('lang="uz"', 'lang="en"'),
    ("50 ta test", "50 questions"), ("50 ta savol", "50 questions"), ("3 daraja", "3 levels"),
    ("Har bir savolda bitta to'g'ri javob", "One correct answer per question"),
    ("F.I.Sh.:", "Name:"), ("Sinf:", "Class:"), ("Sana:", "Date:"), ("Natija:", "Score:"),
    ("Javob:", "Answer:"), ("Solve The Equation", "Solve the Equation"),
]
WORDS = [(re.compile(r"(?<=\d) soat\b"), " h"), (re.compile(r"\bsoatning\b"), "")]
UZBEK_LEFT = re.compile(r"\b(soat|ning|qismi|toping|hisoblang|yeching|savol|daraja|javob|ta)\b", re.I)


def text(s):
    """English number and operator conventions for one text run (no tags)."""
    s = re.sub(r"(?<=\d),(?=\d)", ".", s)                                   # 2,5 -> 2.5
    s = re.sub(r"(?<=\d)[    ](?=\d{3}(?!\d))", ",", s)      # 37 000 -> 37,000
    s = s.replace("&nbsp;", " ")
    s = s.replace(" : ", " ÷ ")                                              # a : b -> a ÷ b (math is always spaced)
    for rx, rep in WORDS:
        s = rx.sub(rep, s)
    return s


def html(page):
    """Translate interface strings and apply English number conventions outside tags."""
    for a, b in UI:
        page = a.sub(b, page) if hasattr(a, "sub") else page.replace(a, b)
    parts = re.split(r"(<[^>]+>)", page)
    in_style = False
    for i, p in enumerate(parts):
        if p.startswith("<"):
            in_style = p.startswith("<style") or (in_style and not p.startswith("</style"))
            continue
        if not in_style:
            parts[i] = text(p)
    out = "".join(parts)
    body = re.sub(r"<style.*?</style>|<[^>]+>", " ", out, flags=re.S)
    left = UZBEK_LEFT.findall(body)
    assert not left, f"untranslated Uzbek words: {sorted(set(left))}"
    return out


def items(Q):
    """English copies of the question items (same options, same answer letters)."""
    out = []
    for n, it in enumerate(Q, 1):
        it = dict(it)
        assert it["prompt"] in PROMPTS, (n, it["prompt"])
        it["prompt"] = PROMPTS[it["prompt"]]
        if it["eq"] in EQS:
            it["eq"] = EQS[it["eq"]]
        out.append(it)
    return out
