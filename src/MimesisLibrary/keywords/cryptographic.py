"""Cryptographic provider keywords — wraps :class:`mimesis.Cryptographic`."""

from __future__ import annotations


class CryptographicKeywords:
    """Keywords for generating cryptographic tokens, hashes and identifiers.

    :class:`mimesis.Cryptographic` is locale-independent.
    """

    def fake_uuid(self) -> str:
        """Return a randomly generated UUID (version 4) string.

        :returns: A UUID string (e.g. ``"550e8400-e29b-41d4-a716-446655440000"``).

        Examples:
        | ${uuid}= | Fake UUID |
        """
        return str(self._cryptographic.uuid())  # type: ignore[attr-defined]

    def fake_token_hex(self, entropy: int = 32) -> str:
        """Return a random URL-safe hexadecimal token.

        :param entropy: Number of random bytes (default: 32).
        :returns: A hex string of length ``entropy * 2``.

        Examples:
        | ${token}= | Fake Token Hex |             |
        | ${token}= | Fake Token Hex | entropy=16  |
        """
        return self._cryptographic.token_hex(entropy=int(entropy))  # type: ignore[attr-defined]

    def fake_token_urlsafe(self, entropy: int = 32) -> str:
        """Return a random URL-safe base64-encoded token.

        :param entropy: Number of random bytes (default: 32).
        :returns: A URL-safe base64 string.

        Examples:
        | ${token}= | Fake Token URL Safe |
        """
        return self._cryptographic.token_urlsafe(entropy=int(entropy))  # type: ignore[attr-defined]

    def fake_token_bytes(self, entropy: int = 32) -> bytes:
        """Return a random byte string.

        :param entropy: Number of random bytes (default: 32).
        :returns: A ``bytes`` object.

        Examples:
        | ${raw}= | Fake Token Bytes |
        """
        return self._cryptographic.token_bytes(entropy=int(entropy))  # type: ignore[attr-defined]

    def fake_md5(self) -> str:
        """Return a randomly generated MD5 hash string.

        :returns: A 32-character hex string.

        Examples:
        | ${md5}= | Fake MD5 |
        """
        from mimesis.enums import Algorithm
        return self._cryptographic.hash(algorithm=Algorithm.MD5)  # type: ignore[attr-defined]

    def fake_sha1(self) -> str:
        """Return a randomly generated SHA-1 hash string.

        :returns: A 40-character hex string.

        Examples:
        | ${sha1}= | Fake SHA1 |
        """
        from mimesis.enums import Algorithm
        return self._cryptographic.hash(algorithm=Algorithm.SHA1)  # type: ignore[attr-defined]

    def fake_sha256(self) -> str:
        """Return a randomly generated SHA-256 hash string.

        :returns: A 64-character hex string.

        Examples:
        | ${sha256}= | Fake SHA256 |
        """
        from mimesis.enums import Algorithm
        return self._cryptographic.hash(algorithm=Algorithm.SHA256)  # type: ignore[attr-defined]

    def fake_sha512(self) -> str:
        """Return a randomly generated SHA-512 hash string.

        :returns: A 128-character hex string.

        Examples:
        | ${sha512}= | Fake SHA512 |
        """
        from mimesis.enums import Algorithm
        return self._cryptographic.hash(algorithm=Algorithm.SHA512)  # type: ignore[attr-defined]
