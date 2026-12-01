"""MimesisLibrary — Robot Framework keyword library wrapping the Mimesis fake-data generator.

Usage in Robot Framework::

    *** Settings ***
    Library    MimesisLibrary                       # Default locale: English
    Library    MimesisLibrary    locale=TR          # Turkish default locale
    Library    MimesisLibrary    locale=EN    seed=42  # Reproducible data

All keywords that produce locale-dependent output accept an optional ``locale``
argument that overrides the library-level default for that single call::

    ${arabic_name}=    Fake First Name    locale=AR
    ${french_city}=    Fake City          locale=FR

Locale-independent keywords (e.g. ``Fake UUID``, ``Fake IPv4``) ignore the
``locale`` argument.
"""

from __future__ import annotations

from mimesis import (
    Address,
    Code,
    Cryptographic,
    Datetime,
    Development,
    Finance,
    Food,
    Hardware,
    Internet,
    Numeric,
    Path,
    Payment,
    Person,
    Science,
    Text,
    Transport,
)

from MimesisLibrary.keywords import (
    AddressKeywords,
    CodeKeywords,
    CryptographicKeywords,
    DatetimeKeywords,
    DevelopmentKeywords,
    FinanceKeywords,
    FoodKeywords,
    HardwareKeywords,
    InternetKeywords,
    NumericKeywords,
    PathKeywords,
    PaymentKeywords,
    PersonKeywords,
    ScienceKeywords,
    TextKeywords,
    TransportKeywords,
)
from MimesisLibrary.utils import resolve_locale
from MimesisLibrary.version import VERSION


class MimesisLibrary(
    PersonKeywords,
    AddressKeywords,
    InternetKeywords,
    CodeKeywords,
    CryptographicKeywords,
    DatetimeKeywords,
    FinanceKeywords,
    FoodKeywords,
    HardwareKeywords,
    NumericKeywords,
    PathKeywords,
    PaymentKeywords,
    ScienceKeywords,
    TextKeywords,
    TransportKeywords,
    DevelopmentKeywords,
):
    """Robot Framework keyword library for generating fake / synthetic test data
    using the `Mimesis <https://mimesis.name/>`_ data generator.

    = Scope =

    The library scope is ``GLOBAL``: a single set of Mimesis provider instances
    is shared across the entire test run.  This is intentional — Mimesis providers
    are heavy objects that load JSON data files on construction, so reusing them
    is more efficient than re-creating them for every test.

    = Import Parameters =

    | =Parameter= | =Type=  | =Default= | =Description=                              |
    | ``locale``  | ``str`` | ``"en"``  | Default locale for locale-dependent keywords |
    | ``seed``    | ``int`` | ``None``  | RNG seed for reproducible data generation   |

    = Locale Support =

    Locale-dependent keywords (Person, Address, Food, Text, Finance, Datetime)
    accept an optional ``locale`` argument.  Pass any
    `Mimesis locale code <https://mimesis.name/latest/locales.html>`_
    (case-insensitive), for example ``"TR"``, ``"AR"``, ``"DE"``.

    Locale-independent keywords (Internet, Code, Cryptographic, Hardware, etc.)
    silently ignore the ``locale`` argument if passed.

    = Seed / Reproducibility =

    Pass ``seed`` at import time to make data generation reproducible::

        Library    MimesisLibrary    seed=42

    = Examples =

    | Library    MimesisLibrary    locale=TR
    |
    | *** Test Cases ***
    | Mixed Locale Example
    |     ${tr_name}=    Fake Full Name    locale=TR
    |     ${ar_name}=    Fake Full Name    locale=AR
    |     ${uuid}=       Fake UUID
    |     ${ip}=         Fake IPv4
    |     Log Many    ${tr_name}    ${ar_name}    ${uuid}    ${ip}
    """

    # Robot Framework library metadata
    ROBOT_LIBRARY_SCOPE = "GLOBAL"
    ROBOT_LIBRARY_VERSION = VERSION
    ROBOT_LIBRARY_DOC_FORMAT = "reST"

    def __init__(self, locale: str = "en", seed: int | None = None) -> None:
        """Initialise MimesisLibrary and instantiate all Mimesis providers.

        :param locale: Default locale code for locale-dependent keywords (default: ``"en"``).
        :param seed: Optional RNG seed for reproducible data generation.
        """
        # Resolve the locale string to a Locale enum value
        self._locale = resolve_locale(locale)
        self._seed = int(seed) if seed is not None else None

        # Per-call locale providers are cached so a seeded RNG keeps advancing
        self._locale_providers: dict = {}

        # Locale-dependent providers — share the library default locale
        self._person = Person(locale=self._locale, seed=self._seed)
        self._address = Address(locale=self._locale, seed=self._seed)
        self._food = Food(locale=self._locale, seed=self._seed)
        self._text = Text(locale=self._locale, seed=self._seed)
        self._finance = Finance(locale=self._locale, seed=self._seed)
        self._datetime = Datetime(locale=self._locale, seed=self._seed)

        # Locale-independent providers — no locale argument accepted
        self._code = Code(seed=self._seed)
        self._cryptographic = Cryptographic(seed=self._seed)
        self._development = Development(seed=self._seed)
        self._hardware = Hardware(seed=self._seed)
        self._internet = Internet(seed=self._seed)
        self._numeric = Numeric(seed=self._seed)
        self._path = Path(seed=self._seed)
        self._payment = Payment(seed=self._seed)
        self._science = Science(seed=self._seed)
        self._transport = Transport(seed=self._seed)

    # ------------------------------------------------------------------ #
    # Library-level control keywords
    # ------------------------------------------------------------------ #

    def get_mimesis_library_version(self) -> str:
        """Return the installed version of MimesisLibrary.

        :returns: A version string (e.g. ``"1.0.0"``).

        Examples:
        | ${version}= | Get Mimesis Library Version |
        """
        return VERSION

    def set_seed(self, seed: int) -> None:
        """Re-initialise all providers with a new RNG seed.

        Calling this keyword mid-suite allows you to switch between reproducible
        and non-reproducible data generation.

        :param seed: New integer seed value.

        Examples:
        | Set Seed    42
        """
        self._seed = int(seed)
        self._locale_providers.clear()

        # Reinitialise locale-dependent providers with the new seed
        self._person = Person(locale=self._locale, seed=self._seed)
        self._address = Address(locale=self._locale, seed=self._seed)
        self._food = Food(locale=self._locale, seed=self._seed)
        self._text = Text(locale=self._locale, seed=self._seed)
        self._finance = Finance(locale=self._locale, seed=self._seed)
        self._datetime = Datetime(locale=self._locale, seed=self._seed)

        # Reinitialise locale-independent providers
        self._code = Code(seed=self._seed)
        self._cryptographic = Cryptographic(seed=self._seed)
        self._development = Development(seed=self._seed)
        self._hardware = Hardware(seed=self._seed)
        self._internet = Internet(seed=self._seed)
        self._numeric = Numeric(seed=self._seed)
        self._path = Path(seed=self._seed)
        self._payment = Payment(seed=self._seed)
        self._science = Science(seed=self._seed)
        self._transport = Transport(seed=self._seed)
