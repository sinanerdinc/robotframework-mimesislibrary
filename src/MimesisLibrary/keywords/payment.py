"""Payment provider keywords — wraps :class:`mimesis.Payment`."""

from __future__ import annotations


class PaymentKeywords:
    """Keywords for generating payment-related fake data.

    :class:`mimesis.Payment` is locale-independent.

    .. warning::
        The generated data is for testing purposes only and is not valid for
        real financial transactions.
    """

    def fake_credit_card_number(self, card_type: str = "VISA") -> str:
        """Return a randomly generated credit card number.

        :param card_type: Card network type — ``"VISA"`` (default), ``"MASTERCARD"``,
                          ``"AMEX"``, ``"DISCOVER"``.
        :returns: A credit card number string (digits only, no spaces).

        Examples:
        | ${cc}= | Fake Credit Card Number |                          |
        | ${cc}= | Fake Credit Card Number | card_type=MASTERCARD     |
        """
        from mimesis.enums import CardType

        ctype = CardType[card_type.upper()]
        return self._payment.credit_card_number(card_type=ctype)  # type: ignore[attr-defined]

    def fake_credit_card_expiration_date(
        self,
        minimum: int = 2024,
        maximum: int = 2030,
    ) -> str:
        """Return a randomly generated credit card expiration date.

        :param minimum: Minimum expiration year (default: 2024).
        :param maximum: Maximum expiration year (default: 2030).
        :returns: An expiration date string in ``MM/YY`` format.

        Examples:
        | ${exp}= | Fake Credit Card Expiration Date |
        """
        return self._payment.credit_card_expiration_date(  # type: ignore[attr-defined]
            minimum=int(minimum), maximum=int(maximum)
        )

    def fake_cvv(self) -> str:
        """Return a randomly generated CVV security code.

        :returns: A 3-digit CVV string.

        Examples:
        | ${cvv}= | Fake CVV |
        """
        return self._payment.cvv()  # type: ignore[attr-defined]

    def fake_credit_card_network(self) -> str:
        """Return a randomly selected credit card network name.

        :returns: A network name string (e.g. ``"Visa"``, ``"Mastercard"``).

        Examples:
        | ${network}= | Fake Credit Card Network |
        """
        return self._payment.credit_card_network()  # type: ignore[attr-defined]

    def fake_bitcoin_address(self) -> str:
        """Return a randomly generated Bitcoin wallet address.

        :returns: A Bitcoin address string.

        Examples:
        | ${btc}= | Fake Bitcoin Address |
        """
        return self._payment.bitcoin_address()  # type: ignore[attr-defined]

    def fake_ethereum_address(self) -> str:
        """Return a randomly generated Ethereum wallet address.

        :returns: An Ethereum address string starting with ``"0x"``.

        Examples:
        | ${eth}= | Fake Ethereum Address |
        """
        return self._payment.ethereum_address()  # type: ignore[attr-defined]

    def fake_paypal_url(self) -> str:
        """Return a randomly generated PayPal payment URL.

        :returns: A PayPal URL string.

        Examples:
        | ${paypal}= | Fake PayPal URL |
        """
        return self._payment.paypal()  # type: ignore[attr-defined]
