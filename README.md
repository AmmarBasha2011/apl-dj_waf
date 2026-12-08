# مكتبة dj_waf للغة APL

مكتبة dj_waf للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `dj_waf`.

## التثبيت

```
عمار مكتبة تحميل dj_waf
```

أو من داخل مشروعك:

```apl
استورد dj_waf
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `dj_waf`، فلازم تكون متسطبة:

```
pip install dj-waf
```

## الكلمات اللي بتضيفها

**12 عنصراً عربياً** (الدوال: 12، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `دج_واف_باكيندس_أساس_واف_باكيند` | `dj_waf.backends.base.WafBackend` | دالة |
| `دج_واف_باكيندس_أساس_واف_باكيند_ريكويست` | `dj_waf.backends.base.WafBackend.request` | دالة |
| `دج_واف_باكيندس_كلاودفلار_كلاودفلار_باكيند` | `dj_waf.backends.cloudflare.CloudflareBackend` | دالة |
| `دج_واف_باكيندس_كلاودفلار_كلاودفلار_باكيند_إنشاء_كلاودفلار_واف_رول` | `dj_waf.backends.cloudflare.CloudflareBackend.create_cloudflare_waf_rule` | دالة |
| `دج_واف_باكيندس_كلاودفلار_كلاودفلار_باكيند_جد_كلاودفلار_واف_رول` | `dj_waf.backends.cloudflare.CloudflareBackend.find_cloudflare_waf_rule` | دالة |
| `دج_واف_باكيندس_كلاودفلار_كلاودفلار_باكيند_جلب_زون_يد_حسب_دومين` | `dj_waf.backends.cloudflare.CloudflareBackend.get_zone_id_by_domain` | دالة |
| `دج_واف_باكيندس_كلاودفلار_كلاودفلار_باكيند_حدّث_كلاودفلار_واف_رول` | `dj_waf.backends.cloudflare.CloudflareBackend.update_cloudflare_waf_rule` | دالة |
| `دج_واف_باكيندس_كلاودفلار_كلاودفلار_باكيند_هاندل` | `dj_waf.backends.cloudflare.CloudflareBackend.handle` | دالة |
| `دج_واف_باكيندس_كلاودفلار_كلاودفلار_واف_رول` | `dj_waf.backends.cloudflare.CloudflareWafRule` | دالة |
| `دج_واف_باكيندس_كلاودفلار_كلاودفلار_واف_رول_إلى_قاموس` | `dj_waf.backends.cloudflare.CloudflareWafRule.to_dict` | دالة |
| `دج_واف_يكسيبتيونس_واف_خطأ` | `dj_waf.exceptions.WafError` | دالة |
| `دج_واف_يكسيبتيونس_واف_سيتينجس_خطأ` | `dj_waf.exceptions.WafSettingsError` | دالة |
