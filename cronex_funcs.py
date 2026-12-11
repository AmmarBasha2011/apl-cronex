"""مولّد تلقائياً — مكتبة cronex لـ APL.

مكتبة cronex للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cronex، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CRONEX_FUNCS = {
    "كرونيكس_اضمم": "cronex.zip",
    "كرونيكس_بارس_اتوم": "cronex.parse_atom",
    "كرونيكس_طبّق": "cronex.map",
    "كرونيكس_كرون_يكسبريسيون": "cronex.CronExpression",
    "كرونيكس_كرون_يكسبريسيون_تشيك_تريجير": "cronex.CronExpression.check_trigger",
    "كرونيكس_كرون_يكسبريسيون_كومبوت_نومتاب": "cronex.CronExpression.compute_numtab",
    "كرونيكس_هل_سبيسيال_اتوم": "cronex.is_special_atom",
}

CRONEX_CONSTS = {
}

IMPORT_MODULES = ['cronex']
IMPORT_CHECK = r"(?<![\w.])(?:cronex)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CRONEX_HELP = [
    "# cronex - مكتبة cronex للغة APL",
]

_CRONEX_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cronex_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CRONEX_CONSTS:
        return CRONEX_CONSTS[word]
    if word in CRONEX_FUNCS:
        return CRONEX_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CRONEX_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CRONEX_TOKEN.sub(_cronex_replace, text)
