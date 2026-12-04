"""مولّد تلقائياً — مكتبة readerwriterlock لـ APL.

مكتبة readerwriterlock للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية readerwriterlock، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

READERWRITERLOCK_FUNCS = {
    "ريديروريتيرلوك_رولوك_RW_قفل_اقرأ": "readerwriterlock.rwlock.RWLockRead",
    "ريديروريتيرلوك_رولوك_RW_قفل_اقرأ_D": "readerwriterlock.rwlock.RWLockReadD",
    "ريديروريتيرلوك_رولوك_RW_قفل_اقرأ_D_جين_رلوك": "readerwriterlock.rwlock.RWLockReadD.gen_rlock",
    "ريديروريتيرلوك_رولوك_RW_قفل_اقرأ_D_جين_ولوك": "readerwriterlock.rwlock.RWLockReadD.gen_wlock",
    "ريديروريتيرلوك_رولوك_RW_قفل_اقرأ_جين_رلوك": "readerwriterlock.rwlock.RWLockRead.gen_rlock",
    "ريديروريتيرلوك_رولوك_RW_قفل_اقرأ_جين_ولوك": "readerwriterlock.rwlock.RWLockRead.gen_wlock",
    "ريديروريتيرلوك_رولوك_RW_قفل_اكتب": "readerwriterlock.rwlock.RWLockWrite",
    "ريديروريتيرلوك_رولوك_RW_قفل_اكتب_D": "readerwriterlock.rwlock.RWLockWriteD",
    "ريديروريتيرلوك_رولوك_RW_قفل_اكتب_D_جين_رلوك": "readerwriterlock.rwlock.RWLockWriteD.gen_rlock",
    "ريديروريتيرلوك_رولوك_RW_قفل_اكتب_D_جين_ولوك": "readerwriterlock.rwlock.RWLockWriteD.gen_wlock",
    "ريديروريتيرلوك_رولوك_RW_قفل_اكتب_جين_رلوك": "readerwriterlock.rwlock.RWLockWrite.gen_rlock",
    "ريديروريتيرلوك_رولوك_RW_قفل_اكتب_جين_ولوك": "readerwriterlock.rwlock.RWLockWrite.gen_wlock",
    "ريديروريتيرلوك_رولوك_RW_قفل_فير": "readerwriterlock.rwlock.RWLockFair",
    "ريديروريتيرلوك_رولوك_RW_قفل_فير_D": "readerwriterlock.rwlock.RWLockFairD",
    "ريديروريتيرلوك_رولوك_RW_قفل_فير_D_جين_رلوك": "readerwriterlock.rwlock.RWLockFairD.gen_rlock",
    "ريديروريتيرلوك_رولوك_RW_قفل_فير_D_جين_ولوك": "readerwriterlock.rwlock.RWLockFairD.gen_wlock",
    "ريديروريتيرلوك_رولوك_RW_قفل_فير_جين_رلوك": "readerwriterlock.rwlock.RWLockFair.gen_rlock",
    "ريديروريتيرلوك_رولوك_RW_قفل_فير_جين_ولوك": "readerwriterlock.rwlock.RWLockFair.gen_wlock",
    "ريديروريتيرلوك_رولوك_RW_لوكابل": "readerwriterlock.rwlock.RWLockable",
    "ريديروريتيرلوك_رولوك_RW_لوكابل_D": "readerwriterlock.rwlock.RWLockableD",
    "ريديروريتيرلوك_رولوك_RW_لوكابل_D_جين_رلوك": "readerwriterlock.rwlock.RWLockableD.gen_rlock",
    "ريديروريتيرلوك_رولوك_RW_لوكابل_D_جين_ولوك": "readerwriterlock.rwlock.RWLockableD.gen_wlock",
    "ريديروريتيرلوك_رولوك_RW_لوكابل_جين_رلوك": "readerwriterlock.rwlock.RWLockable.gen_rlock",
    "ريديروريتيرلوك_رولوك_RW_لوكابل_جين_ولوك": "readerwriterlock.rwlock.RWLockable.gen_wlock",
    "ريديروريتيرلوك_رولوك_اسينك_RW_قفل_اقرأ": "readerwriterlock.rwlock_async.RWLockRead",
    "ريديروريتيرلوك_رولوك_اسينك_RW_قفل_اقرأ_D": "readerwriterlock.rwlock_async.RWLockReadD",
    "ريديروريتيرلوك_رولوك_اسينك_RW_قفل_اقرأ_D_جين_رلوك": "readerwriterlock.rwlock_async.RWLockReadD.gen_rlock",
    "ريديروريتيرلوك_رولوك_اسينك_RW_قفل_اقرأ_D_جين_ولوك": "readerwriterlock.rwlock_async.RWLockReadD.gen_wlock",
    "ريديروريتيرلوك_رولوك_اسينك_RW_قفل_اقرأ_جين_رلوك": "readerwriterlock.rwlock_async.RWLockRead.gen_rlock",
    "ريديروريتيرلوك_رولوك_اسينك_RW_قفل_اقرأ_جين_ولوك": "readerwriterlock.rwlock_async.RWLockRead.gen_wlock",
    "ريديروريتيرلوك_رولوك_اسينك_RW_قفل_اكتب": "readerwriterlock.rwlock_async.RWLockWrite",
    "ريديروريتيرلوك_رولوك_اسينك_RW_قفل_اكتب_D": "readerwriterlock.rwlock_async.RWLockWriteD",
    "ريديروريتيرلوك_رولوك_اسينك_RW_قفل_اكتب_D_جين_رلوك": "readerwriterlock.rwlock_async.RWLockWriteD.gen_rlock",
    "ريديروريتيرلوك_رولوك_اسينك_RW_قفل_اكتب_D_جين_ولوك": "readerwriterlock.rwlock_async.RWLockWriteD.gen_wlock",
    "ريديروريتيرلوك_رولوك_اسينك_RW_قفل_اكتب_جين_رلوك": "readerwriterlock.rwlock_async.RWLockWrite.gen_rlock",
    "ريديروريتيرلوك_رولوك_اسينك_RW_قفل_اكتب_جين_ولوك": "readerwriterlock.rwlock_async.RWLockWrite.gen_wlock",
    "ريديروريتيرلوك_رولوك_اسينك_RW_قفل_فير": "readerwriterlock.rwlock_async.RWLockFair",
    "ريديروريتيرلوك_رولوك_اسينك_RW_قفل_فير_D": "readerwriterlock.rwlock_async.RWLockFairD",
    "ريديروريتيرلوك_رولوك_اسينك_RW_قفل_فير_D_جين_رلوك": "readerwriterlock.rwlock_async.RWLockFairD.gen_rlock",
    "ريديروريتيرلوك_رولوك_اسينك_RW_قفل_فير_D_جين_ولوك": "readerwriterlock.rwlock_async.RWLockFairD.gen_wlock",
    "ريديروريتيرلوك_رولوك_اسينك_RW_قفل_فير_جين_رلوك": "readerwriterlock.rwlock_async.RWLockFair.gen_rlock",
    "ريديروريتيرلوك_رولوك_اسينك_RW_قفل_فير_جين_ولوك": "readerwriterlock.rwlock_async.RWLockFair.gen_wlock",
    "ريديروريتيرلوك_رولوك_اسينك_RW_لوكابل": "readerwriterlock.rwlock_async.RWLockable",
    "ريديروريتيرلوك_رولوك_اسينك_RW_لوكابل_D": "readerwriterlock.rwlock_async.RWLockableD",
    "ريديروريتيرلوك_رولوك_اسينك_RW_لوكابل_D_جين_رلوك": "readerwriterlock.rwlock_async.RWLockableD.gen_rlock",
    "ريديروريتيرلوك_رولوك_اسينك_RW_لوكابل_D_جين_ولوك": "readerwriterlock.rwlock_async.RWLockableD.gen_wlock",
    "ريديروريتيرلوك_رولوك_اسينك_RW_لوكابل_جين_رلوك": "readerwriterlock.rwlock_async.RWLockable.gen_rlock",
    "ريديروريتيرلوك_رولوك_اسينك_RW_لوكابل_جين_ولوك": "readerwriterlock.rwlock_async.RWLockable.gen_wlock",
    "ريديروريتيرلوك_رولوك_اسينك_لوكابل": "readerwriterlock.rwlock_async.Lockable",
    "ريديروريتيرلوك_رولوك_اسينك_لوكابل_D": "readerwriterlock.rwlock_async.LockableD",
    "ريديروريتيرلوك_رولوك_اسينك_لوكابل_D_دونجراد": "readerwriterlock.rwlock_async.LockableD.downgrade",
    "ريديروريتيرلوك_رولوك_اسينك_لوكابل_اكوير": "readerwriterlock.rwlock_async.Lockable.acquire",
    "ريديروريتيرلوك_رولوك_اسينك_لوكابل_ريليس": "readerwriterlock.rwlock_async.Lockable.release",
    "ريديروريتيرلوك_رولوك_اسينك_لوكابل_لوكيد": "readerwriterlock.rwlock_async.Lockable.locked",
    "ريديروريتيرلوك_رولوك_لوكابل": "readerwriterlock.rwlock.Lockable",
    "ريديروريتيرلوك_رولوك_لوكابل_D": "readerwriterlock.rwlock.LockableD",
    "ريديروريتيرلوك_رولوك_لوكابل_D_دونجراد": "readerwriterlock.rwlock.LockableD.downgrade",
    "ريديروريتيرلوك_رولوك_لوكابل_اكوير": "readerwriterlock.rwlock.Lockable.acquire",
    "ريديروريتيرلوك_رولوك_لوكابل_ريليس": "readerwriterlock.rwlock.Lockable.release",
    "ريديروريتيرلوك_رولوك_لوكابل_لوكيد": "readerwriterlock.rwlock.Lockable.locked",
}

READERWRITERLOCK_CONSTS = {
    "ريديروريتيرلوك_رولوك_اسينك_ريليس_ERR_MSG": "readerwriterlock.rwlock_async.RELEASE_ERR_MSG",
    "ريديروريتيرلوك_رولوك_ريليس_ERR_MSG": "readerwriterlock.rwlock.RELEASE_ERR_MSG",
}

IMPORT_MODULES = ['readerwriterlock', 'readerwriterlock.rwlock', 'readerwriterlock.rwlock_async']
IMPORT_CHECK = r"(?<![\w.])(?:readerwriterlock)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

READERWRITERLOCK_HELP = [
    "# readerwriterlock - مكتبة readerwriterlock للغة APL",
]

_READERWRITERLOCK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _readerwriterlock_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in READERWRITERLOCK_CONSTS:
        return READERWRITERLOCK_CONSTS[word]
    if word in READERWRITERLOCK_FUNCS:
        return READERWRITERLOCK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def READERWRITERLOCK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _READERWRITERLOCK_TOKEN.sub(_readerwriterlock_replace, text)
