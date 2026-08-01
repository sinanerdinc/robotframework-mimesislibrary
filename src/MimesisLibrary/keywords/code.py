"""Code provider keywords — wraps :class:`mimesis.Code`."""

from __future__ import annotations


class CodeKeywords:
    """Keywords for generating various code and barcode fake data.

    :class:`mimesis.Code` is locale-independent; these keywords do not
    accept a ``locale`` parameter.
    """

    def fake_ean(self, fmt: str = "EAN13") -> str:
        """Return a randomly generated EAN barcode.

        :param fmt: EAN format — ``"EAN13"`` (default) or ``"EAN8"``.
        :returns: An EAN barcode string.

        Examples:
        | ${ean}= | Fake EAN |          |
        | ${ean}= | Fake EAN | fmt=EAN8 |
        """
        from mimesis.enums import EANFormat

        ean_format = EANFormat[fmt.upper()]
        return self._code.ean(fmt=ean_format)  # type: ignore[attr-defined]

    def fake_imei(self) -> str:
        """Return a randomly generated IMEI number.

        :returns: A 15-digit IMEI string.

        Examples:
        | ${imei}= | Fake IMEI |
        """
        return self._code.imei()  # type: ignore[attr-defined]

    def fake_isbn(self, fmt: str = "ISBN13") -> str:
        """Return a randomly generated ISBN number.

        :param fmt: ISBN format — ``"ISBN13"`` (default) or ``"ISBN10"``.
        :returns: An ISBN string.

        Examples:
        | ${isbn}= | Fake ISBN |            |
        | ${isbn}= | Fake ISBN | fmt=ISBN10 |
        """
        from mimesis.enums import ISBNFormat

        isbn_format = ISBNFormat[fmt.upper()]
        return self._code.isbn(fmt=isbn_format)  # type: ignore[attr-defined]

    def fake_pin(self, mask: str = "####") -> str:
        """Return a randomly generated PIN code.

        :param mask: Digit mask — ``"#"`` is replaced with a random digit.
                     Default is ``"####"`` (4-digit PIN).
        :returns: A PIN string.

        Examples:
        | ${pin}= | Fake PIN |            |
        | ${pin}= | Fake PIN | mask=###### |
        """
        return self._code.pin(mask=mask)  # type: ignore[attr-defined]

    def fake_locale_code(self) -> str:
        """Return a randomly selected locale code string (e.g. ``"en-US"``).

        :returns: A locale code string.

        Examples:
        | ${lc}= | Fake Locale Code |
        """
        return self._code.locale_code()  # type: ignore[attr-defined]

    def fake_issn(self) -> str:
        """Return a randomly generated ISSN number.

        :returns: An ISSN string.

        Examples:
        | ${issn}= | Fake ISSN |
        """
        return self._code.issn()  # type: ignore[attr-defined]
