Last updated: 2026-12-04

# مكتبة jieba للغة APL

مكتبة jieba للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `jieba`.

## التثبيت

```
عمار مكتبة تحميل jieba
```

أو من داخل مشروعك:

```apl
استورد jieba
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `jieba`، فلازم تكون متسطبة:

```
pip install jieba
```

## الكلمات اللي بتضيفها

**50 عنصراً عربياً** (الدوال: 38، الثوابت: 12).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `جيبا_اناليس_اناليزير_تشينيس_اناليزير` | `jieba.analyse.analyzer.ChineseAnalyzer` | دالة |
| `جيبا_اناليس_اناليزير_تشينيس_توكينيزير` | `jieba.analyse.analyzer.ChineseTokenizer` | دالة |
| `جيبا_اناليس_ضبط_إيقاف_كلمات` | `jieba.analyse.set_stop_words` | دالة |
| `جيبا_بوسيج_POS_توكينيزير` | `jieba.posseg.POSTokenizer` | دالة |
| `جيبا_بوسيج_POS_توكينيزير_حمّل_كلمة_تاج` | `jieba.posseg.POSTokenizer.load_word_tag` | دالة |
| `جيبا_بوسيج_POS_توكينيزير_كوت` | `jieba.posseg.POSTokenizer.cut` | دالة |
| `جيبا_بوسيج_POS_توكينيزير_لكوت` | `jieba.posseg.POSTokenizer.lcut` | دالة |
| `جيبا_بوسيج_POS_توكينيزير_ماكيسور_وسيرديكت_لوديد` | `jieba.posseg.POSTokenizer.makesure_userdict_loaded` | دالة |
| `جيبا_بوسيج_POS_توكينيزير_ينيتياليز` | `jieba.posseg.POSTokenizer.initialize` | دالة |
| `جيبا_بوسيج_حمّل_موديل` | `jieba.posseg.load_model` | دالة |
| `جيبا_بوسيج_زوج` | `jieba.posseg.pair` | دالة |
| `جيبا_بوسيج_زوج_ينكود` | `jieba.posseg.pair.encode` | دالة |
| `جيبا_بوسيج_كوت` | `jieba.posseg.cut` | دالة |
| `جيبا_بوسيج_لكوت` | `jieba.posseg.lcut` | دالة |
| `جيبا_توكينيزير` | `jieba.Tokenizer` | دالة |
| `جيبا_توكينيزير_أضف_كلمة` | `jieba.Tokenizer.add_word` | دالة |
| `جيبا_توكينيزير_تشيك_ينيتياليزيد` | `jieba.Tokenizer.check_initialized` | دالة |
| `جيبا_توكينيزير_توكينيز` | `jieba.Tokenizer.tokenize` | دالة |
| `جيبا_توكينيزير_جلب_DAG` | `jieba.Tokenizer.get_DAG` | دالة |
| `جيبا_توكينيزير_جلب_قاموس_ملف` | `jieba.Tokenizer.get_dict_file` | دالة |
| `جيبا_توكينيزير_جين_بفديكت` | `jieba.Tokenizer.gen_pfdict` | دالة |
| `جيبا_توكينيزير_حمّل_وسيرديكت` | `jieba.Tokenizer.load_userdict` | دالة |
| `جيبا_توكينيزير_ديل_كلمة` | `jieba.Tokenizer.del_word` | دالة |
| `جيبا_توكينيزير_سوجيست_فريق` | `jieba.Tokenizer.suggest_freq` | دالة |
| `جيبا_توكينيزير_ضبط_ديكتيوناري` | `jieba.Tokenizer.set_dictionary` | دالة |
| `جيبا_توكينيزير_كالك` | `jieba.Tokenizer.calc` | دالة |
| `جيبا_توكينيزير_كوت` | `jieba.Tokenizer.cut` | دالة |
| `جيبا_توكينيزير_كوت_فور_سيرتش` | `jieba.Tokenizer.cut_for_search` | دالة |
| `جيبا_توكينيزير_لكوت` | `jieba.Tokenizer.lcut` | دالة |
| `جيبا_توكينيزير_لكوت_فور_سيرتش` | `jieba.Tokenizer.lcut_for_search` | دالة |
| `جيبا_توكينيزير_ينيتياليز` | `jieba.Tokenizer.initialize` | دالة |
| `جيبا_ديسابل_باراليل` | `jieba.disable_parallel` | دالة |
| `جيبا_ضبط_سجل_ليفيل` | `jieba.setLogLevel` | دالة |
| `جيبا_فينالسيج_أضف_فورك_قسّم` | `jieba.finalseg.add_force_split` | دالة |
| `جيبا_فينالسيج_حمّل_موديل` | `jieba.finalseg.load_model` | دالة |
| `جيبا_فينالسيج_فيتيربي` | `jieba.finalseg.viterbi` | دالة |
| `جيبا_فينالسيج_كوت` | `jieba.finalseg.cut` | دالة |
| `جيبا_ينابل_باراليل` | `jieba.enable_parallel` | دالة |
| `جيبا_PY2` | `jieba.PY2` | ثابت |
| `جيبا_افتراضي_DICT_NAME` | `jieba.DEFAULT_DICT_NAME` | ثابت |
| `جيبا_بوسيج_CHAR_STATE_TAB_P` | `jieba.posseg.CHAR_STATE_TAB_P` | ثابت |
| `جيبا_بوسيج_PROB_EMIT_P` | `jieba.posseg.PROB_EMIT_P` | ثابت |
| `جيبا_بوسيج_PROB_START_P` | `jieba.posseg.PROB_START_P` | ثابت |
| `جيبا_بوسيج_PROB_TRANS_P` | `jieba.posseg.PROB_TRANS_P` | ثابت |
| `جيبا_بوسيج_PY2` | `jieba.posseg.PY2` | ثابت |
| `جيبا_فينالسيج_MIN_FLOAT` | `jieba.finalseg.MIN_FLOAT` | ثابت |
| `جيبا_فينالسيج_PROB_EMIT_P` | `jieba.finalseg.PROB_EMIT_P` | ثابت |
| `جيبا_فينالسيج_PROB_START_P` | `jieba.finalseg.PROB_START_P` | ثابت |
| `جيبا_فينالسيج_PROB_TRANS_P` | `jieba.finalseg.PROB_TRANS_P` | ثابت |
| `جيبا_فينالسيج_PY2` | `jieba.finalseg.PY2` | ثابت |
