"""مولّد تلقائياً — مكتبة pytweening لـ APL.

مكتبة pytweening للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pytweening، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTWEENING_FUNCS = {
    "بيتوينينج_تكرار_لينير": "pytweening.iterLinear",
    "بيتوينينج_تكرار_يس_اوت_باك": "pytweening.iterEaseOutBack",
    "بيتوينينج_تكرار_يس_اوت_باونك": "pytweening.iterEaseOutBounce",
    "بيتوينينج_تكرار_يس_اوت_بولي": "pytweening.iterEaseOutPoly",
    "بيتوينينج_تكرار_يس_اوت_سيرك": "pytweening.iterEaseOutCirc",
    "بيتوينينج_تكرار_يس_اوت_سين": "pytweening.iterEaseOutSine",
    "بيتوينينج_تكرار_يس_اوت_كواد": "pytweening.iterEaseOutQuad",
    "بيتوينينج_تكرار_يس_اوت_كوارت": "pytweening.iterEaseOutQuart",
    "بيتوينينج_تكرار_يس_اوت_كوبيك": "pytweening.iterEaseOutCubic",
    "بيتوينينج_تكرار_يس_اوت_كوينت": "pytweening.iterEaseOutQuint",
    "بيتوينينج_تكرار_يس_اوت_يكسبو": "pytweening.iterEaseOutExpo",
    "بيتوينينج_تكرار_يس_اوت_يلاستيك": "pytweening.iterEaseOutElastic",
    "بيتوينينج_تكرار_يس_ين_اوت_باك": "pytweening.iterEaseInOutBack",
    "بيتوينينج_تكرار_يس_ين_اوت_باونك": "pytweening.iterEaseInOutBounce",
    "بيتوينينج_تكرار_يس_ين_اوت_بولي": "pytweening.iterEaseInOutPoly",
    "بيتوينينج_تكرار_يس_ين_اوت_سيرك": "pytweening.iterEaseInOutCirc",
    "بيتوينينج_تكرار_يس_ين_اوت_سين": "pytweening.iterEaseInOutSine",
    "بيتوينينج_تكرار_يس_ين_اوت_كواد": "pytweening.iterEaseInOutQuad",
    "بيتوينينج_تكرار_يس_ين_اوت_كوارت": "pytweening.iterEaseInOutQuart",
    "بيتوينينج_تكرار_يس_ين_اوت_كوبيك": "pytweening.iterEaseInOutCubic",
    "بيتوينينج_تكرار_يس_ين_اوت_كوينت": "pytweening.iterEaseInOutQuint",
    "بيتوينينج_تكرار_يس_ين_اوت_يكسبو": "pytweening.iterEaseInOutExpo",
    "بيتوينينج_تكرار_يس_ين_اوت_يلاستيك": "pytweening.iterEaseInOutElastic",
    "بيتوينينج_تكرار_يس_ين_باك": "pytweening.iterEaseInBack",
    "بيتوينينج_تكرار_يس_ين_باونك": "pytweening.iterEaseInBounce",
    "بيتوينينج_تكرار_يس_ين_بولي": "pytweening.iterEaseInPoly",
    "بيتوينينج_تكرار_يس_ين_سيرك": "pytweening.iterEaseInCirc",
    "بيتوينينج_تكرار_يس_ين_سين": "pytweening.iterEaseInSine",
    "بيتوينينج_تكرار_يس_ين_كواد": "pytweening.iterEaseInQuad",
    "بيتوينينج_تكرار_يس_ين_كوارت": "pytweening.iterEaseInQuart",
    "بيتوينينج_تكرار_يس_ين_كوبيك": "pytweening.iterEaseInCubic",
    "بيتوينينج_تكرار_يس_ين_كوينت": "pytweening.iterEaseInQuint",
    "بيتوينينج_تكرار_يس_ين_يكسبو": "pytweening.iterEaseInExpo",
    "بيتوينينج_تكرار_يس_ين_يلاستيك": "pytweening.iterEaseInElastic",
    "بيتوينينج_جلب_بوينت_عند_سطر": "pytweening.getPointOnLine",
    "بيتوينينج_جلب_سطر": "pytweening.getLine",
    "بيتوينينج_لينير": "pytweening.linear",
    "بيتوينينج_يس_اوت_باك": "pytweening.easeOutBack",
    "بيتوينينج_يس_اوت_باونك": "pytweening.easeOutBounce",
    "بيتوينينج_يس_اوت_بولي": "pytweening.easeOutPoly",
    "بيتوينينج_يس_اوت_سيرك": "pytweening.easeOutCirc",
    "بيتوينينج_يس_اوت_سين": "pytweening.easeOutSine",
    "بيتوينينج_يس_اوت_كواد": "pytweening.easeOutQuad",
    "بيتوينينج_يس_اوت_كوارت": "pytweening.easeOutQuart",
    "بيتوينينج_يس_اوت_كوبيك": "pytweening.easeOutCubic",
    "بيتوينينج_يس_اوت_كوينت": "pytweening.easeOutQuint",
    "بيتوينينج_يس_اوت_يكسبو": "pytweening.easeOutExpo",
    "بيتوينينج_يس_اوت_يلاستيك": "pytweening.easeOutElastic",
    "بيتوينينج_يس_ين_اوت_باك": "pytweening.easeInOutBack",
    "بيتوينينج_يس_ين_اوت_باونك": "pytweening.easeInOutBounce",
    "بيتوينينج_يس_ين_اوت_بولي": "pytweening.easeInOutPoly",
    "بيتوينينج_يس_ين_اوت_سيرك": "pytweening.easeInOutCirc",
    "بيتوينينج_يس_ين_اوت_سين": "pytweening.easeInOutSine",
    "بيتوينينج_يس_ين_اوت_كواد": "pytweening.easeInOutQuad",
    "بيتوينينج_يس_ين_اوت_كوارت": "pytweening.easeInOutQuart",
    "بيتوينينج_يس_ين_اوت_كوبيك": "pytweening.easeInOutCubic",
    "بيتوينينج_يس_ين_اوت_كوينت": "pytweening.easeInOutQuint",
    "بيتوينينج_يس_ين_اوت_يكسبو": "pytweening.easeInOutExpo",
    "بيتوينينج_يس_ين_اوت_يلاستيك": "pytweening.easeInOutElastic",
    "بيتوينينج_يس_ين_باك": "pytweening.easeInBack",
    "بيتوينينج_يس_ين_باونك": "pytweening.easeInBounce",
    "بيتوينينج_يس_ين_بولي": "pytweening.easeInPoly",
    "بيتوينينج_يس_ين_سيرك": "pytweening.easeInCirc",
    "بيتوينينج_يس_ين_سين": "pytweening.easeInSine",
    "بيتوينينج_يس_ين_كواد": "pytweening.easeInQuad",
    "بيتوينينج_يس_ين_كوارت": "pytweening.easeInQuart",
    "بيتوينينج_يس_ين_كوبيك": "pytweening.easeInCubic",
    "بيتوينينج_يس_ين_كوينت": "pytweening.easeInQuint",
    "بيتوينينج_يس_ين_يكسبو": "pytweening.easeInExpo",
    "بيتوينينج_يس_ين_يلاستيك": "pytweening.easeInElastic",
}

PYTWEENING_CONSTS = {
}

IMPORT_MODULES = ['pytweening']
IMPORT_CHECK = r"(?<![\w.])(?:pytweening)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTWEENING_HELP = [
    "# pytweening - مكتبة pytweening للغة APL",
]

_PYTWEENING_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pytweening_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTWEENING_CONSTS:
        return PYTWEENING_CONSTS[word]
    if word in PYTWEENING_FUNCS:
        return PYTWEENING_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTWEENING_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTWEENING_TOKEN.sub(_pytweening_replace, text)
