Last updated: 2026-12-08

# مكتبة beancron للغة APL

مكتبة beancron للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `beancron`.

## التثبيت

```
عمار مكتبة تحميل beancron
```

أو من داخل مشروعك:

```apl
استورد beancron
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `beancron`، فلازم تكون متسطبة:

```
pip install beancron
```

## الكلمات اللي بتضيفها

**38 عنصراً عربياً** (الدوال: 31، الثوابت: 7).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بينكرون_إعداد_إعداد` | `beancron.config.Config` | دالة |
| `بينكرون_إعداد_إعداد_خطأ` | `beancron.config.ConfigError` | دالة |
| `بينكرون_إعداد_إعداد_كنون_جوبس` | `beancron.config.Config.known_jobs` | دالة |
| `بينكرون_إعداد_إعداد_كوماند_فور` | `beancron.config.Config.command_for` | دالة |
| `بينكرون_إعداد_افتراضي_مسار` | `beancron.config.default_path` | دالة |
| `بينكرون_إعداد_حمّل` | `beancron.config.load` | دالة |
| `بينكرون_رونير_ستشيدولير` | `beancron.runner.Scheduler` | دالة |
| `بينكرون_رونير_ستشيدولير_بوت_وقت` | `beancron.runner.Scheduler.boot_time` | دالة |
| `بينكرون_رونير_ستشيدولير_تشيك` | `beancron.runner.Scheduler.check` | دالة |
| `بينكرون_رونير_ستشيدولير_تيك` | `beancron.runner.Scheduler.tick` | دالة |
| `بينكرون_رونير_ستشيدولير_دوي` | `beancron.runner.Scheduler.due` | دالة |
| `بينكرون_رونير_ستشيدولير_روس` | `beancron.runner.Scheduler.rows` | دالة |
| `بينكرون_رونير_ستشيدولير_شغّل_نو` | `beancron.runner.Scheduler.run_now` | دالة |
| `بينكرون_رونير_ستشيدولير_ليدجير_مسار` | `beancron.runner.Scheduler.ledger_path` | دالة |
| `بينكرون_رونير_ستشيدولير_نو` | `beancron.runner.Scheduler.now` | دالة |
| `بينكرون_رونير_ستشيدولير_ينفيرونمينت` | `beancron.runner.Scheduler.environment` | دالة |
| `بينكرون_ستشيدول_بعد_لوبس` | `beancron.schedule.after_loops` | دالة |
| `بينكرون_ستشيدول_حمّل` | `beancron.schedule.load` | دالة |
| `بينكرون_ستشيدول_ستشيدول` | `beancron.schedule.Schedule` | دالة |
| `بينكرون_ستشيدول_ستشيدول_جلب` | `beancron.schedule.Schedule.get` | دالة |
| `بينكرون_ستشيدول_ستشيدول_فولويرس` | `beancron.schedule.Schedule.followers` | دالة |
| `بينكرون_ستشيدول_فروم_ديريكتيفيس` | `beancron.schedule.from_directives` | دالة |
| `بينكرون_ستشيدول_ينتري` | `beancron.schedule.Entry` | دالة |
| `بينكرون_ستشيدول_ينتري_تريجير` | `beancron.schedule.Entry.trigger` | دالة |
| `بينكرون_كرون_كرون` | `beancron.cron.Cron` | دالة |
| `بينكرون_كرون_كرون_آخر_ين` | `beancron.cron.Cron.last_in` | دالة |
| `بينكرون_كرون_كرون_التالي_بعد` | `beancron.cron.Cron.next_after` | دالة |
| `بينكرون_كرون_كرون_خطأ` | `beancron.cron.CronError` | دالة |
| `بينكرون_كرون_كرون_مطابقات` | `beancron.cron.Cron.matches` | دالة |
| `بينكرون_كرون_كرون_يوم_مطابقات` | `beancron.cron.Cron.day_matches` | دالة |
| `بينكرون_كلي_مين` | `beancron.cli.main` | دالة |
| `بينكرون_إعداد_ENTRY_POINT_GROUP` | `beancron.config.ENTRY_POINT_GROUP` | ثابت |
| `بينكرون_رونير_LOCK_FILE` | `beancron.runner.LOCK_FILE` | ثابت |
| `بينكرون_رونير_STATE_FILE` | `beancron.runner.STATE_FILE` | ثابت |
| `بينكرون_رونير_سوماري_FILE` | `beancron.runner.SUMMARY_FILE` | ثابت |
| `بينكرون_ستشيدول_افتراضي_مهلة_دقائق` | `beancron.schedule.DEFAULT_TIMEOUT_MINUTES` | ثابت |
| `بينكرون_ستشيدول_خيار_TYPE` | `beancron.schedule.OPTION_TYPE` | ثابت |
| `بينكرون_ستشيدول_ستشيدول_TYPE` | `beancron.schedule.SCHEDULE_TYPE` | ثابت |
