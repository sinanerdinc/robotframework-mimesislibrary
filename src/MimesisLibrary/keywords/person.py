"""Person provider keywords — wraps :class:`mimesis.Person`."""

from __future__ import annotations

from mimesis import Person
from mimesis.enums import Gender

from MimesisLibrary.utils import get_cached_provider


class PersonKeywords:
    """Keywords for generating person-related fake data.

    All keywords that depend on locale accept an optional ``locale`` argument.
    When provided it overrides the library-level default locale for that
    single keyword call.
    """

    # ------------------------------------------------------------------ #
    # Internal helpers
    # ------------------------------------------------------------------ #

    def _get_person(self, locale: str | None) -> Person:
        """Return a Person provider, using per-call locale if given."""
        if locale is not None:
            return get_cached_provider(self, Person, locale)
        return self._person  # type: ignore[attr-defined]

    # ------------------------------------------------------------------ #
    # Keywords
    # ------------------------------------------------------------------ #

    def fake_first_name(self, locale: str | None = None, gender: str | None = None) -> str:
        """Return a randomly generated first name.

        :param locale: Optional locale code override (e.g. ``"TR"``, ``"AR"``).
        :param gender: Optional gender filter — ``"MALE"`` or ``"FEMALE"``.
        :returns: A first name string.

        Examples:
        | ${name}= | Fake First Name |                    |
        | ${name}= | Fake First Name | locale=TR          |
        | ${name}= | Fake First Name | gender=FEMALE      |
        """
        # Resolve optional gender enum
        gender_enum = Gender[gender.upper()] if gender else None
        return self._get_person(locale).first_name(gender=gender_enum)

    def fake_last_name(self, locale: str | None = None, gender: str | None = None) -> str:
        """Return a randomly generated last name.

        :param locale: Optional locale code override.
        :param gender: Optional gender filter — ``"MALE"`` or ``"FEMALE"``.
        :returns: A last name string.

        Examples:
        | ${surname}= | Fake Last Name |           |
        | ${surname}= | Fake Last Name | locale=FR |
        """
        gender_enum = Gender[gender.upper()] if gender else None
        return self._get_person(locale).last_name(gender=gender_enum)

    def fake_full_name(self, locale: str | None = None, gender: str | None = None) -> str:
        """Return a full name (first + last).

        :param locale: Optional locale code override.
        :param gender: Optional gender filter — ``"MALE"`` or ``"FEMALE"``.
        :returns: A full name string.

        Examples:
        | ${name}= | Fake Full Name |           |
        | ${name}= | Fake Full Name | locale=DE |
        """
        gender_enum = Gender[gender.upper()] if gender else None
        return self._get_person(locale).full_name(gender=gender_enum)

    def fake_email(self, locale: str | None = None) -> str:
        """Return a randomly generated e-mail address.

        :param locale: Optional locale code override.
        :returns: An e-mail address string.

        Examples:
        | ${email}= | Fake Email |           |
        | ${email}= | Fake Email | locale=TR |
        """
        return self._get_person(locale).email()

    def fake_username(self) -> str:
        """Return a randomly generated username.

        :returns: A username string.

        Examples:
        | ${user}= | Fake Username |
        """
        # Username generation is locale-independent inside mimesis
        return self._person.username()  # type: ignore[attr-defined]

    def fake_password(self, length: int = 16, hashed: bool = False) -> str:
        """Return a randomly generated password.

        :param length: Desired password length (default: 16).
        :param hashed: When ``True`` returns a SHA-256 hex digest of the password.
        :returns: A password string.

        Examples:
        | ${pw}= | Fake Password |            |
        | ${pw}= | Fake Password | length=32  |
        | ${pw}= | Fake Password | hashed=True|
        """
        return self._person.password(length=int(length), hashed=bool(hashed))  # type: ignore[attr-defined]

    def fake_age(self, minimum: int = 18, maximum: int = 90) -> int:
        """Return a randomly generated age within the specified range.

        :param minimum: Minimum age (default: 18).
        :param maximum: Maximum age (default: 90).
        :returns: An integer age.

        Examples:
        | ${age}= | Fake Age |              |
        | ${age}= | Fake Age | maximum=25   |
        """
        # Person has no age(); the shared Numeric provider keeps the seeded RNG advancing
        return self._numeric.integer_number(start=int(minimum), end=int(maximum))  # type: ignore[attr-defined]

    def fake_phone_number(self, locale: str | None = None, e164: bool = False) -> str:
        """Return a randomly generated phone number.

        :param locale: Optional locale code override.
        :param e164: When ``True`` returns the number in E.164 format
                     (e.g. ``"+908724467008"``).
        :returns: A phone number string.

        Examples:
        | ${phone}= | Fake Phone Number |           |
        | ${phone}= | Fake Phone Number | locale=TR |
        | ${phone}= | Fake Phone Number | locale=TR | e164=True |
        """
        return self._get_person(locale).phone_number(e164=bool(e164))

    def fake_gender(self, locale: str | None = None) -> str:
        """Return a randomly selected gender label.

        :param locale: Optional locale code override.
        :returns: A gender string (e.g. ``"Male"``, ``"Female"``).

        Examples:
        | ${gender}= | Fake Gender |           |
        | ${gender}= | Fake Gender | locale=TR |
        """
        return self._get_person(locale).gender()

    def fake_nationality(self, locale: str | None = None) -> str:
        """Return a randomly selected nationality.

        :param locale: Optional locale code override.
        :returns: A nationality string.

        Examples:
        | ${nat}= | Fake Nationality |           |
        | ${nat}= | Fake Nationality | locale=DE |
        """
        return self._get_person(locale).nationality()

    def fake_occupation(self, locale: str | None = None) -> str:
        """Return a randomly selected occupation / job title.

        :param locale: Optional locale code override.
        :returns: An occupation string.

        Examples:
        | ${job}= | Fake Occupation |           |
        | ${job}= | Fake Occupation | locale=TR |
        """
        return self._get_person(locale).occupation()

    def fake_university(self, locale: str | None = None) -> str:
        """Return a randomly selected university name.

        :param locale: Optional locale code override.
        :returns: A university name string.

        Examples:
        | ${uni}= | Fake University |           |
        | ${uni}= | Fake University | locale=DE |
        """
        return self._get_person(locale).university()

    def fake_academic_degree(self, locale: str | None = None) -> str:
        """Return a randomly selected academic degree.

        :param locale: Optional locale code override.
        :returns: An academic degree string (e.g. ``"Bachelor's"``).

        Examples:
        | ${degree}= | Fake Academic Degree |
        """
        return self._get_person(locale).academic_degree()

    def fake_language(self, locale: str | None = None) -> str:
        """Return a randomly selected natural language name.

        :param locale: Optional locale code override.
        :returns: A language name string.

        Examples:
        | ${lang}= | Fake Language |
        """
        return self._get_person(locale).language()

    def fake_patronymic(
        self, locale: str | None = None, gender: str | None = None
    ) -> str | None:
        """Return a randomly generated patronymic.

        Only some locales (e.g. ``RU``, ``UK``, ``KK``) provide patronymics;
        for all others ``None`` is returned.

        :param locale: Optional locale code override.
        :param gender: Optional gender filter — ``"MALE"`` or ``"FEMALE"``.
        :returns: A patronymic string, or ``None`` if the locale has none.

        Examples:
        | ${patronymic}= | Fake Patronymic | locale=RU          |
        | ${patronymic}= | Fake Patronymic | locale=RU | gender=FEMALE |
        """
        gender_enum = Gender[gender.upper()] if gender else None
        return self._get_person(locale).patronymic(gender=gender_enum)

    def fake_title(self, locale: str | None = None, gender: str | None = None) -> str:
        """Return a randomly selected honorific title.

        :param locale: Optional locale code override.
        :param gender: Optional gender filter — ``"MALE"`` or ``"FEMALE"``.
        :returns: A title string (e.g. ``"Mr."``, ``"Dr."``).

        Examples:
        | ${title}= | Fake Title |                |
        | ${title}= | Fake Title | gender=FEMALE  |
        """
        gender_enum = Gender[gender.upper()] if gender else None
        return self._get_person(locale).title(gender=gender_enum)

    def fake_height(self) -> str:
        """Return a randomly generated height in metres.

        :returns: A height string in metres (e.g. ``"1.75"``).

        Examples:
        | ${height}= | Fake Height |
        """
        return self._person.height()  # type: ignore[attr-defined]

    def fake_weight(self) -> int:
        """Return a randomly generated weight in kilograms.

        :returns: An integer weight.

        Examples:
        | ${weight}= | Fake Weight |
        """
        return self._person.weight()  # type: ignore[attr-defined]

    def fake_blood_type(self) -> str:
        """Return a randomly selected blood type.

        :returns: A blood type string (e.g. ``"A+"``, ``"O-"``).

        Examples:
        | ${blood}= | Fake Blood Type |
        """
        return self._person.blood_type()  # type: ignore[attr-defined]

    def fake_birthdate(self, min_year: int = 1980, max_year: int = 2023) -> str:
        """Return a randomly generated birthdate as an ISO 8601 date string.

        :param min_year: Earliest birth year (default: 1980).
        :param max_year: Latest birth year (default: 2023).
        :returns: A date string in ``YYYY-MM-DD`` format.

        Examples:
        | ${birthdate}= | Fake Birthdate |                       |
        | ${birthdate}= | Fake Birthdate | min_year=1990 | max_year=2000 |
        """
        return self._person.birthdate(  # type: ignore[attr-defined]
            min_year=int(min_year), max_year=int(max_year)
        ).isoformat()

    def fake_gender_code(self) -> int:
        """Return a randomly generated ISO/IEC 5218 gender code.

        :returns: An integer code: ``0`` (not known), ``1`` (male), ``2`` (female) or ``9``.

        Examples:
        | ${code}= | Fake Gender Code |
        """
        return self._person.gender_code()  # type: ignore[attr-defined]

    def fake_gender_symbol(self) -> str:
        """Return a randomly selected gender symbol.

        :returns: A gender symbol string (e.g. ``"♂"``).

        Examples:
        | ${symbol}= | Fake Gender Symbol |
        """
        return self._person.gender_symbol()  # type: ignore[attr-defined]

    def fake_identifier(self, mask: str = "##-##/##") -> str:
        """Return a randomly generated identifier built from a mask.

        :param mask: Digit mask — ``"#"`` is replaced with a random digit (default: ``"##-##/##"``).
        :returns: An identifier string.

        Examples:
        | ${id}= | Fake Identifier |                 |
        | ${id}= | Fake Identifier | mask=###-#      |
        """
        return self._person.identifier(mask=mask)  # type: ignore[attr-defined]
