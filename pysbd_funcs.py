"""مولّد تلقائياً — مكتبة pysbd لـ APL.

مكتبة benchmarks للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية benchmarks، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYSBD_FUNCS = {
    "بينتشماركس_بينتشمارك_بارس_ارجس": "benchmarks.benchmark.parse_args",
    "بينتشماركس_بينتشمارك_بيبينف_بينتشمارك": "benchmarks.benchmark.PipenvBenchmark",
    "بينتشماركس_بينتشمارك_بيبينف_بينتشمارك_اكتب_جسون_ريسولتس": "benchmarks.benchmark.PipenvBenchmark.write_json_results",
    "بينتشماركس_بينتشمارك_بيبينف_بينتشمارك_بينتشمارك_أضف_باكاج": "benchmarks.benchmark.PipenvBenchmark.benchmark_add_package",
    "بينتشماركس_بينتشمارك_بيبينف_بينتشمارك_بينتشمارك_تولينج": "benchmarks.benchmark.PipenvBenchmark.benchmark_tooling",
    "بينتشماركس_بينتشمارك_بيبينف_بينتشمارك_بينتشمارك_حدّث": "benchmarks.benchmark.PipenvBenchmark.benchmark_update",
    "بينتشماركس_بينتشمارك_بيبينف_بينتشمارك_بينتشمارك_قفل": "benchmarks.benchmark.PipenvBenchmark.benchmark_lock",
    "بينتشماركس_بينتشمارك_بيبينف_بينتشمارك_بينتشمارك_يمبورت": "benchmarks.benchmark.PipenvBenchmark.benchmark_import",
    "بينتشماركس_بينتشمارك_بيبينف_بينتشمارك_بينتشمارك_ينستال": "benchmarks.benchmark.PipenvBenchmark.benchmark_install",
    "بينتشماركس_بينتشمارك_بيبينف_بينتشمارك_جلب_بيبينف_فيرسيون": "benchmarks.benchmark.PipenvBenchmark.get_pipenv_version",
    "بينتشماركس_بينتشمارك_بيبينف_بينتشمارك_جينيرات_إحصاءات": "benchmarks.benchmark.PipenvBenchmark.generate_stats",
    "بينتشماركس_بينتشمارك_بيبينف_بينتشمارك_سيتوب_ريكويريمينتس": "benchmarks.benchmark.PipenvBenchmark.setup_requirements",
    "بينتشماركس_بينتشمارك_بيبينف_بينتشمارك_شغّل_تيميد_كوماند": "benchmarks.benchmark.PipenvBenchmark.run_timed_command",
    "بينتشماركس_بينتشمارك_بيبينف_بينتشمارك_شغّل_فول_بينتشمارك": "benchmarks.benchmark.PipenvBenchmark.run_full_benchmark",
    "بينتشماركس_بينتشمارك_بيبينف_بينتشمارك_شغّل_وبيراتيون": "benchmarks.benchmark.PipenvBenchmark.run_operation",
    "بينتشماركس_بينتشمارك_بيبينف_بينتشمارك_كلين_ذاكرة_مؤقتة": "benchmarks.benchmark.PipenvBenchmark.clean_cache",
    "بينتشماركس_بينتشمارك_بيبينف_بينتشمارك_كلين_فينف": "benchmarks.benchmark.PipenvBenchmark.clean_venv",
    "بينتشماركس_بينتشمارك_بيبينف_بينتشمارك_كلين_قفل": "benchmarks.benchmark.PipenvBenchmark.clean_lock",
    "بينتشماركس_بينتشمارك_بيبينف_بينتشمارك_كونفيجور_باكيند": "benchmarks.benchmark.PipenvBenchmark.configure_backend",
    "بينتشماركس_بينتشمارك_تيمينج_ريكورد": "benchmarks.benchmark.TimingRecord",
    "بينتشماركس_بينتشمارك_تيمينج_ريكورد_تيمينج_سطر": "benchmarks.benchmark.TimingRecord.timing_line",
    "بينتشماركس_بينتشمارك_تيمينج_ريكورد_تيمينج_قيم": "benchmarks.benchmark.TimingRecord.timing_values",
    "بينتشماركس_بينتشمارك_رونير_سوماري": "benchmarks.benchmark.runner_summary",
    "بينتشماركس_بينتشمارك_رونير_معلومات": "benchmarks.benchmark.runner_info",
    "بينتشماركس_بينتشمارك_سوبروسيس_ينف": "benchmarks.benchmark.subprocess_env",
    "بينتشماركس_بينتشمارك_مين": "benchmarks.benchmark.main",
}

PYSBD_CONSTS = {
    "بينتشماركس_بينتشمارك_افتراضي_باكيند": "benchmarks.benchmark.DEFAULT_BACKEND",
}

IMPORT_MODULES = ['benchmarks', 'benchmarks.benchmark']
IMPORT_CHECK = r"(?<![\w.])(?:benchmarks)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYSBD_HELP = [
    "# pysbd - مكتبة benchmarks للغة APL",
]

_PYSBD_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pysbd_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYSBD_CONSTS:
        return PYSBD_CONSTS[word]
    if word in PYSBD_FUNCS:
        return PYSBD_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYSBD_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYSBD_TOKEN.sub(_pysbd_replace, text)
