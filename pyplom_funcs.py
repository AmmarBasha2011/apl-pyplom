"""مولّد تلقائياً — مكتبة pyplom لـ APL.

مكتبة plom للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية plom، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYPLOM_FUNCS = {
    "بلوم_بريبروسيسينج_PCA": "plom.preprocessing.PCA",
    "بلوم_بريبروسيسينج_PCA_ترانسفورم": "plom.preprocessing.PCA.transform",
    "بلوم_بريبروسيسينج_PCA_فيت": "plom.preprocessing.PCA.fit",
    "بلوم_بريبروسيسينج_PCA_فيت_ترانسفورم": "plom.preprocessing.PCA.fit_transform",
    "بلوم_بريبروسيسينج_PCA_ينفيرس_ترانسفورم": "plom.preprocessing.PCA.inverse_transform",
    "بلوم_بريبروسيسينج_سكالير": "plom.preprocessing.Scaler",
    "بلوم_بريبروسيسينج_سكالير_ترانسفورم": "plom.preprocessing.Scaler.transform",
    "بلوم_بريبروسيسينج_سكالير_فيت": "plom.preprocessing.Scaler.fit",
    "بلوم_بريبروسيسينج_سكالير_فيت_ترانسفورم": "plom.preprocessing.Scaler.fit_transform",
    "بلوم_بريبروسيسينج_سكالير_ينفيرس_ترانسفورم": "plom.preprocessing.Scaler.inverse_transform",
    "بلوم_بلوتينج_بلوت_2_د_سكاتير": "plom.plotting.plot_2d_scatter",
    "بلوم_بلوتينج_بلوت_3_د_سكاتير": "plom.plotting.plot_3d_scatter",
    "بلوم_بلوتينج_بلوت_يجينفالويس": "plom.plotting.plot_eigenvalues",
    "بلوم_سامبلينج_يتو_سامبلير": "plom.sampling.ItoSampler",
    "بلوم_سامبلينج_يتو_سامبلير_عينة": "plom.sampling.ItoSampler.sample",
    "بلوم_كور_P_لو_M": "plom.core.PLoM",
    "بلوم_كور_P_لو_M_حمّل": "plom.core.PLoM.load",
    "بلوم_كور_P_لو_M_ساف": "plom.core.PLoM.save",
    "بلوم_كور_P_لو_M_عينة": "plom.core.PLoM.sample",
    "بلوم_كور_P_لو_M_فيت": "plom.core.PLoM.fit",
    "بلوم_مانيفولد_ديفوسيون_مابس": "plom.manifold.DiffusionMaps",
    "بلوم_مانيفولد_ديفوسيون_مابس_فيت": "plom.manifold.DiffusionMaps.fit",
    "بلوم_وتيلس_تيمير": "plom.utils.Timer",
    "بلوم_وتيلس_حمّل_باكيند": "plom.utils.load_backend",
    "بلوم_وتيلس_كومبوت_بوتينتيال": "plom.utils.compute_potential",
}

PYPLOM_CONSTS = {
    "بلوم_بلوتينج_HAS_ماتبلوتليب": "plom.plotting.HAS_MATPLOTLIB",
}

IMPORT_MODULES = ['plom', 'plom.core', 'plom.manifold', 'plom.plotting', 'plom.preprocessing', 'plom.sampling', 'plom.utils']
IMPORT_CHECK = r"(?<![\w.])(?:plom)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYPLOM_HELP = [
    "# pyplom - مكتبة plom للغة APL",
]

_PYPLOM_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyplom_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYPLOM_CONSTS:
        return PYPLOM_CONSTS[word]
    if word in PYPLOM_FUNCS:
        return PYPLOM_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYPLOM_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYPLOM_TOKEN.sub(_pyplom_replace, text)
