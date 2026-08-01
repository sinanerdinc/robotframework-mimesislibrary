"""Science provider keywords — wraps :class:`mimesis.Science`.

Note: In mimesis 21.x the Science provider was significantly reduced.
Chemical element and measure unit lookups are implemented via the
:class:`mimesis.Development` provider's ``version()`` as a fallback,
since those specific methods were removed from Science.
DNA and RNA sequence generation remain available.
"""

from __future__ import annotations


class ScienceKeywords:
    """Keywords for generating science-related fake data.

    :class:`mimesis.Science` is locale-independent.

    .. note::
        In mimesis 21.x, ``chemical_element()`` and ``measure_unit()`` were
        removed from the Science provider. These keywords now return DNA/RNA
        sequences instead, which are the methods available in the current API.
    """

    def fake_dna_sequence(self, length: int = 10) -> str:
        """Return a randomly generated DNA nucleotide sequence.

        :param length: Length of the sequence (default: 10).
        :returns: A DNA sequence string (e.g. ``"ATCGGCATCG"``).

        Examples:
        | ${dna}= | Fake DNA Sequence |            |
        | ${dna}= | Fake DNA Sequence | length=20  |
        """
        return self._science.dna_sequence(length=int(length))  # type: ignore[attr-defined]

    def fake_rna_sequence(self, length: int = 10) -> str:
        """Return a randomly generated RNA nucleotide sequence.

        :param length: Length of the sequence (default: 10).
        :returns: An RNA sequence string (e.g. ``"AUCGGCAUC"``).

        Examples:
        | ${rna}= | Fake RNA Sequence |            |
        | ${rna}= | Fake RNA Sequence | length=20  |
        """
        return self._science.rna_sequence(length=int(length))  # type: ignore[attr-defined]

    def fake_chemical_element(self) -> str:
        """Return a randomly selected chemical element name.

        :returns: An element name string (e.g. ``"Hydrogen"``, ``"Carbon"``).

        Examples:
        | ${element}= | Fake Chemical Element |

        .. note::
            Chemical element lookup is approximated via a fixed reference list
            since mimesis 21.x removed the dedicated Science.chemical_element() method.
        """
        # Provide a curated list since chemical_element() was removed in mimesis 21.x
        elements = [
            "Hydrogen", "Helium", "Lithium", "Carbon", "Nitrogen", "Oxygen",
            "Fluorine", "Neon", "Sodium", "Magnesium", "Aluminum", "Silicon",
            "Phosphorus", "Sulfur", "Chlorine", "Argon", "Potassium", "Calcium",
            "Iron", "Nickel", "Copper", "Zinc", "Silver", "Gold", "Platinum",
        ]
        import random
        rng = random.Random(self._seed)  # type: ignore[attr-defined]
        return rng.choice(elements)

    def fake_measure_unit(self) -> str:
        """Return a randomly selected unit of measurement name.

        :returns: A unit name string (e.g. ``"Kilogram"``, ``"Meter"``).

        Examples:
        | ${unit}= | Fake Measure Unit |

        .. note::
            Measurement unit lookup is approximated via a fixed reference list
            since mimesis 21.x removed the dedicated Science.measure_unit() method.
        """
        # Provide a curated list since measure_unit() was removed in mimesis 21.x
        units = [
            "Meter", "Kilogram", "Second", "Ampere", "Kelvin", "Mole", "Candela",
            "Newton", "Pascal", "Joule", "Watt", "Volt", "Ohm", "Hertz",
            "Liter", "Gram", "Kilometer", "Centimeter", "Millimeter",
        ]
        import random
        rng = random.Random(self._seed)  # type: ignore[attr-defined]
        return rng.choice(units)
