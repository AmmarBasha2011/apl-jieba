"""مولّد تلقائياً — مكتبة jieba لـ APL.

مكتبة jieba للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية jieba، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JIEBA_FUNCS = {
    "جيبا_اناليس_اناليزير_تشينيس_اناليزير": "jieba.analyse.analyzer.ChineseAnalyzer",
    "جيبا_اناليس_اناليزير_تشينيس_توكينيزير": "jieba.analyse.analyzer.ChineseTokenizer",
    "جيبا_اناليس_ضبط_إيقاف_كلمات": "jieba.analyse.set_stop_words",
    "جيبا_بوسيج_POS_توكينيزير": "jieba.posseg.POSTokenizer",
    "جيبا_بوسيج_POS_توكينيزير_حمّل_كلمة_تاج": "jieba.posseg.POSTokenizer.load_word_tag",
    "جيبا_بوسيج_POS_توكينيزير_كوت": "jieba.posseg.POSTokenizer.cut",
    "جيبا_بوسيج_POS_توكينيزير_لكوت": "jieba.posseg.POSTokenizer.lcut",
    "جيبا_بوسيج_POS_توكينيزير_ماكيسور_وسيرديكت_لوديد": "jieba.posseg.POSTokenizer.makesure_userdict_loaded",
    "جيبا_بوسيج_POS_توكينيزير_ينيتياليز": "jieba.posseg.POSTokenizer.initialize",
    "جيبا_بوسيج_حمّل_موديل": "jieba.posseg.load_model",
    "جيبا_بوسيج_زوج": "jieba.posseg.pair",
    "جيبا_بوسيج_زوج_ينكود": "jieba.posseg.pair.encode",
    "جيبا_بوسيج_كوت": "jieba.posseg.cut",
    "جيبا_بوسيج_لكوت": "jieba.posseg.lcut",
    "جيبا_توكينيزير": "jieba.Tokenizer",
    "جيبا_توكينيزير_أضف_كلمة": "jieba.Tokenizer.add_word",
    "جيبا_توكينيزير_تشيك_ينيتياليزيد": "jieba.Tokenizer.check_initialized",
    "جيبا_توكينيزير_توكينيز": "jieba.Tokenizer.tokenize",
    "جيبا_توكينيزير_جلب_DAG": "jieba.Tokenizer.get_DAG",
    "جيبا_توكينيزير_جلب_قاموس_ملف": "jieba.Tokenizer.get_dict_file",
    "جيبا_توكينيزير_جين_بفديكت": "jieba.Tokenizer.gen_pfdict",
    "جيبا_توكينيزير_حمّل_وسيرديكت": "jieba.Tokenizer.load_userdict",
    "جيبا_توكينيزير_ديل_كلمة": "jieba.Tokenizer.del_word",
    "جيبا_توكينيزير_سوجيست_فريق": "jieba.Tokenizer.suggest_freq",
    "جيبا_توكينيزير_ضبط_ديكتيوناري": "jieba.Tokenizer.set_dictionary",
    "جيبا_توكينيزير_كالك": "jieba.Tokenizer.calc",
    "جيبا_توكينيزير_كوت": "jieba.Tokenizer.cut",
    "جيبا_توكينيزير_كوت_فور_سيرتش": "jieba.Tokenizer.cut_for_search",
    "جيبا_توكينيزير_لكوت": "jieba.Tokenizer.lcut",
    "جيبا_توكينيزير_لكوت_فور_سيرتش": "jieba.Tokenizer.lcut_for_search",
    "جيبا_توكينيزير_ينيتياليز": "jieba.Tokenizer.initialize",
    "جيبا_ديسابل_باراليل": "jieba.disable_parallel",
    "جيبا_ضبط_سجل_ليفيل": "jieba.setLogLevel",
    "جيبا_فينالسيج_أضف_فورك_قسّم": "jieba.finalseg.add_force_split",
    "جيبا_فينالسيج_حمّل_موديل": "jieba.finalseg.load_model",
    "جيبا_فينالسيج_فيتيربي": "jieba.finalseg.viterbi",
    "جيبا_فينالسيج_كوت": "jieba.finalseg.cut",
    "جيبا_ينابل_باراليل": "jieba.enable_parallel",
}

JIEBA_CONSTS = {
    "جيبا_PY2": "jieba.PY2",
    "جيبا_افتراضي_DICT_NAME": "jieba.DEFAULT_DICT_NAME",
    "جيبا_بوسيج_CHAR_STATE_TAB_P": "jieba.posseg.CHAR_STATE_TAB_P",
    "جيبا_بوسيج_PROB_EMIT_P": "jieba.posseg.PROB_EMIT_P",
    "جيبا_بوسيج_PROB_START_P": "jieba.posseg.PROB_START_P",
    "جيبا_بوسيج_PROB_TRANS_P": "jieba.posseg.PROB_TRANS_P",
    "جيبا_بوسيج_PY2": "jieba.posseg.PY2",
    "جيبا_فينالسيج_MIN_FLOAT": "jieba.finalseg.MIN_FLOAT",
    "جيبا_فينالسيج_PROB_EMIT_P": "jieba.finalseg.PROB_EMIT_P",
    "جيبا_فينالسيج_PROB_START_P": "jieba.finalseg.PROB_START_P",
    "جيبا_فينالسيج_PROB_TRANS_P": "jieba.finalseg.PROB_TRANS_P",
    "جيبا_فينالسيج_PY2": "jieba.finalseg.PY2",
}

IMPORT_MODULES = ['jieba', 'jieba.analyse', 'jieba.analyse.analyzer', 'jieba.analyse.textrank', 'jieba.analyse.tfidf', 'jieba.finalseg', 'jieba.posseg', 'jieba.posseg.viterbi']
IMPORT_CHECK = r"(?<![\w.])(?:jieba)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JIEBA_HELP = [
    "# jieba - مكتبة jieba للغة APL",
]

_JIEBA_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _jieba_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JIEBA_CONSTS:
        return JIEBA_CONSTS[word]
    if word in JIEBA_FUNCS:
        return JIEBA_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JIEBA_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JIEBA_TOKEN.sub(_jieba_replace, text)
