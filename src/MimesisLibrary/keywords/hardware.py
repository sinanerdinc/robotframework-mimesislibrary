"""Hardware provider keywords — wraps :class:`mimesis.Hardware`."""

from __future__ import annotations


class HardwareKeywords:
    """Keywords for generating computer hardware fake data.

    :class:`mimesis.Hardware` is locale-independent.
    """

    def fake_cpu(self) -> str:
        """Return a randomly selected CPU model name.

        :returns: A CPU model string (e.g. ``"Intel Core i9"``).

        Examples:
        | ${cpu}= | Fake CPU |
        """
        return self._hardware.cpu()  # type: ignore[attr-defined]

    def fake_cpu_frequency(self) -> str:
        """Return a randomly generated CPU frequency string.

        :returns: A frequency string (e.g. ``"3.20GHz"``).

        Examples:
        | ${freq}= | Fake CPU Frequency |
        """
        return self._hardware.cpu_frequency()  # type: ignore[attr-defined]

    def fake_cpu_codename(self) -> str:
        """Return a randomly selected CPU architecture codename.

        :returns: A codename string (e.g. ``"Haswell"``).

        Examples:
        | ${codename}= | Fake CPU Codename |
        """
        return self._hardware.cpu_codename()  # type: ignore[attr-defined]

    def fake_gpu(self) -> str:
        """Return a randomly selected GPU model name.

        :returns: A GPU model string (e.g. ``"NVIDIA GeForce RTX 3080"``).

        Examples:
        | ${gpu}= | Fake GPU |
        """
        return self._hardware.graphics()  # type: ignore[attr-defined]

    def fake_ram_size(self) -> str:
        """Return a randomly selected RAM capacity string.

        :returns: A RAM size string (e.g. ``"16GB"``).

        Examples:
        | ${ram}= | Fake RAM Size |
        """
        return self._hardware.ram_size()  # type: ignore[attr-defined]

    def fake_ram_type(self) -> str:
        """Return a randomly selected RAM type string.

        :returns: A RAM type string (e.g. ``"DDR4"``).

        Examples:
        | ${type}= | Fake RAM Type |
        """
        return self._hardware.ram_type()  # type: ignore[attr-defined]

    def fake_screen_size(self) -> str:
        """Return a randomly selected screen size string.

        :returns: A screen size string (e.g. ``"15.6\""``).

        Examples:
        | ${size}= | Fake Screen Size |
        """
        return self._hardware.screen_size()  # type: ignore[attr-defined]

    def fake_screen_resolution(self) -> str:
        """Return a randomly selected screen resolution string.

        :returns: A resolution string (e.g. ``"1920x1080"``).

        Examples:
        | ${res}= | Fake Screen Resolution |
        """
        return self._hardware.resolution()  # type: ignore[attr-defined]

    def fake_ssd_or_hdd(self) -> str:
        """Return a randomly selected storage type and capacity.

        :returns: A storage string (e.g. ``"512GB SSD"``).

        Examples:
        | ${storage}= | Fake SSD Or HDD |
        """
        return self._hardware.ssd_or_hdd()  # type: ignore[attr-defined]

    def fake_phone_model(self) -> str:
        """Return a randomly selected phone model name.

        :returns: A phone model string (e.g. ``"iPhone 15 Pro"``).

        Examples:
        | ${phone}= | Fake Phone Model |
        """
        return self._hardware.phone_model()  # type: ignore[attr-defined]

    def fake_manufacturer(self) -> str:
        """Return a randomly selected hardware manufacturer name.

        :returns: A manufacturer string (e.g. ``"Apple"``, ``"Samsung"``).

        Examples:
        | ${mfr}= | Fake Manufacturer |
        """
        return self._hardware.manufacturer()  # type: ignore[attr-defined]

    def fake_generation(self) -> str:
        """Return a randomly selected hardware generation label.

        :returns: A generation string (e.g. ``"5th Generation"``).

        Examples:
        | ${gen}= | Fake Generation |
        """
        return self._hardware.generation()  # type: ignore[attr-defined]
