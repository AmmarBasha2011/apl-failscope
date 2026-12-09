"""مولّد تلقائياً — مكتبة failscope لـ APL.

مكتبة failscope للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية failscope، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FAILSCOPE_FUNCS = {
    "فيلسكوب_بريبروسيسور_بريبروسيس": "failscope.preprocessor.preprocess",
    "فيلسكوب_بريبروسيسور_بريبروسيسيد_سجل": "failscope.preprocessor.PreprocessedLog",
    "فيلسكوب_بريبروسيسور_جينيرات_فينجيربرينت": "failscope.preprocessor.generate_fingerprint",
    "فيلسكوب_بريبروسيسور_خطأ_فينجيربرينت": "failscope.preprocessor.ErrorFingerprint",
    "فيلسكوب_بريبروسيسور_ستريب_نويس": "failscope.preprocessor.strip_noise",
    "فيلسكوب_بريبروسيسور_سمارت_ترونكات": "failscope.preprocessor.smart_truncate",
    "فيلسكوب_بريبروسيسور_يكستراكت_خطأ_سيجنالس": "failscope.preprocessor.extract_error_signals",
    "فيلسكوب_بلوجين_بيتيست_ادوبتيون": "failscope.plugin.pytest_addoption",
    "فيلسكوب_بلوجين_بيتيست_كونفيجور": "failscope.plugin.pytest_configure",
    "فيلسكوب_بلوجين_فيلسكوب_بلوجين": "failscope.plugin.FailscopePlugin",
    "فيلسكوب_بلوجين_فيلسكوب_بلوجين_بيتيست_تيرمينال_سوماري": "failscope.plugin.FailscopePlugin.pytest_terminal_summary",
    "فيلسكوب_بلوجين_فيلسكوب_بلوجين_بيتيست_رونتيست_ماكيريبورت": "failscope.plugin.FailscopePlugin.pytest_runtest_makereport",
    "فيلسكوب_بلوجين_فيلسكوب_بلوجين_بيتيست_سيسيونفينيش": "failscope.plugin.FailscopePlugin.pytest_sessionfinish",
    "فيلسكوب_ركا_ينجين_LLM_بروفيدير": "failscope.rca_engine.LLMProvider",
    "فيلسكوب_ركا_ينجين_LLM_كلينت": "failscope.rca_engine.LLMClient",
    "فيلسكوب_ركا_ينجين_LLM_كلينت_اكومبليت": "failscope.rca_engine.LLMClient.acomplete",
    "فيلسكوب_ركا_ينجين_LLM_كلينت_كومبليت": "failscope.rca_engine.LLMClient.complete",
    "فيلسكوب_ركا_ينجين_RCA_نتيجة": "failscope.rca_engine.RCAResult",
    "فيلسكوب_ركا_ينجين_دوال_اجينت_RCA": "failscope.rca_engine.DualAgentRCA",
    "فيلسكوب_ركا_ينجين_دوال_اجينت_RCA_اناليز": "failscope.rca_engine.DualAgentRCA.analyze",
    "فيلسكوب_ركا_ينجين_دوال_اجينت_RCA_اناليز_اسينك": "failscope.rca_engine.DualAgentRCA.analyze_async",
    "فيلسكوب_ركا_ينجين_دوال_اجينت_RCA_اناليز_كل": "failscope.rca_engine.DualAgentRCA.analyze_all",
    "فيلسكوب_ركا_ينجين_سيفيريتي": "failscope.rca_engine.Severity",
    "فيلسكوب_ركا_ينجين_وفلين_RCA": "failscope.rca_engine.OfflineRCA",
    "فيلسكوب_ركا_ينجين_وفلين_RCA_اناليز": "failscope.rca_engine.OfflineRCA.analyze",
    "فيلسكوب_ركا_ينجين_وفلين_RCA_اناليز_كل": "failscope.rca_engine.OfflineRCA.analyze_all",
    "فيلسكوب_ريبورتير_جينيرات_هتمل_ريبورت": "failscope.reporter.generate_html_report",
    "فيلسكوب_سانيتيزير_سانيتيز": "failscope.sanitizer.sanitize",
    "فيلسكوب_سانيتيزير_سانيتيز_لوكالس": "failscope.sanitizer.sanitize_locals",
    "فيلسكوب_سانيتيزير_سانيتيزاتيون_نتيجة": "failscope.sanitizer.SanitizationResult",
    "فيلسكوب_ستابيليتي_تيست_ريكورد": "failscope.stability.TestRecord",
    "فيلسكوب_ستابيليتي_تيست_ستابيليتي": "failscope.stability.TestStability",
    "فيلسكوب_ستابيليتي_ستابيليتي_جراد": "failscope.stability.StabilityGrade",
    "فيلسكوب_ستابيليتي_ستابيليتي_سكورير": "failscope.stability.StabilityScorer",
    "فيلسكوب_ستابيليتي_ستابيليتي_سكورير_جلب_سوماري": "failscope.stability.StabilityScorer.get_summary",
    "فيلسكوب_ستابيليتي_ستابيليتي_سكورير_ريكورد": "failscope.stability.StabilityScorer.record",
    "فيلسكوب_ستابيليتي_ستابيليتي_سكورير_سكور": "failscope.stability.StabilityScorer.score",
    "فيلسكوب_ستابيليتي_فلاكينيس_فيرديكت": "failscope.stability.FlakinessVerdict",
}

FAILSCOPE_CONSTS = {
    "فيلسكوب_بريبروسيسور_MAX_LOG_CHARS": "failscope.preprocessor.MAX_LOG_CHARS",
    "فيلسكوب_بريبروسيسور_ترونكاتيون_ماركير": "failscope.preprocessor.TRUNCATION_MARKER",
    "فيلسكوب_ركا_ينجين_LLM_بروفيدير_GROQ": "failscope.rca_engine.LLMProvider.GROQ",
    "فيلسكوب_ركا_ينجين_LLM_بروفيدير_انثروبيك": "failscope.rca_engine.LLMProvider.ANTHROPIC",
    "فيلسكوب_ركا_ينجين_LLM_بروفيدير_وبيني": "failscope.rca_engine.LLMProvider.OPENAI",
    "فيلسكوب_ركا_ينجين_LLM_بروفيدير_ولاما": "failscope.rca_engine.LLMProvider.OLLAMA",
    "فيلسكوب_ركا_ينجين_اناليزير_سيستيم_برومبت": "failscope.rca_engine.ANALYZER_SYSTEM_PROMPT",
    "فيلسكوب_ركا_ينجين_سيفيريتي_HIGH": "failscope.rca_engine.Severity.HIGH",
    "فيلسكوب_ركا_ينجين_سيفيريتي_LOW": "failscope.rca_engine.Severity.LOW",
    "فيلسكوب_ركا_ينجين_سيفيريتي_كريتيكال": "failscope.rca_engine.Severity.CRITICAL",
    "فيلسكوب_ركا_ينجين_سيفيريتي_ميديوم": "failscope.rca_engine.Severity.MEDIUM",
    "فيلسكوب_ركا_ينجين_سينجل_PASS_سيستيم_برومبت": "failscope.rca_engine.SINGLE_PASS_SYSTEM_PROMPT",
    "فيلسكوب_ركا_ينجين_كريتيك_سيستيم_برومبت": "failscope.rca_engine.CRITIC_SYSTEM_PROMPT",
    "فيلسكوب_ستابيليتي_MIN_RUNS_FOR_جرادينج": "failscope.stability.MIN_RUNS_FOR_GRADING",
    "فيلسكوب_ستابيليتي_SLOW_ثريشولد_ABS_MS": "failscope.stability.SLOW_THRESHOLD_ABS_MS",
    "فيلسكوب_ستابيليتي_SLOW_ثريشولد_مولتيبلير": "failscope.stability.SLOW_THRESHOLD_MULTIPLIER",
    "فيلسكوب_ستابيليتي_ستابيليتي_جراد_A": "failscope.stability.StabilityGrade.A",
    "فيلسكوب_ستابيليتي_ستابيليتي_جراد_B": "failscope.stability.StabilityGrade.B",
    "فيلسكوب_ستابيليتي_ستابيليتي_جراد_C": "failscope.stability.StabilityGrade.C",
    "فيلسكوب_ستابيليتي_ستابيليتي_جراد_D": "failscope.stability.StabilityGrade.D",
    "فيلسكوب_ستابيليتي_ستابيليتي_جراد_F": "failscope.stability.StabilityGrade.F",
    "فيلسكوب_ستابيليتي_ستابيليتي_جراد_ونجراديد": "failscope.stability.StabilityGrade.UNGRADED",
    "فيلسكوب_ستابيليتي_ستابيليتي_سكورير_MAX_هيستوري": "failscope.stability.StabilityScorer.MAX_HISTORY",
    "فيلسكوب_ستابيليتي_فلاكينيس_فيرديكت_FLAKY": "failscope.stability.FlakinessVerdict.FLAKY",
    "فيلسكوب_ستابيليتي_فلاكينيس_فيرديكت_ستابل": "failscope.stability.FlakinessVerdict.STABLE",
    "فيلسكوب_ستابيليتي_فلاكينيس_فيرديكت_ميلدلي_FLAKY": "failscope.stability.FlakinessVerdict.MILDLY_FLAKY",
    "فيلسكوب_ستابيليتي_فلاكينيس_فيرديكت_هيغلي_ونستابل": "failscope.stability.FlakinessVerdict.HIGHLY_UNSTABLE",
}

IMPORT_MODULES = ['failscope', 'failscope.plugin', 'failscope.preprocessor', 'failscope.rca_engine', 'failscope.reporter', 'failscope.sanitizer', 'failscope.stability']
IMPORT_CHECK = r"(?<![\w.])(?:failscope)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FAILSCOPE_HELP = [
    "# failscope - مكتبة failscope للغة APL",
]

_FAILSCOPE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _failscope_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FAILSCOPE_CONSTS:
        return FAILSCOPE_CONSTS[word]
    if word in FAILSCOPE_FUNCS:
        return FAILSCOPE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FAILSCOPE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FAILSCOPE_TOKEN.sub(_failscope_replace, text)
