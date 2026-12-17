"""مولّد تلقائياً — مكتبة sphinx_material لـ APL.

مكتبة sphinx_material للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sphinx_material، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SPHINX_MATERIAL_FUNCS = {
    "سفينكس_ماتيريال_أضف_هتمل_لينك": "sphinx_material.add_html_link",
    "سفينكس_ماتيريال_إنشاء_سيتيماب": "sphinx_material.create_sitemap",
    "سفينكس_ماتيريال_تابل_فيكس": "sphinx_material.TableFix",
    "سفينكس_ماتيريال_تابل_فيكس_2": "sphinx_material.table_fix",
    "سفينكس_ماتيريال_تابل_فيكس_ميتا": "sphinx_material.TableFixMeta",
    "سفينكس_ماتيريال_جلب_هتمل_كونتيكست": "sphinx_material.get_html_context",
    "سفينكس_ماتيريال_حدّث_تابل_كلاسيس": "sphinx_material.update_table_classes",
    "سفينكس_ماتيريال_حدّث_هتمل_كونتيكست": "sphinx_material.update_html_context",
    "سفينكس_ماتيريال_ديريندير_توك": "sphinx_material.DerenderToc",
    "سفينكس_ماتيريال_ديريندير_توك_2": "sphinx_material.derender_toc",
    "سفينكس_ماتيريال_ديريندير_توك_ميتا": "sphinx_material.DerenderTocMeta",
    "سفينكس_ماتيريال_ريفورمات_باجيس": "sphinx_material.reformat_pages",
    "سفينكس_ماتيريال_سيتوب": "sphinx_material.setup",
    "سفينكس_ماتيريال_كابتيون_قائمة": "sphinx_material.CaptionList",
    "سفينكس_ماتيريال_مينيفي_كس": "sphinx_material.minify_css",
    "سفينكس_ماتيريال_هتمل_ثيم_مسار": "sphinx_material.html_theme_path",
    "سفينكس_ماتيريال_والك_كونتينتس": "sphinx_material.walk_contents",
    "سفينكس_ماتيريال_ول_إلى_قائمة": "sphinx_material.ul_to_list",
}

SPHINX_MATERIAL_CONSTS = {
    "سفينكس_ماتيريال_ROOT_سوفيكس": "sphinx_material.ROOT_SUFFIX",
}

IMPORT_MODULES = ['sphinx_material']
IMPORT_CHECK = r"(?<![\w.])(?:sphinx_material)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SPHINX_MATERIAL_HELP = [
    "# sphinx_material - مكتبة sphinx_material للغة APL",
]

_SPHINX_MATERIAL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sphinx_material_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SPHINX_MATERIAL_CONSTS:
        return SPHINX_MATERIAL_CONSTS[word]
    if word in SPHINX_MATERIAL_FUNCS:
        return SPHINX_MATERIAL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SPHINX_MATERIAL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SPHINX_MATERIAL_TOKEN.sub(_sphinx_material_replace, text)
