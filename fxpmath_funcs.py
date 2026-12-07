"""مولّد تلقائياً — مكتبة fxpmath لـ APL.

مكتبة fxpmath للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية fxpmath، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FXPMATH_FUNCS = {
    "فكسبماث_فونكتيونس_أضف": "fxpmath.functions.add",
    "فكسبماث_فونكتيونس_بدّل": "fxpmath.functions.transpose",
    "فكسبماث_فونكتيونس_برود": "fxpmath.functions.prod",
    "فكسبماث_فونكتيونس_بو": "fxpmath.functions.pow",
    "فكسبماث_فونكتيونس_تراك": "fxpmath.functions.trace",
    "فكسبماث_فونكتيونس_ترويديف": "fxpmath.functions.truediv",
    "فكسبماث_فونكتيونس_دوت": "fxpmath.functions.dot",
    "فكسبماث_فونكتيونس_دياجونال": "fxpmath.functions.diagonal",
    "فكسبماث_فونكتيونس_رتّب": "fxpmath.functions.sort",
    "فكسبماث_فونكتيونس_ريشاب": "fxpmath.functions.reshape",
    "فكسبماث_فونكتيونس_سوب": "fxpmath.functions.sub",
    "فكسبماث_فونكتيونس_فروم_بين": "fxpmath.functions.from_bin",
    "فكسبماث_فونكتيونس_فكسب_أدنى": "fxpmath.functions.fxp_min",
    "فكسبماث_فونكتيونس_فكسب_أقصى": "fxpmath.functions.fxp_max",
    "فكسبماث_فونكتيونس_فكسب_ليك": "fxpmath.functions.fxp_like",
    "فكسبماث_فونكتيونس_فكسب_مجموع": "fxpmath.functions.fxp_sum",
    "فكسبماث_فونكتيونس_فلورديف": "fxpmath.functions.floordiv",
    "فكسبماث_فونكتيونس_كليب": "fxpmath.functions.clip",
    "فكسبماث_فونكتيونس_كومبرود": "fxpmath.functions.cumprod",
    "فكسبماث_فونكتيونس_كومسوم": "fxpmath.functions.cumsum",
    "فكسبماث_فونكتيونس_كونجوجات": "fxpmath.functions.conjugate",
    "فكسبماث_فونكتيونس_مجموع": "fxpmath.functions.sum",
    "فكسبماث_فونكتيونس_مود": "fxpmath.functions.mod",
    "فكسبماث_فونكتيونس_مول": "fxpmath.functions.mul",
    "فكسبماث_فونكتيونس_نونزيرو": "fxpmath.functions.nonzero",
    "فكسبماث_كالباكس_رد_نداء": "fxpmath.callbacks.Callback",
    "فكسبماث_كالباكس_رد_نداء_عند_ستاتوس_وفيرفلو": "fxpmath.callbacks.Callback.on_status_overflow",
    "فكسبماث_كالباكس_رد_نداء_عند_ستاتوس_ونديرفلو": "fxpmath.callbacks.Callback.on_status_underflow",
    "فكسبماث_كالباكس_رد_نداء_عند_ستاتوس_يناكوراسي": "fxpmath.callbacks.Callback.on_status_inaccuracy",
    "فكسبماث_كالباكس_رد_نداء_عند_قيمة_تشانج": "fxpmath.callbacks.Callback.on_value_change",
    "فكسبماث_وبجيكتس_إعداد": "fxpmath.objects.Config",
    "فكسبماث_وبجيكتس_إعداد_انسخ": "fxpmath.objects.Config.copy",
    "فكسبماث_وبجيكتس_إعداد_برينت": "fxpmath.objects.Config.print",
    "فكسبماث_وبجيكتس_إعداد_حدّث": "fxpmath.objects.Config.update",
    "فكسبماث_وبجيكتس_إعداد_ديبكوبي": "fxpmath.objects.Config.deepcopy",
    "فكسبماث_وبجيكتس_فكسب": "fxpmath.objects.Fxp",
    "فكسبماث_وبجيكتس_فكسب_أدنى": "fxpmath.objects.Fxp.min",
    "فكسبماث_وبجيكتس_فكسب_أساس_ريبر": "fxpmath.objects.Fxp.base_repr",
    "فكسبماث_وبجيكتس_فكسب_أقصى": "fxpmath.objects.Fxp.max",
    "فكسبماث_وبجيكتس_فكسب_أي": "fxpmath.objects.Fxp.any",
    "فكسبماث_وبجيكتس_فكسب_ارجبارتيتيون": "fxpmath.objects.Fxp.argpartition",
    "فكسبماث_وبجيكتس_فكسب_ارجسورت": "fxpmath.objects.Fxp.argsort",
    "فكسبماث_وبجيكتس_فكسب_ارجماكس": "fxpmath.objects.Fxp.argmax",
    "فكسبماث_وبجيكتس_فكسب_ارجمين": "fxpmath.objects.Fxp.argmin",
    "فكسبماث_وبجيكتس_فكسب_استيب": "fxpmath.objects.Fxp.astype",
    "فكسبماث_وبجيكتس_فكسب_انسخ": "fxpmath.objects.Fxp.copy",
    "فكسبماث_وبجيكتس_فكسب_بدّل": "fxpmath.objects.Fxp.transpose",
    "فكسبماث_وبجيكتس_فكسب_برود": "fxpmath.objects.Fxp.prod",
    "فكسبماث_وبجيكتس_فكسب_بين": "fxpmath.objects.Fxp.bin",
    "فكسبماث_وبجيكتس_فكسب_تراك": "fxpmath.objects.Fxp.trace",
    "فكسبماث_وبجيكتس_فكسب_توليست": "fxpmath.objects.Fxp.tolist",
    "فكسبماث_وبجيكتس_فكسب_جلب_دتيب": "fxpmath.objects.Fxp.get_dtype",
    "فكسبماث_وبجيكتس_فكسب_جلب_ستاتوس": "fxpmath.objects.Fxp.get_status",
    "فكسبماث_وبجيكتس_فكسب_جلب_فال": "fxpmath.objects.Fxp.get_val",
    "فكسبماث_وبجيكتس_فكسب_دوت": "fxpmath.objects.Fxp.dot",
    "فكسبماث_وبجيكتس_فكسب_دياجونال": "fxpmath.objects.Fxp.diagonal",
    "فكسبماث_وبجيكتس_فكسب_ديبكوبي": "fxpmath.objects.Fxp.deepcopy",
    "فكسبماث_وبجيكتس_فكسب_رافيل": "fxpmath.objects.Fxp.ravel",
    "فكسبماث_وبجيكتس_فكسب_راو": "fxpmath.objects.Fxp.raw",
    "فكسبماث_وبجيكتس_فكسب_رتّب": "fxpmath.objects.Fxp.sort",
    "فكسبماث_وبجيكتس_فكسب_ريسيت": "fxpmath.objects.Fxp.reset",
    "فكسبماث_وبجيكتس_فكسب_ريسيز": "fxpmath.objects.Fxp.resize",
    "فكسبماث_وبجيكتس_فكسب_ريشاب": "fxpmath.objects.Fxp.reshape",
    "فكسبماث_وبجيكتس_فكسب_ريشاب_ينبلاك": "fxpmath.objects.Fxp.reshape_inplace",
    "فكسبماث_وبجيكتس_فكسب_ستد": "fxpmath.objects.Fxp.std",
    "فكسبماث_وبجيكتس_فكسب_سطّح": "fxpmath.objects.Fxp.flatten",
    "فكسبماث_وبجيكتس_فكسب_ضبط_بيست_سيزيس": "fxpmath.objects.Fxp.set_best_sizes",
    "فكسبماث_وبجيكتس_فكسب_ضبط_فال": "fxpmath.objects.Fxp.set_val",
    "فكسبماث_وبجيكتس_فكسب_عنصر": "fxpmath.objects.Fxp.item",
    "فكسبماث_وبجيكتس_فكسب_فار": "fxpmath.objects.Fxp.var",
    "فكسبماث_وبجيكتس_فكسب_فروم_بين": "fxpmath.objects.Fxp.from_bin",
    "فكسبماث_وبجيكتس_فكسب_كل": "fxpmath.objects.Fxp.all",
    "فكسبماث_وبجيكتس_فكسب_كليب": "fxpmath.objects.Fxp.clip",
    "فكسبماث_وبجيكتس_فكسب_كومبرود": "fxpmath.objects.Fxp.cumprod",
    "فكسبماث_وبجيكتس_فكسب_كومسوم": "fxpmath.objects.Fxp.cumsum",
    "فكسبماث_وبجيكتس_فكسب_كونج": "fxpmath.objects.Fxp.conj",
    "فكسبماث_وبجيكتس_فكسب_كونجوجات": "fxpmath.objects.Fxp.conjugate",
    "فكسبماث_وبجيكتس_فكسب_ليك": "fxpmath.objects.Fxp.like",
    "فكسبماث_وبجيكتس_فكسب_متوسط": "fxpmath.objects.Fxp.mean",
    "فكسبماث_وبجيكتس_فكسب_مجموع": "fxpmath.objects.Fxp.sum",
    "فكسبماث_وبجيكتس_فكسب_معلومات": "fxpmath.objects.Fxp.info",
    "فكسبماث_وبجيكتس_فكسب_نونزيرو": "fxpmath.objects.Fxp.nonzero",
    "فكسبماث_وبجيكتس_فكسب_هيكس": "fxpmath.objects.Fxp.hex",
    "فكسبماث_وبجيكتس_فكسب_وراو": "fxpmath.objects.Fxp.uraw",
    "فكسبماث_وبجيكتس_فكسب_يكوال": "fxpmath.objects.Fxp.equal",
    "فكسبماث_وبجيكتس_يمبليمينتس": "fxpmath.objects.implements",
    "فكسبماث_وتيلس_أدرج_فراك_بوينت": "fxpmath.utils.insert_frac_point",
    "فكسبماث_وتيلس_أدنى_بو_2": "fxpmath.utils.min_pow2",
    "فكسبماث_وتيلس_اري_سوبورت": "fxpmath.utils.array_support",
    "فكسبماث_وتيلس_بيتس_طول": "fxpmath.utils.bits_len",
    "فكسبماث_وتيلس_بيتويس_نتيجة_دتيب": "fxpmath.utils.bitwise_result_dtype",
    "فكسبماث_وتيلس_بيناري_اند": "fxpmath.utils.binary_and",
    "فكسبماث_وتيلس_بيناري_كسور": "fxpmath.utils.binary_xor",
    "فكسبماث_وتيلس_بيناري_وب_كومبونينتويس": "fxpmath.utils.binary_op_componentwise",
    "فكسبماث_وتيلس_بيناري_ور": "fxpmath.utils.binary_or",
    "فكسبماث_وتيلس_بيناري_ينفيرت": "fxpmath.utils.binary_invert",
    "فكسبماث_وتيلس_بيناري_ينفيرت_كومبونينتويس": "fxpmath.utils.binary_invert_componentwise",
    "فكسبماث_وتيلس_توس_كومبليمينت_كومبونينتويس": "fxpmath.utils.twos_complement_componentwise",
    "فكسبماث_وتيلس_جلب_سيزيس_فروم_دتيب": "fxpmath.utils.get_sizes_from_dtype",
    "فكسبماث_وتيلس_ريسيت_ميكسيد_كومبليكس_بيتويس_وارنينج_حالة": "fxpmath.utils.reset_mixed_complex_bitwise_warning_state",
    "فكسبماث_وتيلس_ستربين_2_صحيح": "fxpmath.utils.strbin2int",
    "فكسبماث_وتيلس_ستربين_2_عشري": "fxpmath.utils.strbin2float",
    "فكسبماث_وتيلس_ستربين_2_كومبليكس": "fxpmath.utils.strbin2complex",
    "فكسبماث_وتيلس_سترهيكس_2_صحيح": "fxpmath.utils.strhex2int",
    "فكسبماث_وتيلس_سترهيكس_2_عشري": "fxpmath.utils.strhex2float",
    "فكسبماث_وتيلس_صحيح_اري": "fxpmath.utils.int_array",
    "فكسبماث_وتيلس_كومبليكس_بيتويس_وبيراتيون_وارنينج": "fxpmath.utils.ComplexBitwiseOperationWarning",
    "فكسبماث_وتيلس_كومبليكس_ريبر": "fxpmath.utils.complex_repr",
    "فكسبماث_وتيلس_نص_2_نوم": "fxpmath.utils.str2num",
    "فكسبماث_وتيلس_هل_كومبليكس_بيانات": "fxpmath.utils.is_complex_data",
    "فكسبماث_وتيلس_وارن_ميكسيد_كومبليكس_بيتويس_ونك": "fxpmath.utils.warn_mixed_complex_bitwise_once",
    "فكسبماث_وتيلس_وراب": "fxpmath.utils.wrap",
}

FXPMATH_CONSTS = {
}

IMPORT_MODULES = ['fxpmath', 'fxpmath.callbacks', 'fxpmath.functions', 'fxpmath.objects', 'fxpmath.utils']
IMPORT_CHECK = r"(?<![\w.])(?:fxpmath)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FXPMATH_HELP = [
    "# fxpmath - مكتبة fxpmath للغة APL",
]

_FXPMATH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _fxpmath_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FXPMATH_CONSTS:
        return FXPMATH_CONSTS[word]
    if word in FXPMATH_FUNCS:
        return FXPMATH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FXPMATH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FXPMATH_TOKEN.sub(_fxpmath_replace, text)
