"""مولّد تلقائياً — مكتبة django_ordered_model لـ APL.

مكتبة ordered_model للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ordered_model، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DJANGO_ORDERED_MODEL_FUNCS = {
    "ورديريد_موديل_ابس_ورديريد_موديل_إعداد": "ordered_model.apps.OrderedModelConfig",
    "ورديريد_موديل_ابس_ورديريد_موديل_إعداد_ريدي": "ordered_model.apps.OrderedModelConfig.ready",
    "ورديريد_موديل_ادمين_أساس_ورديريد_موديل_ادمين": "ordered_model.admin.BaseOrderedModelAdmin",
    "ورديريد_موديل_ادمين_أساس_ورديريد_موديل_ادمين_تشانجيليست_عرض": "ordered_model.admin.BaseOrderedModelAdmin.changelist_view",
    "ورديريد_موديل_ادمين_ورديريد_تابولار_ينلين": "ordered_model.admin.OrderedTabularInline",
    "ورديريد_موديل_ادمين_ورديريد_ستاكيد_ينلين": "ordered_model.admin.OrderedStackedInline",
    "ورديريد_موديل_ادمين_ورديريد_موديل_ادمين": "ordered_model.admin.OrderedModelAdmin",
    "ورديريد_موديل_ادمين_ورديريد_موديل_ادمين_جلب_ورلس": "ordered_model.admin.OrderedModelAdmin.get_urls",
    "ورديريد_موديل_ادمين_ورديريد_موديل_ادمين_موف_عرض": "ordered_model.admin.OrderedModelAdmin.move_view",
    "ورديريد_موديل_ادمين_ورديريد_موديل_ادمين_موف_وب_دون_لينكس": "ordered_model.admin.OrderedModelAdmin.move_up_down_links",
    "ورديريد_موديل_ادمين_ورديريد_ينلين_موديل_ادمين_ميكسين": "ordered_model.admin.OrderedInlineModelAdminMixin",
    "ورديريد_موديل_ادمين_ورديريد_ينلين_موديل_ادمين_ميكسين_جلب_ورلس": "ordered_model.admin.OrderedInlineModelAdminMixin.get_urls",
    "ورديريد_موديل_ادمين_ورديريد_ينلين_ميكسين": "ordered_model.admin.OrderedInlineMixin",
    "ورديريد_موديل_ادمين_ورديريد_ينلين_ميكسين_جلب_ورلس": "ordered_model.admin.OrderedInlineMixin.get_urls",
    "ورديريد_موديل_ادمين_ورديريد_ينلين_ميكسين_موف_عرض": "ordered_model.admin.OrderedInlineMixin.move_view",
    "ورديريد_موديل_ادمين_ورديريد_ينلين_ميكسين_موف_وب_دون_لينكس": "ordered_model.admin.OrderedInlineMixin.move_up_down_links",
    "ورديريد_موديل_سيرياليزيرس_ورديريد_موديل_سيرياليزير": "ordered_model.serializers.OrderedModelSerializer",
    "ورديريد_موديل_سيرياليزيرس_ورديريد_موديل_سيرياليزير_إنشاء": "ordered_model.serializers.OrderedModelSerializer.create",
    "ورديريد_موديل_سيرياليزيرس_ورديريد_موديل_سيرياليزير_جلب_فيلدس": "ordered_model.serializers.OrderedModelSerializer.get_fields",
    "ورديريد_موديل_سيرياليزيرس_ورديريد_موديل_سيرياليزير_جلب_وردير_فيلد": "ordered_model.serializers.OrderedModelSerializer.get_order_field",
    "ورديريد_موديل_سيرياليزيرس_ورديريد_موديل_سيرياليزير_حدّث": "ordered_model.serializers.OrderedModelSerializer.update",
}

DJANGO_ORDERED_MODEL_CONSTS = {
}

IMPORT_MODULES = ['ordered_model', 'ordered_model.admin', 'ordered_model.apps', 'ordered_model.serializers']
IMPORT_CHECK = r"(?<![\w.])(?:ordered_model)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DJANGO_ORDERED_MODEL_HELP = [
    "# django_ordered_model - مكتبة ordered_model للغة APL",
]

_DJANGO_ORDERED_MODEL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _django_ordered_model_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DJANGO_ORDERED_MODEL_CONSTS:
        return DJANGO_ORDERED_MODEL_CONSTS[word]
    if word in DJANGO_ORDERED_MODEL_FUNCS:
        return DJANGO_ORDERED_MODEL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DJANGO_ORDERED_MODEL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DJANGO_ORDERED_MODEL_TOKEN.sub(_django_ordered_model_replace, text)
