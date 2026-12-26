<!-- cover-section:start -->
<p align="center"><img src="docs/cover.png" alt="تحويل الجداول إلى إكسل — PDF to Excel" width="100%"></p>

## تحويل الجداول إلى إكسل — PDF to Excel

**▶ Live demo:** https://alrfide.github.io/pdf-to-excel/  ·  **Hire me:** https://contra.com/abdulaleem_alrfide_gvhbctkn

استخراج جداول الفواتير والكشوفات وقوائم الأسعار من PDF إلى Excel منظم.

### المشكلة
جداول محبوسة في مستندات وإعادة كتابتها يدوياً مرهقة وعرضة للخطأ.

### الحل
استخراج بوضع التخطيط مع تحويل الأرقام إلى قيم رقمية حقيقية قابلة للحساب، وحفظ بقية النص في ورقة ثانية.

### أمثلة ومميزات
- فاتورة PDF → جدول Excel بمبالغ قابلة للجمع فوراً
- لا يضيع أي نص.

**التقنيات:** Python، استخراج جداول PDF، Excel/CSV.

> Extracts tables from PDF invoices, statements and price lists into organized Excel with real numeric values ready for calculation; remaining text kept on a second sheet.

---
<!-- cover-section:end -->

**▶ نموذج حي يعمل:** https://alrfide.github.io/pdf-to-excel/ — الصق جدولاً منسوخاً من PDF وشاهده يتحول إلى Excel بأرقام قابلة للجمع وتنزيل فوري (بيانات تجريبية).


# تحويل PDF إلى Excel — PDF to Excel

أداة Python تستخرج الجداول من ملفات PDF (فواتير، كشوفات، قوائم أسعار) وتحوّلها
إلى ملف Excel منظم أو CSV، مع تحويل الأرقام إلى قيم رقمية حقيقية قابلة للحساب،
وحفظ بقية النص في ورقة ثانية حتى لا يضيع شيء.

> العيّنة في `samples/` فاتورة توضيحية مولّدة داخل المستودع مع مخرجاتها الجاهزة.

## المميزات
- استخراج بوضع التخطيط (layout) يحافظ على أعمدة الجدول
- كشف تلقائي لصف العناوين: سطور ما قبل الجدول (بيانات العميل مثلاً) تنتقل لورقة «نص إضافي»
- الأرقام بفواصل الآلاف (65,000) تتحول لأرقام حقيقية بتنسيق محاسبي
- ورقة Excel باتجاه RTL، عناوين ملوّنة، تجميد الصف الأول، عرض أعمدة تلقائي
- إخراج CSV اختياري بترميز يفتح في Excel مباشرة دون تشويه العربية
- ٤ اختبارات آلية (`python3 tests/test_pdf_to_excel.py`)

## التشغيل
```bash
pip install -r requirements.txt
python3 src/pdf_to_excel.py samples/sample-invoice.pdf -o out.xlsx --csv out.csv
```

## حدود صريحة
الأداة تقرأ النص المضمّن في PDF. الملفات الممسوحة ضوئياً (صور) تحتاج OCR أولاً،
والجداول المعقدة بخلايا مدمجة قد تحتاج مراجعة يدوية بسيطة بعد التحويل.

---

# PDF to Excel (English)

A Python tool that extracts tables from PDFs (invoices, statements, price
lists) into a clean Excel workbook or CSV, converting numeric cells to real
numbers and keeping all other text on a second sheet so nothing is lost.

Features: layout-mode extraction that preserves columns, automatic header-row
detection (pre-table meta lines move to a text sheet), thousands separators
parsed to numbers, RTL workbook with styled frozen header and auto column
widths, optional UTF-8-BOM CSV, and 4 automated tests. A generated sample
invoice and its ready outputs live in `samples/`.

```bash
pip install -r requirements.txt
python3 src/pdf_to_excel.py samples/sample-invoice.pdf -o out.xlsx --csv out.csv
```

Honest limits: reads embedded text only — scanned/image PDFs need OCR first,
and complex merged-cell tables may need a quick manual review after conversion.

## Hire me | وظّفني
- Ureed: https://app.ureed.com/profile/251260
- Upwork: https://www.upwork.com/freelancers/~01c649544d95f430ce
- GitHub: https://github.com/alrfide

MIT License © 2026 Abdulaleem Al-Rofaid

---

## اطلب نظاماً مشابهاً لنشاطك

أبني مواقع وأنظمة عربية RTL للمطاعم والمتاجر والعيادات والمعاهد: صفحة طلب واتساب، منيو QR، حجز مواعيد، لوحة تحكم، أو شات بوت دعم — بتصميم بهوية نشاطك وتسليم سريع.

- واتساب: https://wa.me/967771796368
- ملفي وخدماتي على Contra: https://contra.com/abdulaleem_alrfide_gvhbctkn
