"""مولّد تلقائياً — مكتبة loralib لـ APL.

مكتبة loralib للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية loralib، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LORALIB_FUNCS = {
    "لوراليب_ليرس_كونف_1_د": "loralib.layers.Conv1d",
    "لوراليب_ليرس_كونف_2_د": "loralib.layers.Conv2d",
    "لوراليب_ليرس_كونف_3_د": "loralib.layers.Conv3d",
    "لوراليب_ليرس_كونف_لو_RA": "loralib.layers.ConvLoRA",
    "لوراليب_ليرس_كونف_لو_RA_ترين": "loralib.layers.ConvLoRA.train",
    "لوراليب_ليرس_كونف_لو_RA_ريسيت_باراميتيرس": "loralib.layers.ConvLoRA.reset_parameters",
    "لوراليب_ليرس_كونف_لو_RA_فوروارد": "loralib.layers.ConvLoRA.forward",
    "لوراليب_ليرس_لو_RA_لير": "loralib.layers.LoRALayer",
    "لوراليب_ليرس_لينير": "loralib.layers.Linear",
    "لوراليب_ليرس_لينير_ترين": "loralib.layers.Linear.train",
    "لوراليب_ليرس_لينير_ريسيت_باراميتيرس": "loralib.layers.Linear.reset_parameters",
    "لوراليب_ليرس_لينير_فوروارد": "loralib.layers.Linear.forward",
    "لوراليب_ليرس_ميرجيد_لينير": "loralib.layers.MergedLinear",
    "لوراليب_ليرس_ميرجيد_لينير_ترين": "loralib.layers.MergedLinear.train",
    "لوراليب_ليرس_ميرجيد_لينير_ريسيت_باراميتيرس": "loralib.layers.MergedLinear.reset_parameters",
    "لوراليب_ليرس_ميرجيد_لينير_زيرو_حشو": "loralib.layers.MergedLinear.zero_pad",
    "لوراليب_ليرس_ميرجيد_لينير_فوروارد": "loralib.layers.MergedLinear.forward",
    "لوراليب_ليرس_ميرجيد_لينير_ميرج_AB": "loralib.layers.MergedLinear.merge_AB",
    "لوراليب_ليرس_يمبيدينج": "loralib.layers.Embedding",
    "لوراليب_ليرس_يمبيدينج_ترين": "loralib.layers.Embedding.train",
    "لوراليب_ليرس_يمبيدينج_ريسيت_باراميتيرس": "loralib.layers.Embedding.reset_parameters",
    "لوراليب_ليرس_يمبيدينج_فوروارد": "loralib.layers.Embedding.forward",
    "لوراليب_وتيلس_لورا_حالة_قاموس": "loralib.utils.lora_state_dict",
    "لوراليب_وتيلس_مارك_فقط_لورا_اس_ترينابل": "loralib.utils.mark_only_lora_as_trainable",
}

LORALIB_CONSTS = {
}

IMPORT_MODULES = ['loralib', 'loralib.layers', 'loralib.utils']
IMPORT_CHECK = r"(?<![\w.])(?:loralib)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LORALIB_HELP = [
    "# loralib - مكتبة loralib للغة APL",
]

_LORALIB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _loralib_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LORALIB_CONSTS:
        return LORALIB_CONSTS[word]
    if word in LORALIB_FUNCS:
        return LORALIB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LORALIB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LORALIB_TOKEN.sub(_loralib_replace, text)
