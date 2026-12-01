"""Address provider keywords — wraps :class:`mimesis.Address`."""

from __future__ import annotations

from mimesis import Address

from MimesisLibrary.utils import get_cached_provider


class AddressKeywords:
    """Keywords for generating address-related fake data.

    All keywords accept an optional ``locale`` argument that overrides the
    library-level default locale for that single call.
    """

    def _get_address(self, locale: str | None) -> Address:
        """Return an Address provider, using per-call locale if given."""
        if locale is not None:
            return get_cached_provider(self, Address, locale)
        return self._address  # type: ignore[attr-defined]

    def fake_secondary_address(self, locale: str | None = None) -> str:
        """Return a randomly generated secondary address (e.g. apartment or unit).

        :param locale: Optional locale code override.
        :returns: A secondary address string (e.g. ``"Unit 64"``).

        Examples:
        | ${unit}= | Fake Secondary Address |
        """
        return self._get_address(locale).secondary_address()

    def fake_city(self, locale: str | None = None) -> str:
        """Return a randomly selected city name.

        :param locale: Optional locale code override.
        :returns: A city name string.

        Examples:
        | ${city}= | Fake City |           |
        | ${city}= | Fake City | locale=TR |
        """
        return self._get_address(locale).city()

    def fake_country(self, locale: str | None = None) -> str:
        """Return a randomly selected country name.

        :param locale: Optional locale code override.
        :returns: A country name string.

        Examples:
        | ${country}= | Fake Country |           |
        | ${country}= | Fake Country | locale=DE |
        """
        return self._get_address(locale).country()

    def fake_country_code(self, locale: str | None = None) -> str:
        """Return a randomly selected ISO country code.

        :param locale: Optional locale code override.
        :returns: A two-letter country code string (e.g. ``"TR"``).

        Examples:
        | ${code}= | Fake Country Code |
        """
        return self._get_address(locale).country_code()

    def fake_street_name(self, locale: str | None = None) -> str:
        """Return a randomly generated street name.

        :param locale: Optional locale code override.
        :returns: A street name string.

        Examples:
        | ${street}= | Fake Street Name |           |
        | ${street}= | Fake Street Name | locale=FR |
        """
        return self._get_address(locale).street_name()

    def fake_street_number(self) -> str:
        """Return a randomly generated street (building) number.

        :returns: A street number string.

        Examples:
        | ${number}= | Fake Street Number |
        """
        return self._address.street_number()  # type: ignore[attr-defined]

    def fake_street_suffix(self, locale: str | None = None) -> str:
        """Return a randomly selected street suffix (e.g. ``"Avenue"``).

        :param locale: Optional locale code override.
        :returns: A street suffix string.

        Examples:
        | ${suffix}= | Fake Street Suffix |
        """
        return self._get_address(locale).street_suffix()

    def fake_address(self, locale: str | None = None) -> str:
        """Return a full randomly generated address string.

        :param locale: Optional locale code override.
        :returns: A full address string.

        Examples:
        | ${addr}= | Fake Address |           |
        | ${addr}= | Fake Address | locale=TR |
        """
        return self._get_address(locale).address()

    def fake_zip_code(self, locale: str | None = None) -> str:
        """Return a randomly generated postal / ZIP code.

        :param locale: Optional locale code override.
        :returns: A ZIP/postal code string.

        Examples:
        | ${zip}= | Fake Zip Code |           |
        | ${zip}= | Fake Zip Code | locale=DE |
        """
        return self._get_address(locale).zip_code()

    def fake_state(self, locale: str | None = None) -> str:
        """Return a randomly selected state, province or region name.

        :param locale: Optional locale code override.
        :returns: A state/region name string.

        Examples:
        | ${state}= | Fake State |
        """
        return self._get_address(locale).state()

    def fake_latitude(self) -> float:
        """Return a randomly generated latitude coordinate.

        :returns: A float in the range ``[-90.0, 90.0]``.

        Examples:
        | ${lat}= | Fake Latitude |
        """
        return self._address.latitude()  # type: ignore[attr-defined]

    def fake_longitude(self) -> float:
        """Return a randomly generated longitude coordinate.

        :returns: A float in the range ``[-180.0, 180.0]``.

        Examples:
        | ${lon}= | Fake Longitude |
        """
        return self._address.longitude()  # type: ignore[attr-defined]

    def fake_coordinates(self) -> dict:
        """Return a dict with randomly generated ``latitude`` and ``longitude``.

        :returns: A dictionary ``{"latitude": float, "longitude": float}``.

        Examples:
        | ${coords}= | Fake Coordinates |
        | Log         | ${coords["latitude"]} |
        """
        return self._address.coordinates()  # type: ignore[attr-defined]

    def fake_continent(self, locale: str | None = None) -> str:
        """Return a randomly selected continent name.

        :param locale: Optional locale code override.
        :returns: A continent name string.

        Examples:
        | ${cont}= | Fake Continent |
        """
        return self._get_address(locale).continent()

    def fake_calling_code(self) -> str:
        """Return a randomly selected international calling code.

        :returns: A calling code string (e.g. ``"+90"``).

        Examples:
        | ${code}= | Fake Calling Code |
        """
        return self._address.calling_code()  # type: ignore[attr-defined]

    def fake_country_emoji_flag(self) -> str:
        """Return a randomly selected country emoji flag.

        :returns: An emoji flag string (e.g. ``"🇹🇷"``).

        Examples:
        | ${flag}= | Fake Country Emoji Flag |
        """
        return self._address.country_emoji_flag()  # type: ignore[attr-defined]

    def fake_default_country(self, locale: str | None = None) -> str:
        """Return the country name associated with the locale.

        :param locale: Optional locale code override.
        :returns: A country name string (e.g. ``"Türkiye"`` for ``TR``).

        Examples:
        | ${country}= | Fake Default Country |           |
        | ${country}= | Fake Default Country | locale=TR |
        """
        return self._get_address(locale).default_country()

    def fake_iata_code(self) -> str:
        """Return a randomly generated IATA airport code.

        :returns: A three-letter IATA code string (e.g. ``"ABL"``).

        Examples:
        | ${code}= | Fake IATA Code |
        """
        return self._address.iata_code()  # type: ignore[attr-defined]

    def fake_icao_code(self) -> str:
        """Return a randomly generated ICAO airport code.

        :returns: A four-letter ICAO code string (e.g. ``"CYVV"``).

        Examples:
        | ${code}= | Fake ICAO Code |
        """
        return self._address.icao_code()  # type: ignore[attr-defined]

    def fake_postal_code(self, locale: str | None = None) -> str:
        """Return a randomly generated postal code for the locale.

        :param locale: Optional locale code override.
        :returns: A postal code string.

        Examples:
        | ${postal}= | Fake Postal Code |           |
        | ${postal}= | Fake Postal Code | locale=JA |
        """
        return self._get_address(locale).postal_code()

    def fake_federal_subject(self, locale: str | None = None) -> str:
        """Return a randomly selected federal subject (state-level region).

        :param locale: Optional locale code override.
        :returns: A federal subject name string.

        Examples:
        | ${subject}= | Fake Federal Subject |           |
        | ${subject}= | Fake Federal Subject | locale=RU |
        """
        return self._get_address(locale).federal_subject()

    def fake_prefecture(self, locale: str | None = None) -> str:
        """Return a randomly selected prefecture name.

        :param locale: Optional locale code override.
        :returns: A prefecture name string.

        Examples:
        | ${prefecture}= | Fake Prefecture |           |
        | ${prefecture}= | Fake Prefecture | locale=JA |
        """
        return self._get_address(locale).prefecture()

    def fake_province(self, locale: str | None = None) -> str:
        """Return a randomly selected province name.

        :param locale: Optional locale code override.
        :returns: A province name string.

        Examples:
        | ${province}= | Fake Province |           |
        | ${province}= | Fake Province | locale=TR |
        """
        return self._get_address(locale).province()

    def fake_region(self, locale: str | None = None) -> str:
        """Return a randomly selected region name.

        :param locale: Optional locale code override.
        :returns: A region name string.

        Examples:
        | ${region}= | Fake Region |           |
        | ${region}= | Fake Region | locale=DE |
        """
        return self._get_address(locale).region()
