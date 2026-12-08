"""مولّد تلقائياً — مكتبة beancron لـ APL.

مكتبة beancron للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية beancron، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BEANCRON_FUNCS = {
    "بينكرون_إعداد_إعداد": "beancron.config.Config",
    "بينكرون_إعداد_إعداد_خطأ": "beancron.config.ConfigError",
    "بينكرون_إعداد_إعداد_كنون_جوبس": "beancron.config.Config.known_jobs",
    "بينكرون_إعداد_إعداد_كوماند_فور": "beancron.config.Config.command_for",
    "بينكرون_إعداد_افتراضي_مسار": "beancron.config.default_path",
    "بينكرون_إعداد_حمّل": "beancron.config.load",
    "بينكرون_رونير_ستشيدولير": "beancron.runner.Scheduler",
    "بينكرون_رونير_ستشيدولير_بوت_وقت": "beancron.runner.Scheduler.boot_time",
    "بينكرون_رونير_ستشيدولير_تشيك": "beancron.runner.Scheduler.check",
    "بينكرون_رونير_ستشيدولير_تيك": "beancron.runner.Scheduler.tick",
    "بينكرون_رونير_ستشيدولير_دوي": "beancron.runner.Scheduler.due",
    "بينكرون_رونير_ستشيدولير_روس": "beancron.runner.Scheduler.rows",
    "بينكرون_رونير_ستشيدولير_شغّل_نو": "beancron.runner.Scheduler.run_now",
    "بينكرون_رونير_ستشيدولير_ليدجير_مسار": "beancron.runner.Scheduler.ledger_path",
    "بينكرون_رونير_ستشيدولير_نو": "beancron.runner.Scheduler.now",
    "بينكرون_رونير_ستشيدولير_ينفيرونمينت": "beancron.runner.Scheduler.environment",
    "بينكرون_ستشيدول_بعد_لوبس": "beancron.schedule.after_loops",
    "بينكرون_ستشيدول_حمّل": "beancron.schedule.load",
    "بينكرون_ستشيدول_ستشيدول": "beancron.schedule.Schedule",
    "بينكرون_ستشيدول_ستشيدول_جلب": "beancron.schedule.Schedule.get",
    "بينكرون_ستشيدول_ستشيدول_فولويرس": "beancron.schedule.Schedule.followers",
    "بينكرون_ستشيدول_فروم_ديريكتيفيس": "beancron.schedule.from_directives",
    "بينكرون_ستشيدول_ينتري": "beancron.schedule.Entry",
    "بينكرون_ستشيدول_ينتري_تريجير": "beancron.schedule.Entry.trigger",
    "بينكرون_كرون_كرون": "beancron.cron.Cron",
    "بينكرون_كرون_كرون_آخر_ين": "beancron.cron.Cron.last_in",
    "بينكرون_كرون_كرون_التالي_بعد": "beancron.cron.Cron.next_after",
    "بينكرون_كرون_كرون_خطأ": "beancron.cron.CronError",
    "بينكرون_كرون_كرون_مطابقات": "beancron.cron.Cron.matches",
    "بينكرون_كرون_كرون_يوم_مطابقات": "beancron.cron.Cron.day_matches",
    "بينكرون_كلي_مين": "beancron.cli.main",
}

BEANCRON_CONSTS = {
    "بينكرون_إعداد_ENTRY_POINT_GROUP": "beancron.config.ENTRY_POINT_GROUP",
    "بينكرون_رونير_LOCK_FILE": "beancron.runner.LOCK_FILE",
    "بينكرون_رونير_STATE_FILE": "beancron.runner.STATE_FILE",
    "بينكرون_رونير_سوماري_FILE": "beancron.runner.SUMMARY_FILE",
    "بينكرون_ستشيدول_افتراضي_مهلة_دقائق": "beancron.schedule.DEFAULT_TIMEOUT_MINUTES",
    "بينكرون_ستشيدول_خيار_TYPE": "beancron.schedule.OPTION_TYPE",
    "بينكرون_ستشيدول_ستشيدول_TYPE": "beancron.schedule.SCHEDULE_TYPE",
}

IMPORT_MODULES = ['beancron', 'beancron.cli', 'beancron.config', 'beancron.cron', 'beancron.runner', 'beancron.schedule']
IMPORT_CHECK = r"(?<![\w.])(?:beancron)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BEANCRON_HELP = [
    "# beancron - مكتبة beancron للغة APL",
]

_BEANCRON_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _beancron_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BEANCRON_CONSTS:
        return BEANCRON_CONSTS[word]
    if word in BEANCRON_FUNCS:
        return BEANCRON_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BEANCRON_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BEANCRON_TOKEN.sub(_beancron_replace, text)
