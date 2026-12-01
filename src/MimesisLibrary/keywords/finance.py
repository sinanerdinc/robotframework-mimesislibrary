"""Finance provider keywords — wraps :class:`mimesis.Finance`."""

from __future__ import annotations

from decimal import Decimal

from mimesis import Finance

from MimesisLibrary.utils import get_cached_provider


class FinanceKeywords:
    """Keywords for generating finance-related fake data.

    :class:`mimesis.Finance` is locale-dependent; keywords accept an optional
    ``locale`` parameter to override the library default.
    """

    def _get_finance(self, locale: str | None) -> Finance:
        """Return a Finance provider, using per-call locale if given."""
        if locale is not None:
            return get_cached_provider(self, Finance, locale)
        return self._finance  # type: ignore[attr-defined]

    def fake_bank_account(self, locale: str | None = None) -> str:
        """Return a randomly generated bank name.

        :param locale: Optional locale code override.
        :returns: A bank name string.

        Examples:
        | ${bank}= | Fake Bank Account |           |
        | ${bank}= | Fake Bank Account | locale=TR |
        """
        # bank_account_number() was removed in mimesis 21.x; bank() returns the bank name
        return self._get_finance(locale).bank()

    def fake_currency_code(self, locale: str | None = None) -> str:
        """Return a randomly selected ISO 4217 currency code.

        :param locale: Optional locale code override.
        :returns: A currency code string (e.g. ``"USD"``, ``"TRY"``).

        Examples:
        | ${code}= | Fake Currency Code |
        """
        return self._get_finance(locale).currency_iso_code()

    def fake_currency_symbol(self, locale: str | None = None) -> str:
        """Return a randomly selected currency symbol.

        :param locale: Optional locale code override.
        :returns: A currency symbol string (e.g. ``"$"``, ``"€"``).

        Examples:
        | ${symbol}= | Fake Currency Symbol |
        """
        return self._get_finance(locale).currency_symbol()

    def fake_stock_name(self, locale: str | None = None) -> str:
        """Return a randomly selected stock / company name.

        :param locale: Optional locale code override.
        :returns: A stock name string.

        Examples:
        | ${stock}= | Fake Stock Name |
        """
        return self._get_finance(locale).stock_name()

    def fake_stock_ticker(self, locale: str | None = None) -> str:
        """Return a randomly generated stock ticker symbol.

        :param locale: Optional locale code override.
        :returns: A ticker string (e.g. ``"AAPL"``).

        Examples:
        | ${ticker}= | Fake Stock Ticker |
        """
        return self._get_finance(locale).stock_ticker()

    def fake_cryptocurrency_symbol(self) -> str:
        """Return a randomly selected cryptocurrency symbol.

        :returns: A crypto symbol string (e.g. ``"BTC"``, ``"ETH"``).

        Examples:
        | ${crypto}= | Fake Cryptocurrency Symbol |
        """
        return self._finance.cryptocurrency_symbol()  # type: ignore[attr-defined]

    def fake_price(
        self,
        minimum: float = 10.0,
        maximum: float = 1000.0,
        precision: int = 2,
        as_decimal: bool = False,
    ) -> float | Decimal:
        """Return a randomly generated price.

        :param minimum: Minimum price value (default: 10.0).
        :param maximum: Maximum price value (default: 1000.0).
        :param precision: Number of decimal places (default: 2).
        :param as_decimal: When ``True`` returns a ``Decimal`` instead of a ``float``.
        :returns: A price number.

        Examples:
        | ${price}= | Fake Price |                |
        | ${price}= | Fake Price | maximum=500.0  |
        | ${price}= | Fake Price | precision=4 | as_decimal=True |
        """
        return self._finance.price(  # type: ignore[attr-defined]
            minimum=float(minimum),
            maximum=float(maximum),
            precision=int(precision),
            as_decimal=bool(as_decimal),
        )

    def fake_company(self, locale: str | None = None) -> str:
        """Return a randomly generated company name.

        :param locale: Optional locale code override.
        :returns: A company name string.

        Examples:
        | ${company}= | Fake Company |           |
        | ${company}= | Fake Company | locale=DE |
        """
        return self._get_finance(locale).company()

    def fake_company_type(self, locale: str | None = None, abbr: bool = False) -> str:
        """Return a randomly generated business entity type.

        :param locale: Optional locale code override.
        :param abbr: When ``True`` returns the abbreviated form (default: ``False``).
        :returns: A company type string (e.g. ``"Limited liability company"``).

        Examples:
        | ${type}= | Fake Company Type |                  |
        | ${type}= | Fake Company Type | abbr=True        |
        """
        return self._get_finance(locale).company_type(abbr=bool(abbr))

    def fake_stock_exchange(self, locale: str | None = None) -> str:
        """Return a randomly generated stock exchange name.

        :param locale: Optional locale code override.
        :returns: A stock exchange name or abbreviation (e.g. ``"NYSE"``).

        Examples:
        | ${exchange}= | Fake Stock Exchange |
        """
        return self._get_finance(locale).stock_exchange()

    def fake_cryptocurrency_iso_code(self) -> str:
        """Return a randomly selected cryptocurrency ISO code.

        :returns: A cryptocurrency code string (e.g. ``"BTC"``).

        Examples:
        | ${code}= | Fake Cryptocurrency ISO Code |
        """
        return self._finance.cryptocurrency_iso_code()  # type: ignore[attr-defined]

    def fake_price_in_btc(
        self,
        minimum: float = 0.0,
        maximum: float = 2.0,
        precision: int = 8,
        as_decimal: bool = False,
    ) -> float | Decimal:
        """Return a randomly generated price in BTC.

        :param minimum: Minimum amount (default: 0.0).
        :param maximum: Maximum amount (default: 2.0).
        :param precision: Number of decimal places (default: 8).
        :param as_decimal: When ``True`` returns a ``Decimal`` instead of a ``float``.
        :returns: A BTC amount.

        Examples:
        | ${btc}= | Fake Price In BTC |                                         |
        | ${btc}= | Fake Price In BTC | maximum=0.5 | precision=4 | as_decimal=True |
        """
        return self._finance.price_in_btc(  # type: ignore[attr-defined]
            minimum=float(minimum),
            maximum=float(maximum),
            precision=int(precision),
            as_decimal=bool(as_decimal),
        )
