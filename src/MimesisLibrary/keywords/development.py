"""Development provider keywords — wraps :class:`mimesis.Development`."""

from __future__ import annotations


class DevelopmentKeywords:
    """Keywords for generating software development fake data.

    :class:`mimesis.Development` is locale-independent.
    """

    def fake_programming_language(self) -> str:
        """Return a randomly selected programming language name.

        :returns: A programming language string (e.g. ``"Python"``, ``"Go"``).

        Examples:
        | ${lang}= | Fake Programming Language |
        """
        return self._development.programming_language()  # type: ignore[attr-defined]

    def fake_os(self) -> str:
        """Return a randomly selected operating system name.

        :returns: An OS name string (e.g. ``"Linux"``, ``"macOS"``).

        Examples:
        | ${os}= | Fake OS |
        """
        return self._development.os()  # type: ignore[attr-defined]

    def fake_software_license(self) -> str:
        """Return a randomly selected software license name.

        :returns: A license name string (e.g. ``"MIT"``, ``"Apache 2.0"``).

        Examples:
        | ${license}= | Fake Software License |
        """
        return self._development.software_license()  # type: ignore[attr-defined]

    def fake_system_quality_attribute(self) -> str:
        """Return a randomly selected software quality attribute.

        :returns: A quality attribute string (e.g. ``"Scalability"``, ``"Security"``).

        Examples:
        | ${attr}= | Fake System Quality Attribute |
        """
        return self._development.system_quality_attribute()  # type: ignore[attr-defined]

    def fake_boolean(self) -> bool:
        """Return a randomly generated boolean value.

        :returns: ``True`` or ``False``.

        Examples:
        | ${flag}= | Fake Boolean |
        """
        return self._development.boolean()  # type: ignore[attr-defined]

    def fake_version(self) -> str:
        """Return a randomly generated semantic version string.

        :returns: A version string (e.g. ``"1.4.2"``).

        Examples:
        | ${ver}= | Fake Version |
        """
        return self._development.version()  # type: ignore[attr-defined]

    def fake_calver(self) -> str:
        """Return a randomly generated calendar version string.

        :returns: A calver string (e.g. ``"2024.08.01"``).

        Examples:
        | ${calver}= | Fake Calver |
        """
        return self._development.calver()  # type: ignore[attr-defined]

    def fake_stage(self) -> str:
        """Return a randomly selected software development stage.

        :returns: A stage name (e.g. ``"Alpha"``, ``"Pre-alpha"``).

        Examples:
        | ${stage}= | Fake Stage |
        """
        return self._development.stage()  # type: ignore[attr-defined]
