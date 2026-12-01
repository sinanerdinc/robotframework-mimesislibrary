"""Transport provider keywords — wraps :class:`mimesis.Transport`."""

from __future__ import annotations


class TransportKeywords:
    """Keywords for generating transport-related fake data.

    :class:`mimesis.Transport` is locale-independent.
    """

    def fake_car(self) -> str:
        """Return a randomly selected car model name.

        :returns: A car model string (e.g. ``"Toyota Camry"``).

        Examples:
        | ${car}= | Fake Car |
        """
        return self._transport.car()  # type: ignore[attr-defined]

    def fake_vehicle_manufacturer(self) -> str:
        """Return a randomly selected vehicle manufacturer name.

        :returns: A manufacturer name string (e.g. ``"Ford"``, ``"BMW"``).

        Examples:
        | ${brand}= | Fake Vehicle Manufacturer |
        """
        return self._transport.manufacturer()  # type: ignore[attr-defined]

    def fake_vehicle_registration_code(self) -> str:
        """Return a randomly generated vehicle registration (country) code.

        :returns: A short registration code string (e.g. ``"TR"``, ``"D"``).

        Examples:
        | ${code}= | Fake Vehicle Registration Code |
        """
        return self._transport.vehicle_registration_code()  # type: ignore[attr-defined]

    def fake_airplane(self) -> str:
        """Return a randomly selected airplane model name.

        :returns: An airplane model string (e.g. ``"Boeing 737"``).

        Examples:
        | ${plane}= | Fake Airplane |
        """
        return self._transport.airplane()  # type: ignore[attr-defined]
