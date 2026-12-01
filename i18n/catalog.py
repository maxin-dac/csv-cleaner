"""Data Suite - shared i18n catalog.

Loads i18n/fr.json and i18n/en.json located next to this module and exposes:

    t(key, lang=DEFAULT_LANG, **kwargs) -> str
        Translate `key`; falls back to French, then to the key itself.
        Extra **kwargs are applied with str.format when provided.

    LANGS         -> ("fr", "en")
    DEFAULT_LANG  -> "fr"

This file is byte-identical across the four apps of the Data Suite.
"""
from __future__ import annotations

import json
from pathlib import Path

LANGS = ("fr", "en")
DEFAULT_LANG = "fr"

_CATALOGS: dict[str, dict[str, str]] = {}
for _lang in LANGS:
    _path = Path(__file__).resolve().parent / f"{_lang}.json"
    try:
        _catalog = json.loads(_path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        _catalog = {}
    _CATALOGS[_lang] = _catalog


def t(key: str, lang: str = DEFAULT_LANG, **kwargs) -> str:
    if lang not in LANGS:
        lang = DEFAULT_LANG
    text = _CATALOGS.get(lang, {}).get(key)
    if text is None:
        text = _CATALOGS.get(DEFAULT_LANG, {}).get(key, key)
    if kwargs:
        try:
            return text.format(**kwargs)
        except (KeyError, IndexError, ValueError):
            return text
    return text
