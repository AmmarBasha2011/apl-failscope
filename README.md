Last updated: 2026-12-09

# مكتبة failscope للغة APL

مكتبة failscope للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `failscope`.

## التثبيت

```
عمار مكتبة تحميل failscope
```

أو من داخل مشروعك:

```apl
استورد failscope
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `failscope`، فلازم تكون متسطبة:

```
pip install failscope
```

## الكلمات اللي بتضيفها

**65 عنصراً عربياً** (الدوال: 38، الثوابت: 27).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فيلسكوب_بريبروسيسور_بريبروسيس` | `failscope.preprocessor.preprocess` | دالة |
| `فيلسكوب_بريبروسيسور_بريبروسيسيد_سجل` | `failscope.preprocessor.PreprocessedLog` | دالة |
| `فيلسكوب_بريبروسيسور_جينيرات_فينجيربرينت` | `failscope.preprocessor.generate_fingerprint` | دالة |
| `فيلسكوب_بريبروسيسور_خطأ_فينجيربرينت` | `failscope.preprocessor.ErrorFingerprint` | دالة |
| `فيلسكوب_بريبروسيسور_ستريب_نويس` | `failscope.preprocessor.strip_noise` | دالة |
| `فيلسكوب_بريبروسيسور_سمارت_ترونكات` | `failscope.preprocessor.smart_truncate` | دالة |
| `فيلسكوب_بريبروسيسور_يكستراكت_خطأ_سيجنالس` | `failscope.preprocessor.extract_error_signals` | دالة |
| `فيلسكوب_بلوجين_بيتيست_ادوبتيون` | `failscope.plugin.pytest_addoption` | دالة |
| `فيلسكوب_بلوجين_بيتيست_كونفيجور` | `failscope.plugin.pytest_configure` | دالة |
| `فيلسكوب_بلوجين_فيلسكوب_بلوجين` | `failscope.plugin.FailscopePlugin` | دالة |
| `فيلسكوب_بلوجين_فيلسكوب_بلوجين_بيتيست_تيرمينال_سوماري` | `failscope.plugin.FailscopePlugin.pytest_terminal_summary` | دالة |
| `فيلسكوب_بلوجين_فيلسكوب_بلوجين_بيتيست_رونتيست_ماكيريبورت` | `failscope.plugin.FailscopePlugin.pytest_runtest_makereport` | دالة |
| `فيلسكوب_بلوجين_فيلسكوب_بلوجين_بيتيست_سيسيونفينيش` | `failscope.plugin.FailscopePlugin.pytest_sessionfinish` | دالة |
| `فيلسكوب_ركا_ينجين_LLM_بروفيدير` | `failscope.rca_engine.LLMProvider` | دالة |
| `فيلسكوب_ركا_ينجين_LLM_كلينت` | `failscope.rca_engine.LLMClient` | دالة |
| `فيلسكوب_ركا_ينجين_LLM_كلينت_اكومبليت` | `failscope.rca_engine.LLMClient.acomplete` | دالة |
| `فيلسكوب_ركا_ينجين_LLM_كلينت_كومبليت` | `failscope.rca_engine.LLMClient.complete` | دالة |
| `فيلسكوب_ركا_ينجين_RCA_نتيجة` | `failscope.rca_engine.RCAResult` | دالة |
| `فيلسكوب_ركا_ينجين_دوال_اجينت_RCA` | `failscope.rca_engine.DualAgentRCA` | دالة |
| `فيلسكوب_ركا_ينجين_دوال_اجينت_RCA_اناليز` | `failscope.rca_engine.DualAgentRCA.analyze` | دالة |
| `فيلسكوب_ركا_ينجين_دوال_اجينت_RCA_اناليز_اسينك` | `failscope.rca_engine.DualAgentRCA.analyze_async` | دالة |
| `فيلسكوب_ركا_ينجين_دوال_اجينت_RCA_اناليز_كل` | `failscope.rca_engine.DualAgentRCA.analyze_all` | دالة |
| `فيلسكوب_ركا_ينجين_سيفيريتي` | `failscope.rca_engine.Severity` | دالة |
| `فيلسكوب_ركا_ينجين_وفلين_RCA` | `failscope.rca_engine.OfflineRCA` | دالة |
| `فيلسكوب_ركا_ينجين_وفلين_RCA_اناليز` | `failscope.rca_engine.OfflineRCA.analyze` | دالة |
| `فيلسكوب_ركا_ينجين_وفلين_RCA_اناليز_كل` | `failscope.rca_engine.OfflineRCA.analyze_all` | دالة |
| `فيلسكوب_ريبورتير_جينيرات_هتمل_ريبورت` | `failscope.reporter.generate_html_report` | دالة |
| `فيلسكوب_سانيتيزير_سانيتيز` | `failscope.sanitizer.sanitize` | دالة |
| `فيلسكوب_سانيتيزير_سانيتيز_لوكالس` | `failscope.sanitizer.sanitize_locals` | دالة |
| `فيلسكوب_سانيتيزير_سانيتيزاتيون_نتيجة` | `failscope.sanitizer.SanitizationResult` | دالة |
| `فيلسكوب_ستابيليتي_تيست_ريكورد` | `failscope.stability.TestRecord` | دالة |
| `فيلسكوب_ستابيليتي_تيست_ستابيليتي` | `failscope.stability.TestStability` | دالة |
| `فيلسكوب_ستابيليتي_ستابيليتي_جراد` | `failscope.stability.StabilityGrade` | دالة |
| `فيلسكوب_ستابيليتي_ستابيليتي_سكورير` | `failscope.stability.StabilityScorer` | دالة |
| `فيلسكوب_ستابيليتي_ستابيليتي_سكورير_جلب_سوماري` | `failscope.stability.StabilityScorer.get_summary` | دالة |
| `فيلسكوب_ستابيليتي_ستابيليتي_سكورير_ريكورد` | `failscope.stability.StabilityScorer.record` | دالة |
| `فيلسكوب_ستابيليتي_ستابيليتي_سكورير_سكور` | `failscope.stability.StabilityScorer.score` | دالة |
| `فيلسكوب_ستابيليتي_فلاكينيس_فيرديكت` | `failscope.stability.FlakinessVerdict` | دالة |
| `فيلسكوب_بريبروسيسور_MAX_LOG_CHARS` | `failscope.preprocessor.MAX_LOG_CHARS` | ثابت |
| `فيلسكوب_بريبروسيسور_ترونكاتيون_ماركير` | `failscope.preprocessor.TRUNCATION_MARKER` | ثابت |
| `فيلسكوب_ركا_ينجين_LLM_بروفيدير_GROQ` | `failscope.rca_engine.LLMProvider.GROQ` | ثابت |
| `فيلسكوب_ركا_ينجين_LLM_بروفيدير_انثروبيك` | `failscope.rca_engine.LLMProvider.ANTHROPIC` | ثابت |
| `فيلسكوب_ركا_ينجين_LLM_بروفيدير_وبيني` | `failscope.rca_engine.LLMProvider.OPENAI` | ثابت |
| `فيلسكوب_ركا_ينجين_LLM_بروفيدير_ولاما` | `failscope.rca_engine.LLMProvider.OLLAMA` | ثابت |
| `فيلسكوب_ركا_ينجين_اناليزير_سيستيم_برومبت` | `failscope.rca_engine.ANALYZER_SYSTEM_PROMPT` | ثابت |
| `فيلسكوب_ركا_ينجين_سيفيريتي_HIGH` | `failscope.rca_engine.Severity.HIGH` | ثابت |
| `فيلسكوب_ركا_ينجين_سيفيريتي_LOW` | `failscope.rca_engine.Severity.LOW` | ثابت |
| `فيلسكوب_ركا_ينجين_سيفيريتي_كريتيكال` | `failscope.rca_engine.Severity.CRITICAL` | ثابت |
| `فيلسكوب_ركا_ينجين_سيفيريتي_ميديوم` | `failscope.rca_engine.Severity.MEDIUM` | ثابت |
| `فيلسكوب_ركا_ينجين_سينجل_PASS_سيستيم_برومبت` | `failscope.rca_engine.SINGLE_PASS_SYSTEM_PROMPT` | ثابت |
| `فيلسكوب_ركا_ينجين_كريتيك_سيستيم_برومبت` | `failscope.rca_engine.CRITIC_SYSTEM_PROMPT` | ثابت |
| `فيلسكوب_ستابيليتي_MIN_RUNS_FOR_جرادينج` | `failscope.stability.MIN_RUNS_FOR_GRADING` | ثابت |
| `فيلسكوب_ستابيليتي_SLOW_ثريشولد_ABS_MS` | `failscope.stability.SLOW_THRESHOLD_ABS_MS` | ثابت |
| `فيلسكوب_ستابيليتي_SLOW_ثريشولد_مولتيبلير` | `failscope.stability.SLOW_THRESHOLD_MULTIPLIER` | ثابت |
| `فيلسكوب_ستابيليتي_ستابيليتي_جراد_A` | `failscope.stability.StabilityGrade.A` | ثابت |
| `فيلسكوب_ستابيليتي_ستابيليتي_جراد_B` | `failscope.stability.StabilityGrade.B` | ثابت |
| `فيلسكوب_ستابيليتي_ستابيليتي_جراد_C` | `failscope.stability.StabilityGrade.C` | ثابت |
| `فيلسكوب_ستابيليتي_ستابيليتي_جراد_D` | `failscope.stability.StabilityGrade.D` | ثابت |
| `فيلسكوب_ستابيليتي_ستابيليتي_جراد_F` | `failscope.stability.StabilityGrade.F` | ثابت |
| `فيلسكوب_ستابيليتي_ستابيليتي_جراد_ونجراديد` | `failscope.stability.StabilityGrade.UNGRADED` | ثابت |
| `فيلسكوب_ستابيليتي_ستابيليتي_سكورير_MAX_هيستوري` | `failscope.stability.StabilityScorer.MAX_HISTORY` | ثابت |
| `فيلسكوب_ستابيليتي_فلاكينيس_فيرديكت_FLAKY` | `failscope.stability.FlakinessVerdict.FLAKY` | ثابت |
| `فيلسكوب_ستابيليتي_فلاكينيس_فيرديكت_ستابل` | `failscope.stability.FlakinessVerdict.STABLE` | ثابت |
| `فيلسكوب_ستابيليتي_فلاكينيس_فيرديكت_ميلدلي_FLAKY` | `failscope.stability.FlakinessVerdict.MILDLY_FLAKY` | ثابت |
| `فيلسكوب_ستابيليتي_فلاكينيس_فيرديكت_هيغلي_ونستابل` | `failscope.stability.FlakinessVerdict.HIGHLY_UNSTABLE` | ثابت |
