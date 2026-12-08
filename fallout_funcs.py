"""مولّد تلقائياً — مكتبة fallout لـ APL.

مكتبة fallout للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية fallout، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FALLOUT_FUNCS = {
    "فالاوت_فالاوت_فالاوت": "fallout.fallout.Fallout",
    "فالاوت_فالاوت_فالاوت_جلب_راديوكتيف_سوبستانسيس": "fallout.fallout.Fallout.get_radioactive_substances",
    "فالاوت_فالاوت_فالاوت_كالكولات_ديكي_وقت": "fallout.fallout.Fallout.calculate_decay_time",
    "فالاوت_فالاوت_فالاوت_كالكولات_ريسك": "fallout.fallout.Fallout.calculate_risk",
    "فالاوت_فالاوت_فالاوت_كالكولات_ريمينينج_جرام": "fallout.fallout.Fallout.calculate_remaining_gram",
    "فالاوت_فالاوت_فالاوت_كالكولات_سيفيرتس": "fallout.fallout.Fallout.calculate_siverts",
}

FALLOUT_CONSTS = {
}

IMPORT_MODULES = ['fallout', 'fallout.fallout']
IMPORT_CHECK = r"(?<![\w.])(?:fallout)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FALLOUT_HELP = [
    "# fallout - مكتبة fallout للغة APL",
]

_FALLOUT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _fallout_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FALLOUT_CONSTS:
        return FALLOUT_CONSTS[word]
    if word in FALLOUT_FUNCS:
        return FALLOUT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FALLOUT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FALLOUT_TOKEN.sub(_fallout_replace, text)
