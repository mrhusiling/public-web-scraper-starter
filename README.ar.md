[English](README.md) | [简体中文](README.zh-CN.md) | [العربية](README.ar.md)

<div dir="rtl">

# أداة استخراج بيانات أدلة الويب العامة إلى Excel

</div>

[![CI](https://github.com/mrhusiling/public-web-scraper-starter/actions/workflows/ci.yml/badge.svg)](https://github.com/mrhusiling/public-web-scraper-starter/actions/workflows/ci.yml)
[![Live Demo](https://img.shields.io/badge/Interactive_Demo-mrhusiling.github.io-0284C7?style=flat-square)](https://mrhusiling.github.io/#demo-scraper)

<div dir="rtl">

> **اجمع بيانات أدلة الشركات العامة وكتالوجات المنتجات ولوحات الوظائف إلى جداول Excel نظيفة وخالية من التكرار دون عناء النسخ اليدوي.**

---

## عرض التنفيذ الحي ومعاينة النتائج

</div>

![Live Execution Demo](assets/demo.gif)

<div dir="rtl">

### قبل المعالجة (بطاقات HTML خام) ← بعد المعالجة (ملف Excel خالٍ من التكرار)

</div>

![Before and After Preview](assets/preview.png)

<div dir="rtl">

> **سياسة الخصوصية والالتزام:** تم إخفاء أسماء الشركات والنطاقات بالرمز `**`. جميع أدوات الاستخراج تستهدف **الصفحات العامة غير المحمية فقط** مع احترام حدود الطلبات وعدم تجاوز الجدران الأمنية أو CAPTCHA.

---

## لمن هذا الحل وما المشكلات التي يحلها؟

| حالة الاستخدام | التحدي اليدوي | النتيجة المؤتمتة |
| :--- | :--- | :--- |
| **فرق المبيعات وتوليد العملاء (B2B)** | تصفح أكثر من 100 صفحة يدوياً وتكرار نفس الشركات والفروع | استخراج وإزالة التكرار تلقائياً حسب النطاق إلى ملف `.xlsx` نظيف |
| **محللو السوق والمنافسين** | جمع الأسعار والتصنيفات من صفحات متعددة | أعمدة أسعار رقمية منسقة (`$#,##0.00`) وملفات JSON |
| **فرق التوظيف** | متابعة الوظائف المعلنة عبر عدة صفحات عامة | جدول موحد مع إمكانية إعادة تشغيل السكربت في أي وقت |

---

## المزايا ومخطط سير العمل

</div>

```mermaid
flowchart LR
    A["Public Directory Pages"] --> B["HTML / Playwright Card Parser"]
    B --> C["Domain Normalization (lowercase)"]
    C --> D{"Domain Already Seen?"}
    D -- "Yes" --> E["Drop Duplicate & Count"]
    D -- "No" --> F["Parse Numeric Quote & Append"]
    F --> G["Styled .xlsx + utf-8-sig .csv + .json"]
```

<div dir="rtl">

- **إزالة التكرار حسب النطاق:** حذف الفروع المكررة تلقائياً وحساب عدد السجلات المستبعدة.
- **تنظيف الأسعار الرقمية:** إزالة رموز العملة والفواصل لتصبح القيم جاهزة للفرز والجمع في Excel.
- **تصدير متعدد الصيغ:** إخراج ملفات `.xlsx` منسقة و `.csv` بترميز `utf-8-sig` و `.json` في خطوة واحدة.

---

## مقتطف من الكود الأساسي

</div>

```python
def parse_and_dedupe(html_text: str) -> tuple[list[dict], int]:
    parser = ListingHTMLParser()
    parser.feed(html_text)

    seen_domains: set[str] = set()
    clean_rows: list[dict] = []
    dupes_dropped = 0

    for row in parser.records:
        domain = row.get("domain", "").strip().lower()
        if domain and domain in seen_domains:
            dupes_dropped += 1
            continue
        if domain:
            seen_domains.add(domain)

        rate_num = float(re.sub(r"[^0-9.]", "", row.get("rate", "0")) or 0)
        clean_rows.append({
            "company": row.get("company", ""),
            "city": row.get("city", ""),
            "category": row.get("category", ""),
            "avg_quote_usd": round(rate_num, 2),
            "domain": domain,
        })
    return clean_rows, dupes_dropped
```

<div dir="rtl">

---

## التشغيل السريع والاختبارات

</div>

```bash
pip install -r requirements.txt
python scraper.py
python -m unittest discover -s tests -v
```

<div dir="rtl">

---

## احصل على عينة مجانية من 20 صفاً

أرسل رابط الموقع العام والأعمدة المطلوبة عبر [mrhusiling.github.io](https://mrhusiling.github.io/#estimator) لتحصل على **معاينة مجانية من 20 صفاً** قبل الطلب.

</div>
