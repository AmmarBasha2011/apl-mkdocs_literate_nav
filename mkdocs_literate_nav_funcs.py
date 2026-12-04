"""مولّد تلقائياً — مكتبة mkdocs_literate_nav لـ APL.

مكتبة mkdocs_literate_nav للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mkdocs_literate_nav، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MKDOCS_LITERATE_NAV_FUNCS = {
    "مكدوكس_ليتيرات_ناف_بارسير_ديريكتوري_ويلدكارد": "mkdocs_literate_nav.parser.DirectoryWildcard",
    "مكدوكس_ليتيرات_ناف_بارسير_ليتيرات_ناف_بارس_خطأ": "mkdocs_literate_nav.parser.LiterateNavParseError",
    "مكدوكس_ليتيرات_ناف_بارسير_ناف_بارسير": "mkdocs_literate_nav.parser.NavParser",
    "مكدوكس_ليتيرات_ناف_بارسير_ناف_بارسير_ريسولف_يامل_ناف": "mkdocs_literate_nav.parser.NavParser.resolve_yaml_nav",
    "مكدوكس_ليتيرات_ناف_بارسير_ناف_بارسير_ماركدون_إلى_ناف": "mkdocs_literate_nav.parser.NavParser.markdown_to_nav",
    "مكدوكس_ليتيرات_ناف_بارسير_ويلدكارد": "mkdocs_literate_nav.parser.Wildcard",
    "مكدوكس_ليتيرات_ناف_بلوجين_بلوجين_إعداد": "mkdocs_literate_nav.plugin.PluginConfig",
    "مكدوكس_ليتيرات_ناف_بلوجين_ريسولف_ديريكتوريس_ين_ناف": "mkdocs_literate_nav.plugin.resolve_directories_in_nav",
    "مكدوكس_ليتيرات_ناف_بلوجين_ليتيرات_ناف_بلوجين": "mkdocs_literate_nav.plugin.LiterateNavPlugin",
    "مكدوكس_ليتيرات_ناف_بلوجين_ليتيرات_ناف_بلوجين_عند_فيليس": "mkdocs_literate_nav.plugin.LiterateNavPlugin.on_files",
    "مكدوكس_ليتيرات_ناف_بلوجين_ليتيرات_ناف_بلوجين_عند_ناف": "mkdocs_literate_nav.plugin.LiterateNavPlugin.on_nav",
    "مكدوكس_ليتيرات_ناف_بلوجين_مك_دوكس_جلوبير": "mkdocs_literate_nav.plugin.MkDocsGlobber",
    "مكدوكس_ليتيرات_ناف_بلوجين_مك_دوكس_جلوبير_جد_فهرس": "mkdocs_literate_nav.plugin.MkDocsGlobber.find_index",
    "مكدوكس_ليتيرات_ناف_بلوجين_مك_دوكس_جلوبير_جلوب": "mkdocs_literate_nav.plugin.MkDocsGlobber.glob",
    "مكدوكس_ليتيرات_ناف_بلوجين_مك_دوكس_جلوبير_يسدير": "mkdocs_literate_nav.plugin.MkDocsGlobber.isdir",
    "مكدوكس_ليتيرات_ناف_يكسيبتيونس_ليتيرات_ناف_خطأ": "mkdocs_literate_nav.exceptions.LiterateNavError",
}

MKDOCS_LITERATE_NAV_CONSTS = {
    "مكدوكس_ليتيرات_ناف_بارسير_TYPE_تشيكينج": "mkdocs_literate_nav.parser.TYPE_CHECKING",
    "مكدوكس_ليتيرات_ناف_بلوجين_TYPE_تشيكينج": "mkdocs_literate_nav.plugin.TYPE_CHECKING",
}

IMPORT_MODULES = ['mkdocs_literate_nav', 'mkdocs_literate_nav.exceptions', 'mkdocs_literate_nav.parser', 'mkdocs_literate_nav.plugin']
IMPORT_CHECK = r"(?<![\w.])(?:mkdocs_literate_nav)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MKDOCS_LITERATE_NAV_HELP = [
    "# mkdocs_literate_nav - مكتبة mkdocs_literate_nav للغة APL",
]

_MKDOCS_LITERATE_NAV_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mkdocs_literate_nav_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MKDOCS_LITERATE_NAV_CONSTS:
        return MKDOCS_LITERATE_NAV_CONSTS[word]
    if word in MKDOCS_LITERATE_NAV_FUNCS:
        return MKDOCS_LITERATE_NAV_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MKDOCS_LITERATE_NAV_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MKDOCS_LITERATE_NAV_TOKEN.sub(_mkdocs_literate_nav_replace, text)
