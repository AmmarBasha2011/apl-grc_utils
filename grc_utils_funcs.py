"""مولّد تلقائياً — مكتبة grc_utils لـ APL.

مكتبة grc_utils للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية grc_utils، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GRC_UTILS_FUNCS = {
    "جرك_وتيلس_جرك_نوميرالس_هل_جريك_نوميرال": "grc_utils.grc_numerals.is_greek_numeral",
    "جرك_وتيلس_سورتينج_رتّب_جرك": "grc_utils.sorting.sort_grc",
    "جرك_وتيلس_سورتينج_رتّب_مفتاح": "grc_utils.sorting.sort_key",
    "جرك_وتيلس_سيلابيفيكاتيون_ديفيد_ينتو_يليمينتس": "grc_utils.syllabification.divide_into_elements",
    "جرك_وتيلس_سيلابيفيكاتيون_ديفينيتيف_سيلابليس": "grc_utils.syllabification.definitive_syllables",
    "جرك_وتيلس_سيلابيفيكاتيون_ريشوفل_كونسونانتس": "grc_utils.syllabification.reshuffle_consonants",
    "جرك_وتيلس_سيلابيفيكاتيون_سيلابيفي": "grc_utils.syllabification.syllabify",
    "جرك_وتيلس_سيلابيفيكاتيون_سيلابيفير": "grc_utils.syllabification.syllabifier",
    "جرك_وتيلس_سيلابيفيكاتيون_فينال_ريشوفل": "grc_utils.syllabification.final_reshuffle",
    "جرك_وتيلس_سيلابيفيكاتيون_هل_فويل": "grc_utils.syllabification.is_vowel",
    "جرك_وتيلس_سيلابيفيكاتيون_هل_كونسونانت": "grc_utils.syllabification.is_consonant",
    "جرك_وتيلس_صفّي_ديتشرونا_باروكسيتون": "grc_utils.filter_dichrona.paroxytone",
    "جرك_وتيلس_صفّي_ديتشرونا_باروكسيتون_شورت_ولتيما_ويث_ديتشرونون_فقط_ين_بينولتيما": "grc_utils.filter_dichrona.paroxytone_short_ultima_with_dichronon_only_in_penultima",
    "جرك_وتيلس_صفّي_ديتشرونا_باروكسيتون_لونج_بينولتيما_ويث_ديتشرونون_فقط_ين_ولتيما": "grc_utils.filter_dichrona.paroxytone_long_penultima_with_dichronon_only_in_ultima",
    "جرك_وتيلس_صفّي_ديتشرونا_بروباروكسيتون": "grc_utils.filter_dichrona.proparoxytone",
    "جرك_وتيلس_صفّي_ديتشرونا_بروباروكسيتون_ويث_ديتشرونون_فقط_ين_ولتيما": "grc_utils.filter_dichrona.proparoxytone_with_dichronon_only_in_ultima",
    "جرك_وتيلس_صفّي_ديتشرونا_بروبيريسبومينون": "grc_utils.filter_dichrona.properispomenon",
    "جرك_وتيلس_صفّي_ديتشرونا_بروبيريسبومينون_ويث_ديتشرونون_فقط_ين_ولتيما": "grc_utils.filter_dichrona.properispomenon_with_dichronon_only_in_ultima",
    "جرك_وتيلس_صفّي_ديتشرونا_بينولتيما": "grc_utils.filter_dichrona.penultima",
    "جرك_وتيلس_صفّي_ديتشرونا_شورت_فويل": "grc_utils.filter_dichrona.short_vowel",
    "جرك_وتيلس_صفّي_ديتشرونا_عدد_امبيجواوس_ديتشرونا_ين_افتح_سيلابليس": "grc_utils.filter_dichrona.count_ambiguous_dichrona_in_open_syllables",
    "جرك_وتيلس_صفّي_ديتشرونا_عدد_ديتشرونا_ين_افتح_سيلابليس": "grc_utils.filter_dichrona.count_dichrona_in_open_syllables",
    "جرك_وتيلس_صفّي_ديتشرونا_كلمة_ويث_ريل_ديتشرونا": "grc_utils.filter_dichrona.word_with_real_dichrona",
    "جرك_وتيلس_صفّي_ديتشرونا_كولاور_ديتشرونا_ين_افتح_سيلابليس": "grc_utils.filter_dichrona.colour_dichrona_in_open_syllables",
    "جرك_وتيلس_صفّي_ديتشرونا_لونج_اكوت": "grc_utils.filter_dichrona.long_acute",
    "جرك_وتيلس_صفّي_ديتشرونا_ماك_فقط_جريك": "grc_utils.filter_dichrona.make_only_greek",
    "جرك_وتيلس_صفّي_ديتشرونا_ماكرونيزاتيون_إحصاءات": "grc_utils.filter_dichrona.macronization_stats",
    "جرك_وتيلس_صفّي_ديتشرونا_هل_ديفثونج": "grc_utils.filter_dichrona.is_diphthong",
    "جرك_وتيلس_صفّي_ديتشرونا_ولتيما": "grc_utils.filter_dichrona.ultima",
    "جرك_وتيلس_صفّي_ديتشرونا_يملك_امبيجواوس_ديتشرونا": "grc_utils.filter_dichrona.has_ambiguous_dichrona",
    "جرك_وتيلس_صفّي_ديتشرونا_يملك_امبيجواوس_ديتشرونا_ين_افتح_سيلابليس": "grc_utils.filter_dichrona.has_ambiguous_dichrona_in_open_syllables",
    "جرك_وتيلس_صفّي_ديتشرونا_يملك_يوتا_ادسكريبتوم": "grc_utils.filter_dichrona.has_iota_adscriptum",
    "جرك_وتيلس_صفّي_ديتشرونا_يملك_يوتا_سوبسكريبتوم": "grc_utils.filter_dichrona.has_iota_subscriptum",
    "جرك_وتيلس_فويلس_فويل": "grc_utils.vowels.vowel",
    "جرك_وتيلس_كليتيكس_احذف_اكسينتس": "grc_utils.clitics.remove_accents",
    "جرك_وتيلس_كليتيكس_جلب_اكسينت": "grc_utils.clitics.get_accent",
    "جرك_وتيلس_كليتيكس_هل_بروكليتيك": "grc_utils.clitics.is_proclitic",
    "جرك_وتيلس_كليتيكس_هل_ينكليتيك": "grc_utils.clitics.is_enclitic",
    "جرك_وتيلس_ليتير_كاس_لوير_جرك": "grc_utils.letter_case.lower_grc",
    "جرك_وتيلس_ليتير_كاس_وبير_جرك": "grc_utils.letter_case.upper_grc",
    "جرك_وتيلس_وتيلس_أساس": "grc_utils.utils.base",
    "جرك_وتيلس_وتيلس_فقط_باسيس": "grc_utils.utils.only_bases",
    "جرك_وتيلس_وتيلس_كومبوس": "grc_utils.utils.compose",
    "جرك_وتيلس_وتيلس_نو_ماكرونس": "grc_utils.utils.no_macrons",
    "جرك_وتيلس_وتيلس_نورماليز_كلمة": "grc_utils.utils.normalize_word",
    "جرك_وتيلس_وتيلس_وكسيا_إلى_تونوس": "grc_utils.utils.oxia_to_tonos",
    "جرك_وتيلس_وتيلس_يحتوي_جريك": "grc_utils.utils.contains_greek",
    "جرك_وتيلس_ويغت_افتح_سيلابل_ين_كلمة": "grc_utils.weight.open_syllable_in_word",
    "جرك_وتيلس_ويغت_هل_افتح_سيلابل_ين_كلمة_ين_سينافيا": "grc_utils.weight.is_open_syllable_in_word_in_synapheia",
    "جرك_وتيلس_ويغت_هيفي": "grc_utils.weight.heavy",
}

GRC_UTILS_CONSTS = {
    "جرك_وتيلس_ACUTE": "grc_utils.ACUTE",
    "جرك_وتيلس_ACUTE_MARK": "grc_utils.ACUTE_MARK",
    "جرك_وتيلس_GRAVE": "grc_utils.GRAVE",
    "جرك_وتيلس_ابوستروف": "grc_utils.APOSTROPHE",
    "جرك_وتيلس_الفابيت": "grc_utils.ALPHABET",
    "جرك_وتيلس_بونكتواتيون": "grc_utils.PUNCTUATION",
    "جرك_وتيلس_سوبسكريبت": "grc_utils.SUBSCRIPT",
    "جرك_وتيلس_سورتينج_الفابيت": "grc_utils.sorting.ALPHABET",
    "جرك_وتيلس_سورتينج_ديايريسيس": "grc_utils.sorting.DIAERESIS",
    "جرك_وتيلس_سورتينج_سوبسكريبت": "grc_utils.sorting.SUBSCRIPT",
    "جرك_وتيلس_سيركومفليكس": "grc_utils.CIRCUMFLEX",
    "جرك_وتيلس_سيركومفليكس_MARK": "grc_utils.CIRCUMFLEX_MARK",
    "جرك_وتيلس_سيلابيفيكاتيون_LONG": "grc_utils.syllabification.LONG",
    "جرك_وتيلس_سيلابيفيكاتيون_SHORT": "grc_utils.syllabification.SHORT",
    "جرك_وتيلس_سيلابيفيكاتيون_باوسيس": "grc_utils.syllabification.PAUSES",
    "جرك_وتيلس_سيلابيفيكاتيون_بونكتواتيون": "grc_utils.syllabification.PUNCTUATION",
    "جرك_وتيلس_سيلابيفيكاتيون_كوتاتيون_MARKS": "grc_utils.syllabification.QUOTATION_MARKS",
    "جرك_وتيلس_سيلابيفيكاتيون_وبينينج_كوتاتيون_MARKS": "grc_utils.syllabification.OPENING_QUOTATION_MARKS",
    "جرك_وتيلس_صفّي_ديتشرونا_ACUTE_MARK": "grc_utils.filter_dichrona.ACUTE_MARK",
    "جرك_وتيلس_صفّي_ديتشرونا_سيركومفليكس_MARK": "grc_utils.filter_dichrona.CIRCUMFLEX_MARK",
    "جرك_وتيلس_كليتيكس_ACUTE": "grc_utils.clitics.ACUTE",
    "جرك_وتيلس_كليتيكس_GRAVE": "grc_utils.clitics.GRAVE",
    "جرك_وتيلس_كليتيكس_ابوستروف": "grc_utils.clitics.APOSTROPHE",
    "جرك_وتيلس_كليتيكس_بونكتواتيون": "grc_utils.clitics.PUNCTUATION",
    "جرك_وتيلس_كليتيكس_سيركومفليكس": "grc_utils.clitics.CIRCUMFLEX",
}

IMPORT_MODULES = ['grc_utils', 'grc_utils.clitics', 'grc_utils.filter_dichrona', 'grc_utils.grc_numerals', 'grc_utils.letter_case', 'grc_utils.sorting', 'grc_utils.syllabification', 'grc_utils.utils', 'grc_utils.vowels', 'grc_utils.weight']
IMPORT_CHECK = r"(?<![\w.])(?:grc_utils)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GRC_UTILS_HELP = [
    "# grc_utils - مكتبة grc_utils للغة APL",
]

_GRC_UTILS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _grc_utils_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GRC_UTILS_CONSTS:
        return GRC_UTILS_CONSTS[word]
    if word in GRC_UTILS_FUNCS:
        return GRC_UTILS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GRC_UTILS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GRC_UTILS_TOKEN.sub(_grc_utils_replace, text)
