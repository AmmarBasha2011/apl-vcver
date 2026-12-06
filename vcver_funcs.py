"""مولّد تلقائياً — مكتبة vcver لـ APL.

مكتبة vcver للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية vcver، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

VCVER_FUNCS = {
    "فكفير_استثناء_فيرسيونير_خطأ": "vcver.exception.VersionerError",
    "فكفير_سكم_أساس_SCM": "vcver.scm.base.SCM",
    "فكفير_سكم_أساس_SCM_جلب_اسم": "vcver.scm.base.SCM.get_name",
    "فكفير_سكم_أساس_SCM_جلب_بروبيرتيس": "vcver.scm.base.SCM.get_properties",
    "فكفير_سكم_أساس_SCM_هل_ريبو": "vcver.scm.base.SCM.is_repo",
    "فكفير_سكم_أساس_يكستراكت_تاج_فيرسيون": "vcver.scm.base.extract_tag_version",
    "فكفير_سكم_جيت_جيت": "vcver.scm.git.Git",
    "فكفير_سكم_جيت_جيت_جلب_بروبيرتيس": "vcver.scm.git.Git.get_properties",
    "فكفير_سكم_جيت_جيت_جلب_لاتيست_فيرسيون_تاج": "vcver.scm.git.Git.get_latest_version_tag",
    "فكفير_سكم_جيت_جيت_كوماند_خطأ": "vcver.scm.git.GitCommandError",
    "فكفير_سكم_جيت_جيت_هل_ريبو": "vcver.scm.git.Git.is_repo",
    "فكفير_سكم_موك_موك_SCM": "vcver.scm.mock.MockSCM",
    "فكفير_سكم_موك_موك_SCM_جلب_بروبيرتيس": "vcver.scm.mock.MockSCM.get_properties",
    "فكفير_سكم_موك_موك_SCM_هل_ريبو": "vcver.scm.mock.MockSCM.is_repo",
    "فكفير_سيتوب_كيوردس_ينتري_بوينت": "vcver.setup_keywords_entry_point",
    "فكفير_فيرسيون_جلب_فيرسيون": "vcver.version.get_version",
    "فكفير_فيرسيون_ديتيرمين_فيرسيون": "vcver.version.determine_version",
    "فكفير_فيرسيون_نص_ماك_نص_بيب_440_كومباتيبل": "vcver.version_string.make_string_pep440_compatible",
}

VCVER_CONSTS = {
    "فكفير_سكم_أساس_افتراضي_TAG_فيرسيون": "vcver.scm.base.DEFAULT_TAG_VERSION",
    "فكفير_سكم_جيت_CMD_LIST_TAGS": "vcver.scm.git.CMD_LIST_TAGS",
    "فكفير_سكم_جيت_CMD_REV_COUNT": "vcver.scm.git.CMD_REV_COUNT",
    "فكفير_سكم_جيت_CMD_REV_LIST": "vcver.scm.git.CMD_REV_LIST",
    "فكفير_سكم_جيت_CMD_SHORT_HASH": "vcver.scm.git.CMD_SHORT_HASH",
    "فكفير_سكم_جيت_CMD_برانتش": "vcver.scm.git.CMD_BRANCH",
    "فكفير_سكم_جيت_CMD_لاتيست_فيرسيون_TAG": "vcver.scm.git.CMD_LATEST_VERSION_TAG",
    "فكفير_سكم_جيت_افتراضي_TAG_فيرسيون": "vcver.scm.git.DEFAULT_TAG_VERSION",
    "فكفير_سكم_جيت_جيت_ريليس_برانتش_REGEX": "vcver.scm.git.Git.RELEASE_BRANCH_REGEX",
    "فكفير_سكم_موك_موك_SCM_ريليس_برانتش_REGEX": "vcver.scm.mock.MockSCM.RELEASE_BRANCH_REGEX",
    "فكفير_فيرسيون_افتراضي_TAG_فيرسيون": "vcver.version.DEFAULT_TAG_VERSION",
    "فكفير_فيرسيون_ريليس_فورمات": "vcver.version.RELEASE_FORMAT",
    "فكفير_فيرسيون_فورمات": "vcver.version.FORMAT",
}

IMPORT_MODULES = ['vcver', 'vcver.exception', 'vcver.scm.base', 'vcver.scm.git', 'vcver.scm.mock', 'vcver.version', 'vcver.version_string']
IMPORT_CHECK = r"(?<![\w.])(?:vcver)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

VCVER_HELP = [
    "# vcver - مكتبة vcver للغة APL",
]

_VCVER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _vcver_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in VCVER_CONSTS:
        return VCVER_CONSTS[word]
    if word in VCVER_FUNCS:
        return VCVER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def VCVER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _VCVER_TOKEN.sub(_vcver_replace, text)
