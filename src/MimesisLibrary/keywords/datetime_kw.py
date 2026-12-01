"""Datetime provider keywords — wraps :class:`mimesis.Datetime`."""

from __future__ import annotations

from mimesis import Datetime

from MimesisLibrary.utils import get_cached_provider


class DatetimeKeywords:
    """Keywords for generating date and time fake data.

    :class:`mimesis.Datetime` is locale-dependent for month and day names.
    Keywords that produce locale-specific output accept an optional ``locale``
    parameter; purely numeric/structural keywords do not.
    """

    def _get_datetime(self, locale: str | None) -> Datetime:
        """Return a Datetime provider, using per-call locale if given."""
        if locale is not None:
            return get_cached_provider(self, Datetime, locale)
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

    def fake_past_date(self, days: int = 30) -> str:
        """Return a random date within the given number of days in the past.

        :param days: Maximum number of days back from today (default: 30).
        :returns: A date string in ``YYYY-MM-DD`` format.

        Examples:
        | ${date}= | Fake Past Date |          |
        | ${date}= | Fake Past Date | days=7   |
        """
        return self._datetime.past_date(days=int(days)).isoformat()  # type: ignore[attr-defined]

    def fake_future_date(self, days: int = 30) -> str:
        """Return a random date within the given number of days in the future.

        :param days: Maximum number of days ahead of today (default: 30).
        :returns: A date string in ``YYYY-MM-DD`` format.

        Examples:
        | ${date}= | Fake Future Date |          |
        | ${date}= | Fake Future Date | days=7   |
        """
        return self._datetime.future_date(days=int(days)).isoformat()  # type: ignore[attr-defined]

    def fake_past_datetime(self, days: int = 30, timezone: str | None = None) -> str:
        """Return a random datetime within the given number of days in the past.

        :param days: Maximum number of days back from now (default: 30).
        :param timezone: Optional timezone name (e.g. ``"Europe/Istanbul"``).
                         Requires the ``pytz`` package.
        :returns: A datetime string in ISO 8601 format.

        Examples:
        | ${dt}= | Fake Past Datetime |                           |
        | ${dt}= | Fake Past Datetime | timezone=Europe/Istanbul  |
        """
        return self._datetime.past_datetime(  # type: ignore[attr-defined]
            days=int(days), timezone=timezone
        ).isoformat()

    def fake_future_datetime(self, days: int = 30, timezone: str | None = None) -> str:
        """Return a random datetime within the given number of days in the future.

        :param days: Maximum number of days ahead of now (default: 30).
        :param timezone: Optional timezone name (e.g. ``"Europe/Istanbul"``).
                         Requires the ``pytz`` package.
        :returns: A datetime string in ISO 8601 format.

        Examples:
        | ${dt}= | Fake Future Datetime |                           |
        | ${dt}= | Fake Future Datetime | timezone=Europe/Istanbul  |
        """
        return self._datetime.future_datetime(  # type: ignore[attr-defined]
            days=int(days), timezone=timezone
        ).isoformat()

    def fake_periodicity(self, locale: str | None = None) -> str:
        """Return a randomly selected periodicity word (e.g. ``"daily"``, ``"weekly"``).

        :param locale: Optional locale code override.
        :returns: A periodicity string.

        Examples:
        | ${period}= | Fake Periodicity |
        """
        return self._get_datetime(locale).periodicity()

    def fake_day_of_month(self) -> int:
        """Return a randomly generated day of the month.

        :returns: An integer from 1 to 31.

        Examples:
        | ${day}= | Fake Day Of Month |
        """
        return self._datetime.day_of_month()  # type: ignore[attr-defined]

    def fake_gmt_offset(self) -> str:
        """Return a randomly generated GMT offset.

        :returns: An offset string (e.g. ``"UTC +03:00"``).

        Examples:
        | ${offset}= | Fake GMT Offset |
        """
        return self._datetime.gmt_offset()  # type: ignore[attr-defined]

    def fake_duration(
        self,
        min_duration: int = 1,
        max_duration: int = 10,
        duration_unit: str = "MINUTES",
    ) -> float:
        """Return a randomly generated duration in seconds.

        :param min_duration: Minimum amount in ``duration_unit`` (default: 1).
        :param max_duration: Maximum amount in ``duration_unit`` (default: 10).
        :param duration_unit: ``"WEEKS"``, ``"DAYS"``, ``"HOURS"``, ``"MINUTES"`` (default),
                              ``"SECONDS"``, ``"MILLISECONDS"`` or ``"MICROSECONDS"``.
        :returns: The duration as a float number of seconds.

        Examples:
        | ${seconds}= | Fake Duration |                                                |
        | ${seconds}= | Fake Duration | min_duration=1 | max_duration=5 | duration_unit=HOURS |
        """
        from mimesis.enums import DurationUnit

        unit = DurationUnit[duration_unit.upper()]
        delta = self._datetime.duration(  # type: ignore[attr-defined]
            min_duration=int(min_duration),
            max_duration=int(max_duration),
            duration_unit=unit,
        )
        return delta.total_seconds()

    def fake_formatted_date(
        self,
        fmt: str = "",
        start: int = 1970,
        end: int = 2025,
        locale: str | None = None,
    ) -> str:
        """Return a randomly generated date formatted with a ``strftime`` pattern.

        :param fmt: ``strftime`` pattern; the locale's date format is used when empty.
        :param start: Earliest year (default: 1970).
        :param end: Latest year (default: 2025).
        :param locale: Optional locale code override.
        :returns: A formatted date string.

        Examples:
        | ${date}= | Fake Formatted Date |                                 |
        | ${date}= | Fake Formatted Date | fmt=%d/%m/%Y                    |
        | ${date}= | Fake Formatted Date | fmt=%d.%m.%Y | start=2000 | end=2010 |
        """
        return self._get_datetime(locale).formatted_date(  # type: ignore[attr-defined]
            fmt=fmt, start=int(start), end=int(end)
        )

    def fake_formatted_datetime(
        self,
        fmt: str = "",
        start: int = 2000,
        end: int = 2025,
        locale: str | None = None,
    ) -> str:
        """Return a randomly generated datetime formatted with a ``strftime`` pattern.

        :param fmt: ``strftime`` pattern; the locale's date and time formats are used when empty.
        :param start: Earliest year (default: 2000).
        :param end: Latest year (default: 2025).
        :param locale: Optional locale code override.
        :returns: A formatted datetime string.

        Examples:
        | ${dt}= | Fake Formatted Datetime |                             |
        | ${dt}= | Fake Formatted Datetime | fmt=%Y-%m-%d %H:%M | start=2020 |
        """
        return self._get_datetime(locale).formatted_datetime(  # type: ignore[attr-defined]
            fmt=fmt, start=int(start), end=int(end)
        )

    def fake_formatted_time(self, fmt: str = "", locale: str | None = None) -> str:
        """Return a randomly generated time formatted with a ``strftime`` pattern.

        :param fmt: ``strftime`` pattern; the locale's time format is used when empty.
        :param locale: Optional locale code override.
        :returns: A formatted time string.

        Examples:
        | ${time}= | Fake Formatted Time |                |
        | ${time}= | Fake Formatted Time | fmt=%H:%M      |
        """
        return self._get_datetime(locale).formatted_time(fmt=fmt)  # type: ignore[attr-defined]

    def fake_timestamp(self, fmt: str = "POSIX") -> str | int:
        """Return a randomly generated timestamp.

        :param fmt: ``"POSIX"`` (default, integer seconds), ``"ISO_8601"`` or ``"RFC_3339"``.
        :returns: An integer for POSIX, otherwise a timestamp string.

        Examples:
        | ${ts}= | Fake Timestamp |                    |
        | ${ts}= | Fake Timestamp | fmt=RFC_3339       |
        """
        from mimesis.enums import TimestampFormat

        ts_format = TimestampFormat[fmt.upper()]
        return self._datetime.timestamp(fmt=ts_format)  # type: ignore[attr-defined]

    def fake_week_date(self, start: int = 2017, end: int = 2026) -> str:
        """Return a randomly generated ISO week date.

        :param start: Earliest year (default: 2017).
        :param end: Latest year (default: 2026).
        :returns: A week date string in ``YYYY-Www`` format (e.g. ``"2024-W15"``).

        Examples:
        | ${week}= | Fake Week Date |                |
        | ${week}= | Fake Week Date | start=2020     |
        """
        return self._datetime.week_date(start=int(start), end=int(end))  # type: ignore[attr-defined]
