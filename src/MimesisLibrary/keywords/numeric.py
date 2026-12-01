"""Numeric provider keywords — wraps :class:`mimesis.Numeric`."""

from __future__ import annotations


class NumericKeywords:
    """Keywords for generating numeric fake data.

    :class:`mimesis.Numeric` is locale-independent.
    """

    def fake_integer(self, start: int = 0, end: int = 9999) -> int:
        """Return a randomly generated integer within the given range.

        :param start: Minimum value (default: 0).
        :param end: Maximum value (default: 9999).
        :returns: An integer value.

        Examples:
        | ${n}= | Fake Integer |           |
        | ${n}= | Fake Integer | end=100   |
        | ${n}= | Fake Integer | start=-50 | end=50 |
        """
        return self._numeric.integer_number(start=int(start), end=int(end))  # type: ignore[attr-defined]

    def fake_float(
        self,
        start: float = 0.0,
        end: float = 1.0,
        precision: int = 15,
    ) -> float:
        """Return a randomly generated float within the given range.

        :param start: Minimum value (default: 0.0).
        :param end: Maximum value (default: 1.0).
        :param precision: Number of decimal places (default: 15).
        :returns: A float value.

        Examples:
        | ${f}= | Fake Float |              |
        | ${f}= | Fake Float | start=1.0    | end=100.0 |
        """
        return self._numeric.float_number(  # type: ignore[attr-defined]
            start=float(start), end=float(end), precision=int(precision)
        )

    def fake_complex_number(
        self,
        start_real: float = 0.0,
        end_real: float = 1.0,
        start_imag: float = 0.0,
        end_imag: float = 1.0,
    ) -> complex:
        """Return a randomly generated complex number.

        :returns: A ``complex`` value.

        Examples:
        | ${c}= | Fake Complex Number |
        """
        return self._numeric.complex_number(  # type: ignore[attr-defined]
            start_real=float(start_real),
            end_real=float(end_real),
            start_imag=float(start_imag),
            end_imag=float(end_imag),
        )

    def fake_decimal_number(
        self,
        start: float = 0.0,
        end: float = 1000.0,
    ) -> str:
        """Return a randomly generated ``Decimal`` number as a string.

        :returns: A decimal number string.

        Examples:
        | ${decimal}= | Fake Decimal Number |
        """
        return str(self._numeric.decimal_number(start=float(start), end=float(end)))  # type: ignore[attr-defined]

    def fake_integers(self, start: int = 0, end: int = 9999, n: int = 10) -> list:
        """Return a list of randomly generated integers.

        :param start: Minimum value (default: 0).
        :param end: Maximum value (default: 9999).
        :param n: Number of integers to generate (default: 10).
        :returns: A list of integer values.

        Examples:
        | ${nums}= | Fake Integers |        |
        | ${nums}= | Fake Integers | n=5    |
        """
        return self._numeric.integers(start=int(start), end=int(end), n=int(n))  # type: ignore[attr-defined]

    def fake_floats(self, n: int = 10, start: float = 0.0, end: float = 1.0) -> list:
        """Return a list of randomly generated floats.

        :param n: Number of values (default: 10).
        :returns: A list of float values.

        Examples:
        | ${floats}= | Fake Floats |      |
        | ${floats}= | Fake Floats | n=5  |
        """
        return self._numeric.floats(n=int(n), start=float(start), end=float(end))  # type: ignore[attr-defined]

    def fake_complexes(
        self,
        n: int = 10,
        start_real: float = 0.0,
        end_real: float = 1.0,
        start_imag: float = 0.0,
        end_imag: float = 1.0,
        precision_real: int = 15,
        precision_imag: int = 15,
    ) -> list:
        """Return a list of randomly generated complex numbers.

        :param n: Number of values (default: 10).
        :param start_real: Minimum real part (default: 0.0).
        :param end_real: Maximum real part (default: 1.0).
        :param start_imag: Minimum imaginary part (default: 0.0).
        :param end_imag: Maximum imaginary part (default: 1.0).
        :param precision_real: Decimal places of the real part (default: 15).
        :param precision_imag: Decimal places of the imaginary part (default: 15).
        :returns: A list of ``complex`` values.

        Examples:
        | ${values}= | Fake Complexes |                       |
        | ${values}= | Fake Complexes | n=3 | start_real=1.0 | end_real=2.0 |
        """
        return self._numeric.complexes(  # type: ignore[attr-defined]
            n=int(n),
            start_real=float(start_real),
            end_real=float(end_real),
            start_imag=float(start_imag),
            end_imag=float(end_imag),
            precision_real=int(precision_real),
            precision_imag=int(precision_imag),
        )

    def fake_decimals(self, n: int = 10, start: float = 0.0, end: float = 1000.0) -> list:
        """Return a list of randomly generated decimal numbers as strings.

        :param n: Number of values (default: 10).
        :param start: Minimum value (default: 0.0).
        :param end: Maximum value (default: 1000.0).
        :returns: A list of decimal number strings.

        Examples:
        | ${values}= | Fake Decimals |             |
        | ${values}= | Fake Decimals | n=5 | end=10 |
        """
        return [
            str(value)
            for value in self._numeric.decimals(  # type: ignore[attr-defined]
                n=int(n), start=float(start), end=float(end)
            )
        ]

    def fake_matrix(self, m: int = 10, n: int = 10, num_type: str = "FLOAT") -> list:
        """Return a randomly generated ``m`` x ``n`` matrix of numbers.

        :param m: Number of rows (default: 10).
        :param n: Number of columns (default: 10).
        :param num_type: ``"FLOAT"`` (default), ``"INTEGER"``, ``"COMPLEX"`` or ``"DECIMAL"``.
        :returns: A list of ``m`` rows, each a list of ``n`` values.

        Examples:
        | ${matrix}= | Fake Matrix |                              |
        | ${matrix}= | Fake Matrix | m=2 | n=3 | num_type=INTEGER |
        """
        from mimesis.enums import NumType

        kind = NumType[num_type.upper()]
        return self._numeric.matrix(m=int(m), n=int(n), num_type=kind)  # type: ignore[attr-defined]

    def fake_increment(self, accumulator: str | None = None) -> int:
        """Return the next value of a named incrementing counter.

        Each call with the same ``accumulator`` returns a larger number. Calls without
        an accumulator share a single default counter.

        :param accumulator: Optional counter name.
        :returns: An integer counter value.

        Examples:
        | ${n}= | Fake Increment |                  |
        | ${n}= | Fake Increment | accumulator=ids  |
        """
        return self._numeric.increment(accumulator=accumulator)  # type: ignore[attr-defined]
