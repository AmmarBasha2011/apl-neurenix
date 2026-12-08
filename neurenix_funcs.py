"""مولّد تلقائياً — مكتبة neurenix لـ APL.

مكتبة examples للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية examples، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NEURENIX_FUNCS = {
    "يكسامبليس_ترانسفورمير_داتاسيت_باتش": "examples.transformer.dataset.Batch",
    "يكسامبليس_ترانسفورمير_داتاسيت_حمّل_اسي_داتاسيت": "examples.transformer.dataset.load_ascii_dataset",
    "يكسامبليس_ترانسفورمير_داتاسيت_شوفل": "examples.transformer.dataset.shuffle",
    "يكسامبليس_ترانسفورمير_داتاسيت_كرر": "examples.transformer.dataset.repeat",
    "يكسامبليس_ترانسفورمير_موديل_ترانسفورمير": "examples.transformer.model.Transformer",
    "يكسامبليس_ترانسفورمير_موديل_لانجواج_موديل": "examples.transformer.model.LanguageModel",
    "يكسامبليس_ترانسفير_ليرنينج_مين": "examples.transfer_learning.main",
    "يكسامبليس_داتاسيت_هوب_يكسامبل_مين": "examples.dataset_hub_example.main",
    "يكسامبليس_سيمبل_كويري_مين": "examples.simple_query.main",
    "يكسامبليس_كريتور_كويري_مين": "examples.creator_query.main",
    "يكسامبليس_ميتا_ليرنينج_جينيرات_سين_واف_تاسكس": "examples.meta_learning.generate_sine_wave_tasks",
    "يكسامبليس_ميتا_ليرنينج_جينيرات_كلاسيفيكاتيون_تاسكس": "examples.meta_learning.generate_classification_tasks",
    "يكسامبليس_ميتا_ليرنينج_مين": "examples.meta_learning.main",
    "يكسامبليس_ونسوبيرفيسيد_ليرنينج_جينيرات_سينثيتيك_بيانات": "examples.unsupervised_learning.generate_synthetic_data",
    "يكسامبليس_ونسوبيرفيسيد_ليرنينج_مين": "examples.unsupervised_learning.main",
}

NEURENIX_CONSTS = {
    "يكسامبليس_ترانسفورمير_داتاسيت_PAD_TOKEN": "examples.transformer.dataset.PAD_TOKEN",
    "يكسامبليس_ترانسفورمير_داتاسيت_VOCAB_SIZE": "examples.transformer.dataset.VOCAB_SIZE",
}

IMPORT_MODULES = ['examples', 'examples.creator_query', 'examples.dataset_hub_example', 'examples.meta_learning', 'examples.simple_query', 'examples.transfer_learning', 'examples.transformer.dataset', 'examples.transformer.model', 'examples.unsupervised_learning']
IMPORT_CHECK = r"(?<![\w.])(?:examples)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NEURENIX_HELP = [
    "# neurenix - مكتبة examples للغة APL",
]

_NEURENIX_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _neurenix_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NEURENIX_CONSTS:
        return NEURENIX_CONSTS[word]
    if word in NEURENIX_FUNCS:
        return NEURENIX_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NEURENIX_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NEURENIX_TOKEN.sub(_neurenix_replace, text)
