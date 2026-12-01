"""Cryptographic provider keywords — wraps :class:`mimesis.Cryptographic`."""

from __future__ import annotations

from typing import Any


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

    def fake_jwt(
        self,
        payload: dict[str, Any] | None = None,
        algorithm: str = "HS256",
    ) -> str:
        """Return a randomly generated JSON Web Token (JWT).

        :param payload: Optional claims dictionary; random claims are used when omitted.
        :param algorithm: Signing algorithm name (default: ``"HS256"``).
        :returns: A JWT string (``header.payload.signature``).

        Examples:
        | ${jwt}= | Fake JWT |                    |
        | ${jwt}= | Fake JWT | algorithm=HS512    |
        """
        return self._cryptographic.jwt(payload=payload, algorithm=algorithm)  # type: ignore[attr-defined]

    def fake_api_key(self, prefix: str = "", length: int = 32, fmt: str = "hex") -> str:
        """Return a randomly generated API key.

        :param prefix: Optional prefix prepended to the key (e.g. ``"sk_"``).
        :param length: Length of the random part (default: 32).
        :param fmt: Encoding of the random part — ``"hex"`` (default) or ``"base64"``.
        :returns: An API key string.

        Examples:
        | ${key}= | Fake API Key |                            |
        | ${key}= | Fake API Key | prefix=sk_ | length=16 | fmt=base64 |
        """
        return self._cryptographic.api_key(  # type: ignore[attr-defined]
            prefix=prefix, length=int(length), fmt=fmt
        )

    def fake_certificate_fingerprint(self, algorithm: str = "sha256") -> str:
        """Return a randomly generated certificate fingerprint.

        :param algorithm: ``"sha256"`` (default) or ``"sha1"``; other algorithms are rejected.
        :returns: A colon-separated hex fingerprint string.

        Examples:
        | ${fp}= | Fake Certificate Fingerprint |                  |
        | ${fp}= | Fake Certificate Fingerprint | algorithm=sha1   |
        """
        return self._cryptographic.certificate_fingerprint(algorithm=algorithm)  # type: ignore[attr-defined]

    def fake_hash(self, algorithm: str = "SHA256") -> str:
        """Return a randomly generated hash string for the given algorithm.

        :param algorithm: Algorithm name — ``MD5``, ``SHA1``, ``SHA224``, ``SHA256``,
                          ``SHA384``, ``SHA512``, ``BLAKE2B``, ``BLAKE2S``, ``SHA3_224``,
                          ``SHA3_256``, ``SHA3_384``, ``SHA3_512``, ``SHAKE128``,
                          ``SHAKE256``.
        :returns: A hex digest string.

        Examples:
        | ${hash}= | Fake Hash |                      |
        | ${hash}= | Fake Hash | algorithm=SHA3_256   |
        """
        from mimesis.enums import Algorithm

        return self._cryptographic.hash(algorithm=Algorithm[algorithm.upper()])  # type: ignore[attr-defined]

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

    def fake_mnemonic_phrase(self) -> str:
        """Return a randomly generated BIP-39-like mnemonic phrase.

        :returns: A space-separated phrase of words.

        Examples:
        | ${phrase}= | Fake Mnemonic Phrase |
        """
        return self._cryptographic.mnemonic_phrase()  # type: ignore[attr-defined]
