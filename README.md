Last updated: 2026-12-08

# مكتبة grc_utils للغة APL

مكتبة grc_utils للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `grc_utils`.

## التثبيت

```
عمار مكتبة تحميل grc_utils
```

أو من داخل مشروعك:

```apl
استورد grc_utils
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `grc_utils`، فلازم تكون متسطبة:

```
pip install grc-utils
```

## الكلمات اللي بتضيفها

**75 عنصراً عربياً** (الدوال: 50، الثوابت: 25).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `جرك_وتيلس_جرك_نوميرالس_هل_جريك_نوميرال` | `grc_utils.grc_numerals.is_greek_numeral` | دالة |
| `جرك_وتيلس_سورتينج_رتّب_جرك` | `grc_utils.sorting.sort_grc` | دالة |
| `جرك_وتيلس_سورتينج_رتّب_مفتاح` | `grc_utils.sorting.sort_key` | دالة |
| `جرك_وتيلس_سيلابيفيكاتيون_ديفيد_ينتو_يليمينتس` | `grc_utils.syllabification.divide_into_elements` | دالة |
| `جرك_وتيلس_سيلابيفيكاتيون_ديفينيتيف_سيلابليس` | `grc_utils.syllabification.definitive_syllables` | دالة |
| `جرك_وتيلس_سيلابيفيكاتيون_ريشوفل_كونسونانتس` | `grc_utils.syllabification.reshuffle_consonants` | دالة |
| `جرك_وتيلس_سيلابيفيكاتيون_سيلابيفي` | `grc_utils.syllabification.syllabify` | دالة |
| `جرك_وتيلس_سيلابيفيكاتيون_سيلابيفير` | `grc_utils.syllabification.syllabifier` | دالة |
| `جرك_وتيلس_سيلابيفيكاتيون_فينال_ريشوفل` | `grc_utils.syllabification.final_reshuffle` | دالة |
| `جرك_وتيلس_سيلابيفيكاتيون_هل_فويل` | `grc_utils.syllabification.is_vowel` | دالة |
| `جرك_وتيلس_سيلابيفيكاتيون_هل_كونسونانت` | `grc_utils.syllabification.is_consonant` | دالة |
| `جرك_وتيلس_صفّي_ديتشرونا_باروكسيتون` | `grc_utils.filter_dichrona.paroxytone` | دالة |
| `جرك_وتيلس_صفّي_ديتشرونا_باروكسيتون_شورت_ولتيما_ويث_ديتشرونون_فقط_ين_بينولتيما` | `grc_utils.filter_dichrona.paroxytone_short_ultima_with_dichronon_only_in_penultima` | دالة |
| `جرك_وتيلس_صفّي_ديتشرونا_باروكسيتون_لونج_بينولتيما_ويث_ديتشرونون_فقط_ين_ولتيما` | `grc_utils.filter_dichrona.paroxytone_long_penultima_with_dichronon_only_in_ultima` | دالة |
| `جرك_وتيلس_صفّي_ديتشرونا_بروباروكسيتون` | `grc_utils.filter_dichrona.proparoxytone` | دالة |
| `جرك_وتيلس_صفّي_ديتشرونا_بروباروكسيتون_ويث_ديتشرونون_فقط_ين_ولتيما` | `grc_utils.filter_dichrona.proparoxytone_with_dichronon_only_in_ultima` | دالة |
| `جرك_وتيلس_صفّي_ديتشرونا_بروبيريسبومينون` | `grc_utils.filter_dichrona.properispomenon` | دالة |
| `جرك_وتيلس_صفّي_ديتشرونا_بروبيريسبومينون_ويث_ديتشرونون_فقط_ين_ولتيما` | `grc_utils.filter_dichrona.properispomenon_with_dichronon_only_in_ultima` | دالة |
| `جرك_وتيلس_صفّي_ديتشرونا_بينولتيما` | `grc_utils.filter_dichrona.penultima` | دالة |
| `جرك_وتيلس_صفّي_ديتشرونا_شورت_فويل` | `grc_utils.filter_dichrona.short_vowel` | دالة |
| `جرك_وتيلس_صفّي_ديتشرونا_عدد_امبيجواوس_ديتشرونا_ين_افتح_سيلابليس` | `grc_utils.filter_dichrona.count_ambiguous_dichrona_in_open_syllables` | دالة |
| `جرك_وتيلس_صفّي_ديتشرونا_عدد_ديتشرونا_ين_افتح_سيلابليس` | `grc_utils.filter_dichrona.count_dichrona_in_open_syllables` | دالة |
| `جرك_وتيلس_صفّي_ديتشرونا_كلمة_ويث_ريل_ديتشرونا` | `grc_utils.filter_dichrona.word_with_real_dichrona` | دالة |
| `جرك_وتيلس_صفّي_ديتشرونا_كولاور_ديتشرونا_ين_افتح_سيلابليس` | `grc_utils.filter_dichrona.colour_dichrona_in_open_syllables` | دالة |
| `جرك_وتيلس_صفّي_ديتشرونا_لونج_اكوت` | `grc_utils.filter_dichrona.long_acute` | دالة |
| `جرك_وتيلس_صفّي_ديتشرونا_ماك_فقط_جريك` | `grc_utils.filter_dichrona.make_only_greek` | دالة |
| `جرك_وتيلس_صفّي_ديتشرونا_ماكرونيزاتيون_إحصاءات` | `grc_utils.filter_dichrona.macronization_stats` | دالة |
| `جرك_وتيلس_صفّي_ديتشرونا_هل_ديفثونج` | `grc_utils.filter_dichrona.is_diphthong` | دالة |
| `جرك_وتيلس_صفّي_ديتشرونا_ولتيما` | `grc_utils.filter_dichrona.ultima` | دالة |
| `جرك_وتيلس_صفّي_ديتشرونا_يملك_امبيجواوس_ديتشرونا` | `grc_utils.filter_dichrona.has_ambiguous_dichrona` | دالة |
| `جرك_وتيلس_صفّي_ديتشرونا_يملك_امبيجواوس_ديتشرونا_ين_افتح_سيلابليس` | `grc_utils.filter_dichrona.has_ambiguous_dichrona_in_open_syllables` | دالة |
| `جرك_وتيلس_صفّي_ديتشرونا_يملك_يوتا_ادسكريبتوم` | `grc_utils.filter_dichrona.has_iota_adscriptum` | دالة |
| `جرك_وتيلس_صفّي_ديتشرونا_يملك_يوتا_سوبسكريبتوم` | `grc_utils.filter_dichrona.has_iota_subscriptum` | دالة |
| `جرك_وتيلس_فويلس_فويل` | `grc_utils.vowels.vowel` | دالة |
| `جرك_وتيلس_كليتيكس_احذف_اكسينتس` | `grc_utils.clitics.remove_accents` | دالة |
| `جرك_وتيلس_كليتيكس_جلب_اكسينت` | `grc_utils.clitics.get_accent` | دالة |
| `جرك_وتيلس_كليتيكس_هل_بروكليتيك` | `grc_utils.clitics.is_proclitic` | دالة |
| `جرك_وتيلس_كليتيكس_هل_ينكليتيك` | `grc_utils.clitics.is_enclitic` | دالة |
| `جرك_وتيلس_ليتير_كاس_لوير_جرك` | `grc_utils.letter_case.lower_grc` | دالة |
| `جرك_وتيلس_ليتير_كاس_وبير_جرك` | `grc_utils.letter_case.upper_grc` | دالة |
| `جرك_وتيلس_وتيلس_أساس` | `grc_utils.utils.base` | دالة |
| `جرك_وتيلس_وتيلس_فقط_باسيس` | `grc_utils.utils.only_bases` | دالة |
| `جرك_وتيلس_وتيلس_كومبوس` | `grc_utils.utils.compose` | دالة |
| `جرك_وتيلس_وتيلس_نو_ماكرونس` | `grc_utils.utils.no_macrons` | دالة |
| `جرك_وتيلس_وتيلس_نورماليز_كلمة` | `grc_utils.utils.normalize_word` | دالة |
| `جرك_وتيلس_وتيلس_وكسيا_إلى_تونوس` | `grc_utils.utils.oxia_to_tonos` | دالة |
| `جرك_وتيلس_وتيلس_يحتوي_جريك` | `grc_utils.utils.contains_greek` | دالة |
| `جرك_وتيلس_ويغت_افتح_سيلابل_ين_كلمة` | `grc_utils.weight.open_syllable_in_word` | دالة |
| `جرك_وتيلس_ويغت_هل_افتح_سيلابل_ين_كلمة_ين_سينافيا` | `grc_utils.weight.is_open_syllable_in_word_in_synapheia` | دالة |
| `جرك_وتيلس_ويغت_هيفي` | `grc_utils.weight.heavy` | دالة |
| `جرك_وتيلس_ACUTE` | `grc_utils.ACUTE` | ثابت |
| `جرك_وتيلس_ACUTE_MARK` | `grc_utils.ACUTE_MARK` | ثابت |
| `جرك_وتيلس_GRAVE` | `grc_utils.GRAVE` | ثابت |
| `جرك_وتيلس_ابوستروف` | `grc_utils.APOSTROPHE` | ثابت |
| `جرك_وتيلس_الفابيت` | `grc_utils.ALPHABET` | ثابت |
| `جرك_وتيلس_بونكتواتيون` | `grc_utils.PUNCTUATION` | ثابت |
| `جرك_وتيلس_سوبسكريبت` | `grc_utils.SUBSCRIPT` | ثابت |
| `جرك_وتيلس_سورتينج_الفابيت` | `grc_utils.sorting.ALPHABET` | ثابت |
| `جرك_وتيلس_سورتينج_ديايريسيس` | `grc_utils.sorting.DIAERESIS` | ثابت |
| `جرك_وتيلس_سورتينج_سوبسكريبت` | `grc_utils.sorting.SUBSCRIPT` | ثابت |
| `جرك_وتيلس_سيركومفليكس` | `grc_utils.CIRCUMFLEX` | ثابت |
| `جرك_وتيلس_سيركومفليكس_MARK` | `grc_utils.CIRCUMFLEX_MARK` | ثابت |
| `جرك_وتيلس_سيلابيفيكاتيون_LONG` | `grc_utils.syllabification.LONG` | ثابت |
| `جرك_وتيلس_سيلابيفيكاتيون_SHORT` | `grc_utils.syllabification.SHORT` | ثابت |
| `جرك_وتيلس_سيلابيفيكاتيون_باوسيس` | `grc_utils.syllabification.PAUSES` | ثابت |
| `جرك_وتيلس_سيلابيفيكاتيون_بونكتواتيون` | `grc_utils.syllabification.PUNCTUATION` | ثابت |
| `جرك_وتيلس_سيلابيفيكاتيون_كوتاتيون_MARKS` | `grc_utils.syllabification.QUOTATION_MARKS` | ثابت |
| `جرك_وتيلس_سيلابيفيكاتيون_وبينينج_كوتاتيون_MARKS` | `grc_utils.syllabification.OPENING_QUOTATION_MARKS` | ثابت |
| `جرك_وتيلس_صفّي_ديتشرونا_ACUTE_MARK` | `grc_utils.filter_dichrona.ACUTE_MARK` | ثابت |
| `جرك_وتيلس_صفّي_ديتشرونا_سيركومفليكس_MARK` | `grc_utils.filter_dichrona.CIRCUMFLEX_MARK` | ثابت |
| `جرك_وتيلس_كليتيكس_ACUTE` | `grc_utils.clitics.ACUTE` | ثابت |
| `جرك_وتيلس_كليتيكس_GRAVE` | `grc_utils.clitics.GRAVE` | ثابت |
| `جرك_وتيلس_كليتيكس_ابوستروف` | `grc_utils.clitics.APOSTROPHE` | ثابت |
| `جرك_وتيلس_كليتيكس_بونكتواتيون` | `grc_utils.clitics.PUNCTUATION` | ثابت |
| `جرك_وتيلس_كليتيكس_سيركومفليكس` | `grc_utils.clitics.CIRCUMFLEX` | ثابت |
