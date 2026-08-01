"""Address provider keywords — wraps :class:`mimesis.Address`."""

from __future__ import annotations

from mimesis import Address

from MimesisLibrary.utils import resolve_locale


class AddressKeywords:
    """Keywords for generating address-related fake data.

    All keywords accept an optional ``locale`` argument that overrides the
    library-level default locale for that single call.
    """

    def _get_address(self, locale: str | None) -> Address:
        """Return an Address provider, using per-call locale if given."""
        seed = getattr(self, "_seed", None)
        if locale is not None:
            return Address(locale=resolve_locale(locale), seed=seed)
        return self._address  # type: ignore[attr-defined]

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
