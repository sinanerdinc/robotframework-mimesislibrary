"""Internet provider keywords — wraps :class:`mimesis.Internet`."""

from __future__ import annotations

from mimesis.enums import TLDType


class InternetKeywords:
    """Keywords for generating internet-related fake data.

    :class:`mimesis.Internet` is locale-independent, so these keywords do
    not accept a ``locale`` parameter.
    """

    def fake_ipv4(self) -> str:
        """Return a randomly generated IPv4 address string.

        :returns: An IPv4 address (e.g. ``"192.168.1.42"``).

        Examples:
        | ${ip}= | Fake IPv4 |
        """
        return self._internet.ip_v4()  # type: ignore[attr-defined]

    def fake_ipv4_with_port(self) -> str:
        """Return a randomly generated IPv4 address with a port number.

        :returns: A string like ``"192.168.1.42:8080"``.

        Examples:
        | ${ip_port}= | Fake IPv4 With Port |
        """
        return self._internet.ip_v4_with_port()  # type: ignore[attr-defined]

    def fake_ipv6(self) -> str:
        """Return a randomly generated IPv6 address string.

        :returns: An IPv6 address string.

        Examples:
        | ${ip}= | Fake IPv6 |
        """
        return self._internet.ip_v6()  # type: ignore[attr-defined]

    def fake_mac_address(self) -> str:
        """Return a randomly generated MAC address string.

        :returns: A MAC address (e.g. ``"00:1A:2B:3C:4D:5E"``).

        Examples:
        | ${mac}= | Fake MAC Address |
        """
        return self._internet.mac_address()  # type: ignore[attr-defined]

    def fake_url(self, tld_type: str = "GTLD") -> str:
        """Return a randomly generated URL.

        :param tld_type: TLD category — ``"GTLD"`` (default), ``"CCTLD"``,
                         ``"GEOTLD"``, ``"UTLD"``, ``"STLD"``.
        :returns: A URL string.

        Examples:
        | ${url}= | Fake URL |                  |
        | ${url}= | Fake URL | tld_type=CCTLD   |
        """
        tld = TLDType[tld_type.upper()]
        return self._internet.url(tld_type=tld)  # type: ignore[attr-defined]

    def fake_domain_name(self, tld_type: str = "GTLD") -> str:
        """Return a randomly generated domain name.

        :param tld_type: TLD category — ``"GTLD"`` (default), ``"CCTLD"``, etc.
        :returns: A domain name string (e.g. ``"example.com"``).        

        Examples:
        | ${domain}= | Fake Domain Name |
        """
        # domain_name() was removed in mimesis 21.x; hostname() is the available equivalent
        return self._internet.hostname()  # type: ignore[attr-defined]

    def fake_slug(self) -> str:
        """Return a randomly generated URL slug.

        :returns: A slug string (e.g. ``"super-cool-post"``).

        Examples:
        | ${slug}= | Fake Slug |
        """
        return self._internet.slug()  # type: ignore[attr-defined]

    def fake_user_agent(self) -> str:
        """Return a randomly selected HTTP User-Agent header string.

        :returns: A user-agent string.

        Examples:
        | ${ua}= | Fake User Agent |
        """
        return self._internet.user_agent()  # type: ignore[attr-defined]

    def fake_http_method(self) -> str:
        """Return a randomly selected HTTP method.

        :returns: An HTTP method string (e.g. ``"GET"``, ``"POST"``).

        Examples:
        | ${method}= | Fake HTTP Method |
        """
        return self._internet.http_method()  # type: ignore[attr-defined]

    def fake_http_status_code(self) -> int:
        """Return a randomly selected HTTP status code.

        :returns: An integer HTTP status code (e.g. ``200``, ``404``).

        Examples:
        | ${code}= | Fake HTTP Status Code |
        """
        return self._internet.http_status_code()  # type: ignore[attr-defined]

    def fake_http_status_message(self) -> str:
        """Return a randomly selected HTTP status message.

        :returns: An HTTP status message string (e.g. ``"OK"``, ``"Not Found"``).

        Examples:
        | ${msg}= | Fake HTTP Status Message |
        """
        return self._internet.http_status_message()  # type: ignore[attr-defined]

    def fake_port(self, port_range: str = "ALL") -> int:
        """Return a randomly selected port number.

        :param port_range: Port range — ``"ALL"`` (default), ``"WELL_KNOWN"``,
                           ``"EPHEMERAL"``, ``"REGISTERED"``.
        :returns: An integer port number.

        Examples:
        | ${port}= | Fake Port |                       |
        | ${port}= | Fake Port | port_range=WELL_KNOWN |
        """
        from mimesis.enums import PortRange

        pr = PortRange[port_range.upper()]
        return self._internet.port(port_range=pr)  # type: ignore[attr-defined]

    def fake_emoji(self) -> str:
        """Return a randomly selected emoji character.

        :returns: A single emoji string.

        Examples:
        | ${emoji}= | Fake Emoji |
        """
        return self._internet.emoji()  # type: ignore[attr-defined]

    def fake_hostname(self) -> str:
        """Return a randomly generated hostname.

        :returns: A hostname string.

        Examples:
        | ${host}= | Fake Hostname |
        """
        return self._internet.hostname()  # type: ignore[attr-defined]

    def fake_stock_image_url(self) -> str:
        """Return a URL pointing to a random stock image.

        :returns: An image URL string.

        Examples:
        | ${img_url}= | Fake Stock Image URL |
        """
        return self._internet.stock_image()  # type: ignore[attr-defined]
