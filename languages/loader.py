from languages.uz import TEXTS as uz
from languages.en import TEXTS as en
from languages.ru import TEXTS as ru

LANGUAGES = {
    "uz": uz,
    "en": en,
    "ru": ru,
}


def get_text(lang: str, key: str):
    if lang not in LANGUAGES:
        lang = "uz"

    return LANGUAGES[lang].get(key, key)
