"""مولّد تلقائياً — مكتبة llm_runtime_metrics لـ APL.

مكتبة llm_runtime_metrics للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية llm_runtime_metrics، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LLM_RUNTIME_METRICS_FUNCS = {
    "لم_رونتيم_ميتريكس_بروميثيوس_يكسبورتير_اتوميك_كاونتير_كوليكتور": "llm_runtime_metrics.prometheus_exporter.AtomicCounterCollector",
    "لم_رونتيم_ميتريكس_بروميثيوس_يكسبورتير_اتوميك_كاونتير_كوليكتور_ديسكريب": "llm_runtime_metrics.prometheus_exporter.AtomicCounterCollector.describe",
    "لم_رونتيم_ميتريكس_بروميثيوس_يكسبورتير_اتوميك_كاونتير_كوليكتور_كوليكت": "llm_runtime_metrics.prometheus_exporter.AtomicCounterCollector.collect",
    "لم_رونتيم_ميتريكس_بروميثيوس_يكسبورتير_اتوميك_كاونتير_كوليكتور_لابيلس": "llm_runtime_metrics.prometheus_exporter.AtomicCounterCollector.labels",
    "لم_رونتيم_ميتريكس_بروميثيوس_يكسبورتير_بروميثيوس_سترفمت": "llm_runtime_metrics.prometheus_exporter.prometheus_strfmt",
    "لم_رونتيم_ميتريكس_بروميثيوس_يكسبورتير_ريكويست_ميتريكس_كوليكتور": "llm_runtime_metrics.prometheus_exporter.RequestMetricsCollector",
    "لم_رونتيم_ميتريكس_بروميثيوس_يكسبورتير_ريكويست_ميتريكس_كوليكتور_كوليكت": "llm_runtime_metrics.prometheus_exporter.RequestMetricsCollector.collect",
}

LLM_RUNTIME_METRICS_CONSTS = {
    "لم_رونتيم_ميتريكس_ريكويست_فيتور_IMAGE": "llm_runtime_metrics.REQUEST_FEATURE_IMAGE",
    "لم_رونتيم_ميتريكس_ريكويست_فيتور_NONE": "llm_runtime_metrics.REQUEST_FEATURE_NONE",
    "لم_رونتيم_ميتريكس_ريكويست_فيتور_TOOLS": "llm_runtime_metrics.REQUEST_FEATURE_TOOLS",
    "لم_رونتيم_ميتريكس_ريكويست_فيتور_كسجرامار": "llm_runtime_metrics.REQUEST_FEATURE_XGRAMMAR",
}

IMPORT_MODULES = ['llm_runtime_metrics', 'llm_runtime_metrics.prometheus_exporter']
IMPORT_CHECK = r"(?<![\w.])(?:llm_runtime_metrics)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LLM_RUNTIME_METRICS_HELP = [
    "# llm_runtime_metrics - مكتبة llm_runtime_metrics للغة APL",
]

_LLM_RUNTIME_METRICS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _llm_runtime_metrics_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LLM_RUNTIME_METRICS_CONSTS:
        return LLM_RUNTIME_METRICS_CONSTS[word]
    if word in LLM_RUNTIME_METRICS_FUNCS:
        return LLM_RUNTIME_METRICS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LLM_RUNTIME_METRICS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LLM_RUNTIME_METRICS_TOKEN.sub(_llm_runtime_metrics_replace, text)
