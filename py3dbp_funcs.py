"""مولّد تلقائياً — مكتبة py3dbp لـ APL.

مكتبة py3dbp للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية py3dbp، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PY3DBP_FUNCS = {
    "بي_3_دب_اوكسيلياري_ميثودس_جلب_حد_رقم_من_ديسيمالس": "py3dbp.auxiliary_methods.get_limit_number_of_decimals",
    "بي_3_دب_اوكسيلياري_ميثودس_ريكت_ينتيرسيكت": "py3dbp.auxiliary_methods.rect_intersect",
    "بي_3_دب_اوكسيلياري_ميثودس_ضبط_إلى_ديسيمال": "py3dbp.auxiliary_methods.set_to_decimal",
    "بي_3_دب_اوكسيلياري_ميثودس_ينتيرسيكت": "py3dbp.auxiliary_methods.intersect",
    "بي_3_دب_كونستانتس_اكسيس": "py3dbp.constants.Axis",
    "بي_3_دب_كونستانتس_روتاتيون_نوع": "py3dbp.constants.RotationType",
    "بي_3_دب_مين_باكير": "py3dbp.main.Packer",
    "بي_3_دب_مين_باكير_أضف_بين": "py3dbp.main.Packer.add_bin",
    "بي_3_دب_مين_باكير_أضف_عنصر": "py3dbp.main.Packer.add_item",
    "بي_3_دب_مين_باكير_باك": "py3dbp.main.Packer.pack",
    "بي_3_دب_مين_باكير_باك_إلى_بين": "py3dbp.main.Packer.pack_to_bin",
    "بي_3_دب_مين_بين": "py3dbp.main.Bin",
    "بي_3_دب_مين_بين_بوت_عنصر": "py3dbp.main.Bin.put_item",
    "بي_3_دب_مين_بين_جلب_إجمالي_ويغت": "py3dbp.main.Bin.get_total_weight",
    "بي_3_دب_مين_بين_جلب_فولوم": "py3dbp.main.Bin.get_volume",
    "بي_3_دب_مين_بين_فورمات_أرقام": "py3dbp.main.Bin.format_numbers",
    "بي_3_دب_مين_بين_نص": "py3dbp.main.Bin.string",
    "بي_3_دب_مين_عنصر": "py3dbp.main.Item",
    "بي_3_دب_مين_عنصر_جلب_ديمينسيون": "py3dbp.main.Item.get_dimension",
    "بي_3_دب_مين_عنصر_جلب_فولوم": "py3dbp.main.Item.get_volume",
    "بي_3_دب_مين_عنصر_فورمات_أرقام": "py3dbp.main.Item.format_numbers",
    "بي_3_دب_مين_عنصر_نص": "py3dbp.main.Item.string",
}

PY3DBP_CONSTS = {
    "بي_3_دب_كونستانتس_اكسيس_DEPTH": "py3dbp.constants.Axis.DEPTH",
    "بي_3_دب_كونستانتس_اكسيس_WIDTH": "py3dbp.constants.Axis.WIDTH",
    "بي_3_دب_كونستانتس_اكسيس_هيغت": "py3dbp.constants.Axis.HEIGHT",
    "بي_3_دب_كونستانتس_روتاتيون_نوع_RT_DHW": "py3dbp.constants.RotationType.RT_DHW",
    "بي_3_دب_كونستانتس_روتاتيون_نوع_RT_DWH": "py3dbp.constants.RotationType.RT_DWH",
    "بي_3_دب_كونستانتس_روتاتيون_نوع_RT_HDW": "py3dbp.constants.RotationType.RT_HDW",
    "بي_3_دب_كونستانتس_روتاتيون_نوع_RT_HWD": "py3dbp.constants.RotationType.RT_HWD",
    "بي_3_دب_كونستانتس_روتاتيون_نوع_RT_WDH": "py3dbp.constants.RotationType.RT_WDH",
    "بي_3_دب_كونستانتس_روتاتيون_نوع_RT_WHD": "py3dbp.constants.RotationType.RT_WHD",
    "بي_3_دب_مين_افتراضي_رقم_OF_ديسيمالس": "py3dbp.main.DEFAULT_NUMBER_OF_DECIMALS",
}

IMPORT_MODULES = ['py3dbp', 'py3dbp.auxiliary_methods', 'py3dbp.constants', 'py3dbp.main']
IMPORT_CHECK = r"(?<![\w.])(?:py3dbp)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PY3DBP_HELP = [
    "# py3dbp - مكتبة py3dbp للغة APL",
]

_PY3DBP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _py3dbp_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PY3DBP_CONSTS:
        return PY3DBP_CONSTS[word]
    if word in PY3DBP_FUNCS:
        return PY3DBP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PY3DBP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PY3DBP_TOKEN.sub(_py3dbp_replace, text)
