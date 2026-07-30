"""Tests for the extensible UI-language registry."""

from deeptutor.i18n.languages import normalize_supported_language
from deeptutor.services.prompt.language import language_directive


def test_spanish_aliases_resolve_to_spanish() -> None:
    for value in ("es", "ES", "es-ES", "Spanish", "español"):
        assert normalize_supported_language(value) == "es"


def test_unknown_ui_language_falls_back_to_english() -> None:
    assert normalize_supported_language("not-a-locale") == "en"


def test_spanish_model_directive_is_explicitly_from_spain() -> None:
    directive = language_directive("es")
    assert "español de España" in directive
    assert "strictly" in directive
