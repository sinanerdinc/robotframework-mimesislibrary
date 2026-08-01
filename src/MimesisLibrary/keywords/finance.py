"""Finance provider keywords — wraps :class:`mimesis.Finance`."""

from __future__ import annotations

from mimesis import Finance

from MimesisLibrary.utils import resolve_locale


class FinanceKeywords:
    """Keywords for generating finance-related fake data.

    :class:`mimesis.Finance` is locale-dependent; keywords accept an optional
    ``locale`` parameter to override the library default.
    """

    def _get_finance(self, locale: str | None) -> Finance:
        """Return a Finance provider, using per-call locale if given."""
        seed = getattr(self, "_seed", None)
        if locale is not None:
            return Finance(locale=resolve_locale(locale), seed=seed)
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

    def fake_currency_name(self, locale: str | None = None) -> str:
        """Return a randomly selected currency name.

        :param locale: Optional locale code override.
        :returns: A currency name string (e.g. ``"US Dollar"``).

        Examples:
        | ${currency}= | Fake Currency Name |
        """
        return self._get_finance(locale).currency_symbol()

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

    def fake_cryptocurrency_name(self) -> str:
        """Return a randomly selected cryptocurrency name.

        :returns: A cryptocurrency name string (e.g. ``"Bitcoin"``).

        Examples:
        | ${crypto}= | Fake Cryptocurrency Name |
        """
        return self._finance.cryptocurrency_name()  # type: ignore[attr-defined]

    def fake_price(
        self,
        minimum: float = 10.0,
        maximum: float = 1000.0,
    ) -> str:
        """Return a randomly generated price string.

        :param minimum: Minimum price value (default: 10.0).
        :param maximum: Maximum price value (default: 1000.0).
        :returns: A price string including currency symbol.

        Examples:
        | ${price}= | Fake Price |                |
        | ${price}= | Fake Price | maximum=500.0  |
        """
        return self._finance.price(minimum=float(minimum), maximum=float(maximum))  # type: ignore[attr-defined]
