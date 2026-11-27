"""مكتبة colorama للغة APL — كلمات عربية كاملة حول حزمة Python: colorama.

ألوان وخلفيات وأنماط للطرفية، وبتشتغل على ويندوز كمان.

كل كلمة عربية هنا بتتقابل مع مسار Python كامل، والمكتبة مابتلمسش نواة اللغة.
"""

import re

COLORAMA_FUNCS = {
    "تهيئة_الألوان": "colorama.init",
    "إيقاف_الألوان": "colorama.deinit",
    "إعادة_تهيئة_الألوان": "colorama.reinit",
    "إصلاح_طرفية_ويندوز": "colorama.just_fix_windows_console",
}

COLORAMA_PATTERN = r"(?<![\w.\u0600-\u06FF])(" + "|".join(sorted(map(re.escape, COLORAMA_FUNCS.keys()), key=len, reverse=True)) + r")\s*\("

COLORAMA_CONSTANTS = {
    "حبر_أحمر": "colorama.Fore.RED",
    "حبر_أخضر": "colorama.Fore.GREEN",
    "حبر_أصفر": "colorama.Fore.YELLOW",
    "حبر_أزرق": "colorama.Fore.BLUE",
    "حبر_بنفسجي": "colorama.Fore.MAGENTA",
    "حبر_سماوي": "colorama.Fore.CYAN",
    "حبر_أبيض": "colorama.Fore.WHITE",
    "حبر_أسود": "colorama.Fore.BLACK",
    "حبر_أحمر_فاتح": "colorama.Fore.LIGHTRED_EX",
    "حبر_أخضر_فاتح": "colorama.Fore.LIGHTGREEN_EX",
    "حبر_أصفر_فاتح": "colorama.Fore.LIGHTYELLOW_EX",
    "حبر_أزرق_فاتح": "colorama.Fore.LIGHTBLUE_EX",
    "حبر_بنفسجي_فاتح": "colorama.Fore.LIGHTMAGENTA_EX",
    "حبر_سماوي_فاتح": "colorama.Fore.LIGHTCYAN_EX",
    "حبر_أبيض_فاتح": "colorama.Fore.LIGHTWHITE_EX",
    "حبر_أسود_فاتح": "colorama.Fore.LIGHTBLACK_EX",
    "خلفية_حمراء": "colorama.Back.RED",
    "خلفية_خضراء": "colorama.Back.GREEN",
    "خلفية_صفراء": "colorama.Back.YELLOW",
    "خلفية_زرقاء": "colorama.Back.BLUE",
    "خلفية_بنفسجية": "colorama.Back.MAGENTA",
    "خلفية_سماوية": "colorama.Back.CYAN",
    "خلفية_بيضاء": "colorama.Back.WHITE",
    "خلفية_سوداء": "colorama.Back.BLACK",
    "نمط_ساطع": "colorama.Style.BRIGHT",
    "نمط_خافت": "colorama.Style.DIM",
    "نمط_عادي": "colorama.Style.NORMAL",
    "إعادة_ضبط_اللون": "colorama.Style.RESET_ALL",
    "مؤشر_أعلى": "colorama.Cursor.UP",
    "مؤشر_أسفل": "colorama.Cursor.DOWN",
    "مؤشر_أمام": "colorama.Cursor.FORWARD",
    "مؤشر_خلف": "colorama.Cursor.BACK",
    "مؤشر_موضع": "colorama.Cursor.POS",
}

COLORAMA_CONSTANT_PATTERN = r"(?<![\w.\u0600-\u06FF])(" + "|".join(sorted(map(re.escape, COLORAMA_CONSTANTS.keys()), key=len, reverse=True)) + r")(?![\w\u0600-\u06FF])"

IMPORT_MODULES = ['colorama']
IMPORT_CHECK = r"(?<![\w.])(?:colorama)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

COLORAMA_HELP = [
    "تهيئة_الألوان() — تشغيل الألوان",
    "اطبع(حبر_أحمر + \"خطأ\" + إعادة_ضبط_اللون)",
]
