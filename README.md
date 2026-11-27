# مكتبة colorama — ألوان الطرفية للغة APL

ألوان وخلفيات وأنماط للطرفية، وبتشتغل على ويندوز كمان.

## التثبيت

```
عمار مكتبة تحميل colorama
```

الحزمة الحقيقية اللي المكتبة بتلفها: `colorama`، واسمها في الإعدادات `package`، فبتنزّل بالاسمين: اسم المكتبة واسم الحزمة.

المكتبة محتاجة حزمة Python دي متسطبة:

```
pip install colorama
```

مكتبات APL تانية محتاجة: مفيش.

## الاستخدام

```apl
تهيئة_الألوان() — تشغيل الألوان
اطبع(حبر_أحمر + "خطأ" + إعادة_ضبط_اللون)
```

## الكلمات اللي بتضيفها

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `تهيئة_الألوان` | `colorama.init` | دالة |
| `إيقاف_الألوان` | `colorama.deinit` | دالة |
| `إعادة_تهيئة_الألوان` | `colorama.reinit` | دالة |
| `إصلاح_طرفية_ويندوز` | `colorama.just_fix_windows_console` | دالة |
| `حبر_أحمر` | `colorama.Fore.RED` | ثابت |
| `حبر_أخضر` | `colorama.Fore.GREEN` | ثابت |
| `حبر_أصفر` | `colorama.Fore.YELLOW` | ثابت |
| `حبر_أزرق` | `colorama.Fore.BLUE` | ثابت |
| `حبر_بنفسجي` | `colorama.Fore.MAGENTA` | ثابت |
| `حبر_سماوي` | `colorama.Fore.CYAN` | ثابت |
| `حبر_أبيض` | `colorama.Fore.WHITE` | ثابت |
| `حبر_أسود` | `colorama.Fore.BLACK` | ثابت |
| `حبر_أحمر_فاتح` | `colorama.Fore.LIGHTRED_EX` | ثابت |
| `حبر_أخضر_فاتح` | `colorama.Fore.LIGHTGREEN_EX` | ثابت |
| `حبر_أصفر_فاتح` | `colorama.Fore.LIGHTYELLOW_EX` | ثابت |
| `حبر_أزرق_فاتح` | `colorama.Fore.LIGHTBLUE_EX` | ثابت |
| `حبر_بنفسجي_فاتح` | `colorama.Fore.LIGHTMAGENTA_EX` | ثابت |
| `حبر_سماوي_فاتح` | `colorama.Fore.LIGHTCYAN_EX` | ثابت |
| `حبر_أبيض_فاتح` | `colorama.Fore.LIGHTWHITE_EX` | ثابت |
| `حبر_أسود_فاتح` | `colorama.Fore.LIGHTBLACK_EX` | ثابت |
| `خلفية_حمراء` | `colorama.Back.RED` | ثابت |
| `خلفية_خضراء` | `colorama.Back.GREEN` | ثابت |
| `خلفية_صفراء` | `colorama.Back.YELLOW` | ثابت |
| `خلفية_زرقاء` | `colorama.Back.BLUE` | ثابت |
| `خلفية_بنفسجية` | `colorama.Back.MAGENTA` | ثابت |
| `خلفية_سماوية` | `colorama.Back.CYAN` | ثابت |
| `خلفية_بيضاء` | `colorama.Back.WHITE` | ثابت |
| `خلفية_سوداء` | `colorama.Back.BLACK` | ثابت |
| `نمط_ساطع` | `colorama.Style.BRIGHT` | ثابت |
| `نمط_خافت` | `colorama.Style.DIM` | ثابت |
| `نمط_عادي` | `colorama.Style.NORMAL` | ثابت |
| `إعادة_ضبط_اللون` | `colorama.Style.RESET_ALL` | ثابت |
| `مؤشر_أعلى` | `colorama.Cursor.UP` | ثابت |
| `مؤشر_أسفل` | `colorama.Cursor.DOWN` | ثابت |
| `مؤشر_أمام` | `colorama.Cursor.FORWARD` | ثابت |
| `مؤشر_خلف` | `colorama.Cursor.BACK` | ثابت |
| `مؤشر_موضع` | `colorama.Cursor.POS` | ثابت |

## الملفات

- `apl-library.json` — إعدادات المكتبة: الاسم، الحزمة الحقيقية، الاعتمادات، وملف الدخول.
- `colorama_funcs.py` — الكلمات العربية وجداولها.
- `LICENSE` — رخصة PSF-2.0 زي APL وبايثون.

## الرخصة

كود الربط والكلمات العربية هنا ملك APL ومترخّص PSF-2.0، زي APL وبايثون.

المكتبة بتستدعي `colorama`، والحقوق هناك لأصحابها وبرخصتهم الأصلية. الملف ده واجهة عربية حواليها، مش بديل عنها.
