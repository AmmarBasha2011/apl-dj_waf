"""مولّد تلقائياً — مكتبة dj_waf لـ APL.

مكتبة dj_waf للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية dj_waf، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DJ_WAF_FUNCS = {
    "دج_واف_باكيندس_أساس_واف_باكيند": "dj_waf.backends.base.WafBackend",
    "دج_واف_باكيندس_أساس_واف_باكيند_ريكويست": "dj_waf.backends.base.WafBackend.request",
    "دج_واف_باكيندس_كلاودفلار_كلاودفلار_باكيند": "dj_waf.backends.cloudflare.CloudflareBackend",
    "دج_واف_باكيندس_كلاودفلار_كلاودفلار_باكيند_إنشاء_كلاودفلار_واف_رول": "dj_waf.backends.cloudflare.CloudflareBackend.create_cloudflare_waf_rule",
    "دج_واف_باكيندس_كلاودفلار_كلاودفلار_باكيند_جد_كلاودفلار_واف_رول": "dj_waf.backends.cloudflare.CloudflareBackend.find_cloudflare_waf_rule",
    "دج_واف_باكيندس_كلاودفلار_كلاودفلار_باكيند_جلب_زون_يد_حسب_دومين": "dj_waf.backends.cloudflare.CloudflareBackend.get_zone_id_by_domain",
    "دج_واف_باكيندس_كلاودفلار_كلاودفلار_باكيند_حدّث_كلاودفلار_واف_رول": "dj_waf.backends.cloudflare.CloudflareBackend.update_cloudflare_waf_rule",
    "دج_واف_باكيندس_كلاودفلار_كلاودفلار_باكيند_هاندل": "dj_waf.backends.cloudflare.CloudflareBackend.handle",
    "دج_واف_باكيندس_كلاودفلار_كلاودفلار_واف_رول": "dj_waf.backends.cloudflare.CloudflareWafRule",
    "دج_واف_باكيندس_كلاودفلار_كلاودفلار_واف_رول_إلى_قاموس": "dj_waf.backends.cloudflare.CloudflareWafRule.to_dict",
    "دج_واف_يكسيبتيونس_واف_خطأ": "dj_waf.exceptions.WafError",
    "دج_واف_يكسيبتيونس_واف_سيتينجس_خطأ": "dj_waf.exceptions.WafSettingsError",
}

DJ_WAF_CONSTS = {
}

IMPORT_MODULES = ['dj_waf', 'dj_waf.backends.base', 'dj_waf.backends.cloudflare', 'dj_waf.exceptions']
IMPORT_CHECK = r"(?<![\w.])(?:dj_waf)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DJ_WAF_HELP = [
    "# dj_waf - مكتبة dj_waf للغة APL",
]

_DJ_WAF_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _dj_waf_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DJ_WAF_CONSTS:
        return DJ_WAF_CONSTS[word]
    if word in DJ_WAF_FUNCS:
        return DJ_WAF_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DJ_WAF_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DJ_WAF_TOKEN.sub(_dj_waf_replace, text)
