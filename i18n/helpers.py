"""CSVClean Studio - app-specific i18n helpers.

Plain translations live in i18n/fr.json + i18n/en.json and are served by
i18n.catalog (suite-shared loader - byte-identical across the four apps of
the Data Suite). This module keeps the app-specific warning formatter.
"""
from __future__ import annotations

from i18n.catalog import t  # noqa: F401  (re-exported)


def format_warning(warn, lang: str) -> str:
    if isinstance(warn, str):
        return warn
    msg = t(warn.key, lang)
    try:
        return msg.format(**warn.params)
    except (KeyError, ValueError):
        return warn.key
