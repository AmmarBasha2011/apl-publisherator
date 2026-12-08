"""مولّد تلقائياً — مكتبة publisherator لـ APL.

مكتبة publisherator للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية publisherator، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PUBLISHERATOR_FUNCS = {
    "بوبليشيراتور_بوبليشير_بوبليش_خطأ": "publisherator.publisher.PublishError",
    "بوبليشيراتور_بوبليشير_بوبليشير": "publisherator.publisher.Publisher",
    "بوبليشيراتور_بوبليشير_بوبليشير_بوبليش": "publisherator.publisher.Publisher.publish",
    "بوبليشيراتور_بوبليشير_بوبليشير_بومب_فيرسيون": "publisherator.publisher.Publisher.bump_version",
    "بوبليشيراتور_بوبليشير_بوبليشير_بويلد_باكاج": "publisherator.publisher.Publisher.build_package",
    "بوبليشيراتور_بوبليشير_بوبليشير_تشيك_جيت_ريموت": "publisherator.publisher.Publisher.check_git_remote",
    "بوبليشيراتور_بوبليشير_بوبليشير_تشيك_جيت_كلين": "publisherator.publisher.Publisher.check_git_clean",
    "بوبليشيراتور_بوبليشير_بوبليشير_جلب_كورينت_فيرسيون": "publisherator.publisher.Publisher.get_current_version",
    "بوبليشيراتور_بوبليشير_بوبليشير_جيت_بوش": "publisherator.publisher.Publisher.git_push",
    "بوبليشيراتور_بوبليشير_بوبليشير_جيت_كوميت_اند_تاج": "publisherator.publisher.Publisher.git_commit_and_tag",
    "بوبليشيراتور_بوبليشير_بوبليشير_حدّث_فيرسيون_فيليس": "publisherator.publisher.Publisher.update_version_files",
    "بوبليشيراتور_بوبليشير_بوبليشير_رولباك_جيت": "publisherator.publisher.Publisher.rollback_git",
    "بوبليشيراتور_بوبليشير_بوبليشير_كلين_ديست": "publisherator.publisher.Publisher.clean_dist",
    "بوبليشيراتور_بوبليشير_بوبليشير_وبلود_إلى_بيبي": "publisherator.publisher.Publisher.upload_to_pypi",
    "بوبليشيراتور_كلي_مين": "publisherator.cli.main",
}

PUBLISHERATOR_CONSTS = {
}

IMPORT_MODULES = ['publisherator', 'publisherator.cli', 'publisherator.publisher']
IMPORT_CHECK = r"(?<![\w.])(?:publisherator)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PUBLISHERATOR_HELP = [
    "# publisherator - مكتبة publisherator للغة APL",
]

_PUBLISHERATOR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _publisherator_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PUBLISHERATOR_CONSTS:
        return PUBLISHERATOR_CONSTS[word]
    if word in PUBLISHERATOR_FUNCS:
        return PUBLISHERATOR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PUBLISHERATOR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PUBLISHERATOR_TOKEN.sub(_publisherator_replace, text)
