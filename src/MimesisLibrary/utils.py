"""Utility helpers shared across all keyword modules."""

from __future__ import annotations

from mimesis import (
    Address,
    Datetime,
    Finance,
    Food,
    Person,
    Text,
)
from mimesis.locales import Locale

# Locale-independent providers — these do not accept a locale argument.
_LOCALE_INDEPENDENT = {
    "code",
    "cryptographic",
    "development",
    "hardware",
    "internet",
    "numeric",
    "path",
    "science",
    "transport",
}


def resolve_locale(locale_str: str) -> Locale:
    """Convert a locale string to a :class:`mimesis.locales.Locale` enum member.

    The lookup is case-insensitive.  If an exact match is not found the function
    falls back to the first locale whose value starts with the given prefix, which
    allows shorthand codes like ``"AR"`` to resolve to ``"ar-ae"`` automatically.

    :param locale_str: A locale code string, e.g. ``"EN"``, ``"TR"``, ``"AR"``.
    :returns: The matching :class:`Locale` enum value.
    :raises ValueError: If the provided string does not match any known locale.
    """
    normalised = locale_str.lower()

    # Try an exact match first (fastest path)
    try:
        return Locale(normalised)
    except ValueError:
        pass

    # Fall back to prefix match — e.g. "ar" → first locale starting with "ar-"
    for loc in Locale:
        if loc.value.startswith(normalised):
            return loc

    valid = ", ".join(loc.value for loc in Locale)
    raise ValueError(
        f"Unknown locale '{locale_str}'. Valid locales are: {valid}"
    ) from None


def get_cached_provider(owner: object, provider_cls: type, locale_str: str):
    """Return a per-locale provider, creating it once and reusing it afterwards.

    Re-creating a seeded provider on every call would restart its RNG and make
    repeated calls return the same value, so providers are cached on ``owner``.
    The cache is cleared by ``Set Seed``.

    :param owner: The library instance holding ``_locale_providers`` and ``_seed``.
    :param provider_cls: The Mimesis provider class to instantiate.
    :param locale_str: A locale code string (resolved with :func:`resolve_locale`).
    :returns: A provider instance for the requested locale.
    """
    locale = resolve_locale(locale_str)
    key = (provider_cls, locale)
    cache = owner._locale_providers  # type: ignore[attr-defined]
    if key not in cache:
        cache[key] = provider_cls(locale=locale, seed=owner._seed)  # type: ignore[attr-defined]
    return cache[key]


def make_person(locale: Locale, seed: int | None = None) -> Person:
    """Instantiate a :class:`mimesis.Person` provider for the given locale."""
    return Person(locale=locale, seed=seed)


def make_address(locale: Locale, seed: int | None = None) -> Address:
    """Instantiate a :class:`mimesis.Address` provider for the given locale."""
    return Address(locale=locale, seed=seed)


def make_food(locale: Locale, seed: int | None = None) -> Food:
    """Instantiate a :class:`mimesis.Food` provider for the given locale."""
    return Food(locale=locale, seed=seed)


def make_text(locale: Locale, seed: int | None = None) -> Text:
    """Instantiate a :class:`mimesis.Text` provider for the given locale."""
    return Text(locale=locale, seed=seed)


def make_finance(locale: Locale, seed: int | None = None) -> Finance:
    """Instantiate a :class:`mimesis.Finance` provider for the given locale."""
    return Finance(locale=locale, seed=seed)


def make_datetime(locale: Locale, seed: int | None = None) -> Datetime:
    """Instantiate a :class:`mimesis.Datetime` provider for the given locale."""
    return Datetime(locale=locale, seed=seed)
