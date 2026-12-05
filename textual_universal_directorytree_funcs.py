"""مولّد تلقائياً — مكتبة textual_universal_directorytree لـ APL.

مكتبة textual_universal_directorytree للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية textual_universal_directorytree، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TEXTUAL_UNIVERSAL_DIRECTORYTREE_FUNCS = {
    "تيكستوال_ونيفيرسال_ديريكتوريتري_اب_كلي": "textual_universal_directorytree.app.cli",
    "تيكستوال_ونيفيرسال_ديريكتوريتري_اب_ونيفيرسال_ديريكتوري_تري_اب": "textual_universal_directorytree.app.UniversalDirectoryTreeApp",
    "تيكستوال_ونيفيرسال_ديريكتوريتري_اب_ونيفيرسال_ديريكتوري_تري_اب_كومبوس": "textual_universal_directorytree.app.UniversalDirectoryTreeApp.compose",
    "تيكستوال_ونيفيرسال_ديريكتوريتري_اب_ونيفيرسال_ديريكتوري_تري_اب_هاندل_ملف_سيليكتيد": "textual_universal_directorytree.app.UniversalDirectoryTreeApp.handle_file_selected",
    "تيكستوال_ونيفيرسال_ديريكتوريتري_التيرنات_باثس_SFTP_تيكستوال_مسار": "textual_universal_directorytree.alternate_paths.SFTPTextualPath",
    "تيكستوال_ونيفيرسال_ديريكتوريتري_التيرنات_باثس_S_3_تيكستوال_مسار": "textual_universal_directorytree.alternate_paths.S3TextualPath",
    "تيكستوال_ونيفيرسال_ديريكتوريتري_التيرنات_باثس_جيت_هوب_تيكستوال_مسار": "textual_universal_directorytree.alternate_paths.GitHubTextualPath",
    "تيكستوال_ونيفيرسال_ديريكتوريتري_التيرنات_باثس_جيت_هوب_تيكستوال_مسار_هاندل_جيثوب_ورل": "textual_universal_directorytree.alternate_paths.GitHubTextualPath.handle_github_url",
    "تيكستوال_ونيفيرسال_ديريكتوريتري_وتيلس_هل_ريموت_مسار": "textual_universal_directorytree.utils.is_remote_path",
    "تيكستوال_ونيفيرسال_ديريكتوريتري_وتيلس_هل_لوكال_مسار": "textual_universal_directorytree.utils.is_local_path",
    "تيكستوال_ونيفيرسال_ديريكتوريتري_ونيفيرسال_ديريكتوري_تري_ونيفيرسال_ديريكتوري_تري": "textual_universal_directorytree.universal_directory_tree.UniversalDirectoryTree",
}

TEXTUAL_UNIVERSAL_DIRECTORYTREE_CONSTS = {
    "تيكستوال_ونيفيرسال_ديريكتوريتري_اب_ونيفيرسال_ديريكتوري_تري_اب_CSS": "textual_universal_directorytree.app.UniversalDirectoryTreeApp.CSS",
    "تيكستوال_ونيفيرسال_ديريكتوريتري_اب_ونيفيرسال_ديريكتوري_تري_اب_TITLE": "textual_universal_directorytree.app.UniversalDirectoryTreeApp.TITLE",
}

IMPORT_MODULES = ['textual_universal_directorytree', 'textual_universal_directorytree.alternate_paths', 'textual_universal_directorytree.app', 'textual_universal_directorytree.universal_directory_tree', 'textual_universal_directorytree.utils']
IMPORT_CHECK = r"(?<![\w.])(?:textual_universal_directorytree)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TEXTUAL_UNIVERSAL_DIRECTORYTREE_HELP = [
    "# textual_universal_directorytree - مكتبة textual_universal_directorytree للغة APL",
]

_TEXTUAL_UNIVERSAL_DIRECTORYTREE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _textual_universal_directorytree_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TEXTUAL_UNIVERSAL_DIRECTORYTREE_CONSTS:
        return TEXTUAL_UNIVERSAL_DIRECTORYTREE_CONSTS[word]
    if word in TEXTUAL_UNIVERSAL_DIRECTORYTREE_FUNCS:
        return TEXTUAL_UNIVERSAL_DIRECTORYTREE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TEXTUAL_UNIVERSAL_DIRECTORYTREE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TEXTUAL_UNIVERSAL_DIRECTORYTREE_TOKEN.sub(_textual_universal_directorytree_replace, text)
