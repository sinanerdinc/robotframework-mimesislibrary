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

    def fake_ipv4_cidr(self) -> str:
        """Return a randomly generated IPv4 network in CIDR notation.

        :returns: A string like ``"82.235.192.0/20"``.

        Examples:
        | ${cidr}= | Fake IPv4 CIDR |
        """
        return self._internet.ip_v4_cidr()  # type: ignore[attr-defined]

    def fake_ipv6_cidr(self) -> str:
        """Return a randomly generated IPv6 network in CIDR notation.

        :returns: A string like ``"98a7:f472:aca1:9cc:e80c:a160:dd37:0/112"``.

        Examples:
        | ${cidr}= | Fake IPv6 CIDR |
        """
        return self._internet.ip_v6_cidr()  # type: ignore[attr-defined]

    def fake_cloud_region(self, separator: str = "-") -> str:
        """Return a randomly generated cloud region name.

        :param separator: Separator between region parts (default: ``"-"``).
        :returns: A region string like ``"ap-southwest-1"``.

        Examples:
        | ${region}= | Fake Cloud Region |                |
        | ${region}= | Fake Cloud Region | separator=_    |
        """
        return self._internet.cloud_region(separator=separator)  # type: ignore[attr-defined]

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

        :param tld_type: TLD category — ``"GTLD"`` (default), ``"CCTLD"``,
                         ``"GEOTLD"``, ``"UTLD"``, ``"STLD"``.
        :returns: A domain name string (e.g. ``"example.com"``).

        Examples:
        | ${domain}= | Fake Domain Name |                |
        | ${domain}= | Fake Domain Name | tld_type=CCTLD |
        """
        tld = TLDType[tld_type.upper()]
        return self._internet.hostname(tld_type=tld)  # type: ignore[attr-defined]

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
        return self._text.emoji()  # type: ignore[attr-defined]

    def fake_hostname(self) -> str:
        """Return a randomly generated hostname.

        :returns: A hostname string.

        Examples:
        | ${host}= | Fake Hostname |
        """
        return self._internet.hostname()  # type: ignore[attr-defined]

    def fake_asn(self) -> str:
        """Return a randomly generated 4-byte autonomous system number.

        :returns: An ASN string (e.g. ``"AS1608656451"``).

        Examples:
        | ${asn}= | Fake ASN |
        """
        return self._internet.asn()  # type: ignore[attr-defined]

    def fake_content_type(self, mime_type: str | None = None) -> str:
        """Return a randomly generated HTTP content type.

        :param mime_type: Optional MIME category — ``"APPLICATION"``, ``"AUDIO"``,
                          ``"IMAGE"``, ``"MESSAGE"``, ``"TEXT"`` or ``"VIDEO"``.
        :returns: A content type string (e.g. ``"image/png"``).

        Examples:
        | ${ct}= | Fake Content Type |                |
        | ${ct}= | Fake Content Type | mime_type=IMAGE |
        """
        from mimesis.enums import MimeType

        mime = MimeType[mime_type.upper()] if mime_type else None
        return self._internet.content_type(mime_type=mime)  # type: ignore[attr-defined]

    def fake_dsn(self, dsn_type: str | None = None) -> str:
        """Return a randomly generated data source name (DSN).

        :param dsn_type: Optional database type — ``"POSTGRES"``, ``"MYSQL"``, ``"MONGODB"``,
                         ``"REDIS"``, ``"COUCHBASE"``, ``"MEMCACHED"`` or ``"RABBITMQ"``.
        :returns: A DSN string (e.g. ``"postgres://host:5432"``).

        Examples:
        | ${dsn}= | Fake DSN |                 |
        | ${dsn}= | Fake DSN | dsn_type=POSTGRES |
        """
        from mimesis.enums import DSNType

        kind = DSNType[dsn_type.upper()] if dsn_type else None
        return self._internet.dsn(dsn_type=kind)  # type: ignore[attr-defined]

    def fake_public_dns(self) -> str:
        """Return a randomly generated public DNS server address.

        :returns: An IP address string of a public DNS resolver.

        Examples:
        | ${dns}= | Fake Public DNS |
        """
        return self._internet.public_dns()  # type: ignore[attr-defined]

    def fake_http_request_headers(self) -> dict:
        """Return randomly generated HTTP request headers.

        :returns: A dictionary of header names to values.

        Examples:
        | ${headers}= | Fake HTTP Request Headers |
        """
        return self._internet.http_request_headers()  # type: ignore[attr-defined]

    def fake_http_response_headers(self) -> dict:
        """Return randomly generated HTTP response headers.

        :returns: A dictionary of header names to values.

        Examples:
        | ${headers}= | Fake HTTP Response Headers |
        """
        return self._internet.http_response_headers()  # type: ignore[attr-defined]

    def fake_query_parameters(self, length: int | None = None) -> dict:
        """Return randomly generated URL query parameters.

        :param length: Number of parameters; mimesis chooses one when omitted.
        :returns: A dictionary of parameter names to values.

        Examples:
        | ${params}= | Fake Query Parameters |
        | ${params}= | Fake Query Parameters | length=3 |
        """
        return self._internet.query_parameters(  # type: ignore[attr-defined]
            length=None if length is None else int(length)
        )

    def fake_query_string(self, length: int | None = None) -> str:
        """Return a randomly generated URL query string.

        :param length: Number of parameters; mimesis chooses one when omitted.
        :returns: A query string (e.g. ``"a=1&b=2"``).

        Examples:
        | ${qs}= | Fake Query String |
        | ${qs}= | Fake Query String | length=3 |
        """
        return self._internet.query_string(  # type: ignore[attr-defined]
            length=None if length is None else int(length)
        )

    def fake_special_ip_v4(self, purpose: str | None = None) -> str:
        """Return a randomly generated special-purpose IPv4 address.

        :param purpose: Optional IANA purpose name, e.g. ``"TEST_NET_1"``, ``"LOOBACK"``,
                        ``"PRIVATE_USE_1"``. See mimesis ``IPv4Purpose`` for all values.
        :returns: An IPv4 address string.

        Examples:
        | ${ip}= | Fake Special IPv4 |                       |
        | ${ip}= | Fake Special IPv4 | purpose=TEST_NET_1    |
        """
        from mimesis.enums import IPv4Purpose

        ip_purpose = IPv4Purpose[purpose.upper()] if purpose else None
        return self._internet.special_ip_v4(purpose=ip_purpose)  # type: ignore[attr-defined]

    def fake_top_level_domain(self, tld_type: str = "CCTLD") -> str:
        """Return a randomly generated top-level domain.

        :param tld_type: TLD category — ``"CCTLD"`` (default), ``"GTLD"``, ``"GEOTLD"``,
                         ``"UTLD"`` or ``"STLD"``.
        :returns: A TLD string including the leading dot (e.g. ``".com"``).

        Examples:
        | ${tld}= | Fake Top Level Domain |                 |
        | ${tld}= | Fake Top Level Domain | tld_type=GTLD   |
        """
        tld = TLDType[tld_type.upper()]
        return self._internet.top_level_domain(tld_type=tld)  # type: ignore[attr-defined]

    def fake_uri(
        self,
        scheme: str = "HTTPS",
        tld_type: str | None = None,
        subdomains: str | None = None,
        query_params_count: int | None = None,
    ) -> str:
        """Return a randomly generated URI.

        :param scheme: URL scheme — ``"HTTPS"`` (default), ``"HTTP"``, ``"FTP"``,
                       ``"SFTP"``, ``"WS"`` or ``"WSS"``.
        :param tld_type: Optional TLD category (see ``Fake Top Level Domain``).
        :param subdomains: Optional comma-separated subdomain names, e.g. ``"api,v1"``.
                           One of them is chosen at random for the host.
        :param query_params_count: Optional number of query parameters.
        :returns: A URI string.

        Examples:
        | ${uri}= | Fake URI |                                              |
        | ${uri}= | Fake URI | scheme=FTP | subdomains=api,v1 | query_params_count=2 |
        """
        from mimesis.enums import URLScheme

        url_scheme = URLScheme[scheme.upper()]
        tld = TLDType[tld_type.upper()] if tld_type else None
        subs = [part.strip() for part in subdomains.split(",")] if subdomains else None
        return self._internet.uri(  # type: ignore[attr-defined]
            scheme=url_scheme,
            tld_type=tld,
            subdomains=subs,
            query_params_count=None if query_params_count is None else int(query_params_count),
        )

    def fake_url_path(self, parts_count: int | None = None) -> str:
        """Return a randomly generated URL path.

        :param parts_count: Number of path segments; mimesis chooses one when omitted.
        :returns: A path string such as ``"api/v2/users"``.

        Examples:
        | ${path}= | Fake URL Path |
        | ${path}= | Fake URL Path | parts_count=3 |
        """
        return self._internet.path(  # type: ignore[attr-defined]
            parts_count=None if parts_count is None else int(parts_count)
        )
