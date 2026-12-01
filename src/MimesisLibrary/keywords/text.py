"""Text provider keywords — wraps :class:`mimesis.Text`."""

from __future__ import annotations

from mimesis import Text

from MimesisLibrary.utils import get_cached_provider


class TextKeywords:
    """Keywords for generating text-related fake data.

    :class:`mimesis.Text` is locale-dependent; most keywords accept an optional
    ``locale`` parameter.
    """

    def _get_text(self, locale: str | None) -> Text:
        """Return a Text provider, using per-call locale if given."""
        if locale is not None:
            return get_cached_provider(self, Text, locale)
        return self._text  # type: ignore[attr-defined]

    def fake_word(self, locale: str | None = None) -> str:
        """Return a randomly selected word.

        :param locale: Optional locale code override.
        :returns: A single word string.

        Examples:
        | ${word}= | Fake Word |           |
        | ${word}= | Fake Word | locale=TR |
        """
        return self._get_text(locale).word()

    def fake_words(self, quantity: int = 5, locale: str | None = None) -> list:
        """Return a list of randomly selected words.

        :param quantity: Number of words to generate (default: 5).
        :param locale: Optional locale code override.
        :returns: A list of word strings.

        Examples:
        | ${words}= | Fake Words |             |
        | ${words}= | Fake Words | quantity=10 |
        """
        return self._get_text(locale).words(quantity=int(quantity))

    def fake_sentence(self, locale: str | None = None) -> str:
        """Return a randomly generated sentence.

        :param locale: Optional locale code override.
        :returns: A sentence string ending with a period.

        Examples:
        | ${sentence}= | Fake Sentence |           |
        | ${sentence}= | Fake Sentence | locale=DE |
        """
        return self._get_text(locale).sentence()

    def fake_sentences(self, quantity: int = 3, locale: str | None = None) -> list:
        """Return a list of randomly generated sentences.

        :param quantity: Number of sentences (default: 3).
        :param locale: Optional locale code override.
        :returns: A list of sentence strings.

        Examples:
        | ${sentences}= | Fake Sentences |             |
        | ${sentences}= | Fake Sentences | quantity=5  |
        """
        txt = self._get_text(locale)
        return [txt.sentence() for _ in range(int(quantity))]

    def fake_text_title(self, locale: str | None = None) -> str:
        """Return a randomly generated text title (capitalised sentence).

        :param locale: Optional locale code override.
        :returns: A title string.

        Examples:
        | ${title}= | Fake Text Title |
        """
        return self._get_text(locale).title()

    def fake_paragraph(self, sentences: int = 5, locale: str | None = None) -> str:
        """Return a randomly generated paragraph.

        :param sentences: Number of sentences in the paragraph (default: 5).
        :param locale: Optional locale code override.
        :returns: A paragraph string.

        Examples:
        | ${para}= | Fake Paragraph |               |
        | ${para}= | Fake Paragraph | sentences=10  |
        """
        return self._get_text(locale).text(quantity=int(sentences))

    def fake_color(self, locale: str | None = None) -> str:
        """Return a randomly selected colour name.

        :param locale: Optional locale code override.
        :returns: A colour name string (e.g. ``"Red"``, ``"Crimson"``).

        Examples:
        | ${color}= | Fake Color |
        """
        return self._get_text(locale).color()

    def fake_hex_color(self) -> str:
        """Return a randomly generated hex colour code.

        :returns: A hex colour string (e.g. ``"#A3C4BC"``).

        Examples:
        | ${hex}= | Fake Hex Color |
        """
        return self._text.hex_color()  # type: ignore[attr-defined]

    def fake_rgb_color(self) -> tuple:
        """Return a randomly generated RGB colour tuple.

        :returns: A tuple of three integers ``(R, G, B)`` each in ``[0, 255]``.

        Examples:
        | ${rgb}= | Fake RGB Color |
        """
        return self._text.rgb_color()  # type: ignore[attr-defined]

    def fake_quote(self, locale: str | None = None) -> str:
        """Return a randomly selected famous quote.

        :param locale: Optional locale code override.
        :returns: A quote string.

        Examples:
        | ${quote}= | Fake Quote |
        """
        return self._get_text(locale).quote()

    def fake_answer(self, locale: str | None = None) -> str:
        """Return a randomly selected answer word (e.g. ``"Yes"``, ``"No"``).

        :param locale: Optional locale code override.
        :returns: An answer string.

        Examples:
        | ${answer}= | Fake Answer |
        """
        return self._get_text(locale).answer()

    def fake_alphabet(self, locale: str | None = None) -> list:
        """Return the alphabet for the given locale as a list of characters.

        :param locale: Optional locale code override.
        :returns: A list of alphabet characters.

        Examples:
        | ${letters}= | Fake Alphabet |
        """
        return self._get_text(locale).alphabet()

    def fake_level(self, locale: str | None = None) -> str:
        """Return a randomly selected word describing a level (e.g. ``"critical"``).

        :param locale: Optional locale code override.
        :returns: A level word.

        Examples:
        | ${level}= | Fake Level |           |
        | ${level}= | Fake Level | locale=TR |
        """
        return self._get_text(locale).level()
