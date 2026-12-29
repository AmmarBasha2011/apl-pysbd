Last updated: 2026-12-04

# مكتبة pysbd للغة APL

مكتبة benchmarks للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `benchmarks`.

## التثبيت

```
عمار مكتبة تحميل pysbd
```

أو من داخل مشروعك:

```apl
استورد benchmarks
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `benchmarks`، فلازم تكون متسطبة:

```
pip install pysbd
```

## الكلمات اللي بتضيفها

**27 عنصراً عربياً** (الدوال: 26، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بينتشماركس_بينتشمارك_بارس_ارجس` | `benchmarks.benchmark.parse_args` | دالة |
| `بينتشماركس_بينتشمارك_بيبينف_بينتشمارك` | `benchmarks.benchmark.PipenvBenchmark` | دالة |
| `بينتشماركس_بينتشمارك_بيبينف_بينتشمارك_اكتب_جسون_ريسولتس` | `benchmarks.benchmark.PipenvBenchmark.write_json_results` | دالة |
| `بينتشماركس_بينتشمارك_بيبينف_بينتشمارك_بينتشمارك_أضف_باكاج` | `benchmarks.benchmark.PipenvBenchmark.benchmark_add_package` | دالة |
| `بينتشماركس_بينتشمارك_بيبينف_بينتشمارك_بينتشمارك_تولينج` | `benchmarks.benchmark.PipenvBenchmark.benchmark_tooling` | دالة |
| `بينتشماركس_بينتشمارك_بيبينف_بينتشمارك_بينتشمارك_حدّث` | `benchmarks.benchmark.PipenvBenchmark.benchmark_update` | دالة |
| `بينتشماركس_بينتشمارك_بيبينف_بينتشمارك_بينتشمارك_قفل` | `benchmarks.benchmark.PipenvBenchmark.benchmark_lock` | دالة |
| `بينتشماركس_بينتشمارك_بيبينف_بينتشمارك_بينتشمارك_يمبورت` | `benchmarks.benchmark.PipenvBenchmark.benchmark_import` | دالة |
| `بينتشماركس_بينتشمارك_بيبينف_بينتشمارك_بينتشمارك_ينستال` | `benchmarks.benchmark.PipenvBenchmark.benchmark_install` | دالة |
| `بينتشماركس_بينتشمارك_بيبينف_بينتشمارك_جلب_بيبينف_فيرسيون` | `benchmarks.benchmark.PipenvBenchmark.get_pipenv_version` | دالة |
| `بينتشماركس_بينتشمارك_بيبينف_بينتشمارك_جينيرات_إحصاءات` | `benchmarks.benchmark.PipenvBenchmark.generate_stats` | دالة |
| `بينتشماركس_بينتشمارك_بيبينف_بينتشمارك_سيتوب_ريكويريمينتس` | `benchmarks.benchmark.PipenvBenchmark.setup_requirements` | دالة |
| `بينتشماركس_بينتشمارك_بيبينف_بينتشمارك_شغّل_تيميد_كوماند` | `benchmarks.benchmark.PipenvBenchmark.run_timed_command` | دالة |
| `بينتشماركس_بينتشمارك_بيبينف_بينتشمارك_شغّل_فول_بينتشمارك` | `benchmarks.benchmark.PipenvBenchmark.run_full_benchmark` | دالة |
| `بينتشماركس_بينتشمارك_بيبينف_بينتشمارك_شغّل_وبيراتيون` | `benchmarks.benchmark.PipenvBenchmark.run_operation` | دالة |
| `بينتشماركس_بينتشمارك_بيبينف_بينتشمارك_كلين_ذاكرة_مؤقتة` | `benchmarks.benchmark.PipenvBenchmark.clean_cache` | دالة |
| `بينتشماركس_بينتشمارك_بيبينف_بينتشمارك_كلين_فينف` | `benchmarks.benchmark.PipenvBenchmark.clean_venv` | دالة |
| `بينتشماركس_بينتشمارك_بيبينف_بينتشمارك_كلين_قفل` | `benchmarks.benchmark.PipenvBenchmark.clean_lock` | دالة |
| `بينتشماركس_بينتشمارك_بيبينف_بينتشمارك_كونفيجور_باكيند` | `benchmarks.benchmark.PipenvBenchmark.configure_backend` | دالة |
| `بينتشماركس_بينتشمارك_تيمينج_ريكورد` | `benchmarks.benchmark.TimingRecord` | دالة |
| `بينتشماركس_بينتشمارك_تيمينج_ريكورد_تيمينج_سطر` | `benchmarks.benchmark.TimingRecord.timing_line` | دالة |
| `بينتشماركس_بينتشمارك_تيمينج_ريكورد_تيمينج_قيم` | `benchmarks.benchmark.TimingRecord.timing_values` | دالة |
| `بينتشماركس_بينتشمارك_رونير_سوماري` | `benchmarks.benchmark.runner_summary` | دالة |
| `بينتشماركس_بينتشمارك_رونير_معلومات` | `benchmarks.benchmark.runner_info` | دالة |
| `بينتشماركس_بينتشمارك_سوبروسيس_ينف` | `benchmarks.benchmark.subprocess_env` | دالة |
| `بينتشماركس_بينتشمارك_مين` | `benchmarks.benchmark.main` | دالة |
| `بينتشماركس_بينتشمارك_افتراضي_باكيند` | `benchmarks.benchmark.DEFAULT_BACKEND` | ثابت |
