"""Datetime provider keywords — wraps :class:`mimesis.Datetime`."""

from __future__ import annotations

from mimesis import Datetime

from MimesisLibrary.utils import resolve_locale


class DatetimeKeywords:
    """Keywords for generating date and time fake data.

    :class:`mimesis.Datetime` is locale-dependent for month and day names.
    Keywords that produce locale-specific output accept an optional ``locale``
    parameter; purely numeric/structural keywords do not.
    """

    def _get_datetime(self, locale: str | None) -> Datetime:
        """Return a Datetime provider, using per-call locale if given."""
        seed = getattr(self, "_seed", None)
        if locale is not None:
            return Datetime(locale=resolve_locale(locale), seed=seed)
        return self._datetime  # type: ignore[attr-defined]

    def fake_date(self, start: int = 1970, end: int = 2025) -> str:
        """Return a randomly generated date as an ISO 8601 string.

        :param start: Earliest year (default: 1970).
        :param end: Latest year (default: 2025).
        :returns: A date string in ``YYYY-MM-DD`` format.

        Examples:
        | ${date}= | Fake Date |           |
        | ${date}= | Fake Date | start=2000 | end=2024 |
        """
        # Convert the date object to an ISO string for Robot Framework compatibility
        return self._datetime.date(start=int(start), end=int(end)).isoformat()  # type: ignore[attr-defined]

    def fake_time(self) -> str:
        """Return a randomly generated time as an ISO 8601 string.

        :returns: A time string in ``HH:MM:SS`` format.

        Examples:
        | ${time}= | Fake Time |
        """
        return self._datetime.time().isoformat()  # type: ignore[attr-defined]

    def fake_datetime(self, start: int = 2000, end: int = 2025) -> str:
        """Return a randomly generated datetime as an ISO 8601 string.

        :param start: Earliest year (default: 2000).
        :param end: Latest year (default: 2025).
        :returns: A datetime string in ``YYYY-MM-DDTHH:MM:SS`` format.

        Examples:
        | ${dt}= | Fake Datetime |
        | ${dt}= | Fake Datetime | start=2020 | end=2024 |
        """
        return self._datetime.datetime(start=int(start), end=int(end)).isoformat()  # type: ignore[attr-defined]

    def fake_timezone(self) -> str:
        """Return a randomly selected IANA timezone name.

        :returns: A timezone string (e.g. ``"Europe/Istanbul"``).

        Examples:
        | ${tz}= | Fake Timezone |
        """
        return self._datetime.timezone()  # type: ignore[attr-defined]

    def fake_month(self, locale: str | None = None) -> str:
        """Return a randomly selected month name.

        :param locale: Optional locale code override (affects the language of the name).
        :returns: A month name string.

        Examples:
        | ${month}= | Fake Month |           |
        | ${month}= | Fake Month | locale=TR |
        """
        return self._get_datetime(locale).month()

    def fake_day_of_week(self, locale: str | None = None) -> str:
        """Return a randomly selected day-of-week name.

        :param locale: Optional locale code override.
        :returns: A day name string.

        Examples:
        | ${day}= | Fake Day Of Week |           |
        | ${day}= | Fake Day Of Week | locale=DE |
        """
        return self._get_datetime(locale).day_of_week()

    def fake_year(self, minimum: int = 1990, maximum: int = 2025) -> int:
        """Return a randomly generated year as an integer.

        :param minimum: Minimum year (default: 1990).
        :param maximum: Maximum year (default: 2025).
        :returns: An integer year.

        Examples:
        | ${year}= | Fake Year |              |
        | ${year}= | Fake Year | minimum=2000 |
        """
        return self._datetime.year(minimum=int(minimum), maximum=int(maximum))  # type: ignore[attr-defined]

    def fake_century(self) -> str:
        """Return a randomly selected century string (e.g. ``"XXI"``).

        :returns: A Roman-numeral century string.

        Examples:
        | ${century}= | Fake Century |
        """
        return self._datetime.century()  # type: ignore[attr-defined]

    def fake_periodicity(self, locale: str | None = None) -> str:
        """Return a randomly selected periodicity word (e.g. ``"daily"``, ``"weekly"``).

        :param locale: Optional locale code override.
        :returns: A periodicity string.

        Examples:
        | ${period}= | Fake Periodicity |
        """
        return self._get_datetime(locale).periodicity()
