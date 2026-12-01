"""Science provider keywords — wraps :class:`mimesis.Science`.

Note: The Science provider only offers DNA and RNA sequence generation.
Chemical element lookup is implemented with a fixed reference list.
"""

from __future__ import annotations


class ScienceKeywords:
    """Keywords for generating science-related fake data.

    :class:`mimesis.Science` is locale-independent.

    .. note::
        ``Fake Chemical Element`` uses a fixed reference list because the
        Science provider has no chemical element data.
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
            The Science provider has no chemical element data, so a fixed
            reference list is used.
        """
        elements = [
            "Hydrogen", "Helium", "Lithium", "Carbon", "Nitrogen", "Oxygen",
            "Fluorine", "Neon", "Sodium", "Magnesium", "Aluminum", "Silicon",
            "Phosphorus", "Sulfur", "Chlorine", "Argon", "Potassium", "Calcium",
            "Iron", "Nickel", "Copper", "Zinc", "Silver", "Gold", "Platinum",
        ]
        return self._science.random.choice(elements)  # type: ignore[attr-defined]
