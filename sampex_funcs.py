"""مولّد تلقائياً — مكتبة sampex لـ APL.

مكتبة sampex للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sampex، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SAMPEX_FUNCS = {
    "سامبيكس_بلوت_سامبيكس_مين": "sampex.plot_sampex.main",
    "سامبيكس_حمّل_HILT": "sampex.load.HILT",
    "سامبيكس_حمّل_HILT_اقرأ_اضمم": "sampex.load.HILT.read_zip",
    "سامبيكس_حمّل_HILT_اقرأ_كسف": "sampex.load.HILT.read_csv",
    "سامبيكس_حمّل_HILT_بارس_وقت": "sampex.load.HILT.parse_time",
    "سامبيكس_حمّل_HILT_حمّل": "sampex.load.HILT.load",
    "سامبيكس_حمّل_HILT_ريشاب_20_مس_حالة": "sampex.load.HILT.reshape_20ms_state",
    "سامبيكس_حمّل_LICA": "sampex.load.LICA",
    "سامبيكس_حمّل_LICA_بارس_وقت": "sampex.load.LICA.parse_time",
    "سامبيكس_حمّل_LICA_حمّل": "sampex.load.LICA.load",
    "سامبيكس_حمّل_PET": "sampex.load.PET",
    "سامبيكس_حمّل_PET_بارس_وقت": "sampex.load.PET.parse_time",
    "سامبيكس_حمّل_PET_حمّل": "sampex.load.PET.load",
    "سامبيكس_حمّل_اتيتود": "sampex.load.Attitude",
    "سامبيكس_حمّل_اتيتود_حمّل": "sampex.load.Attitude.load",
    "سامبيكس_حمّل_تاريخ_2_يردوي": "sampex.load.date2yeardoy",
    "سامبيكس_حمّل_يردوي_2_تاريخ": "sampex.load.yeardoy2date",
    "سامبيكس_دونلود_دونلودير": "sampex.download.Downloader",
    "سامبيكس_دونلود_دونلودير_اسم": "sampex.download.Downloader.name",
    "سامبيكس_دونلود_دونلودير_دونلود": "sampex.download.Downloader.download",
    "سامبيكس_دونلود_دونلودير_لس": "sampex.download.Downloader.ls",
}

SAMPEX_CONSTS = {
}

IMPORT_MODULES = ['sampex', 'sampex.download', 'sampex.load', 'sampex.plot_sampex']
IMPORT_CHECK = r"(?<![\w.])(?:sampex)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SAMPEX_HELP = [
    "# sampex - مكتبة sampex للغة APL",
]

_SAMPEX_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sampex_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SAMPEX_CONSTS:
        return SAMPEX_CONSTS[word]
    if word in SAMPEX_FUNCS:
        return SAMPEX_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SAMPEX_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SAMPEX_TOKEN.sub(_sampex_replace, text)
