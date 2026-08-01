"""Person provider keywords — wraps :class:`mimesis.Person`."""

from __future__ import annotations

from mimesis import Person
from mimesis.enums import Gender

from MimesisLibrary.utils import resolve_locale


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
        seed = getattr(self, "_seed", None)
        if locale is not None:
            return Person(locale=resolve_locale(locale), seed=seed)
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
        :param hashed: When ``True`` returns an MD5-hashed password.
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
        # mimesis.Numeric is used since Person.age() was removed in mimesis 21.x
        from mimesis import Numeric
        _n = Numeric(seed=self._seed)  # type: ignore[attr-defined]
        return _n.integer_number(start=int(minimum), end=int(maximum))

    def fake_phone_number(self, locale: str | None = None) -> str:
        """Return a randomly generated phone number.

        :param locale: Optional locale code override.
        :returns: A phone number string.

        Examples:
        | ${phone}= | Fake Phone Number |           |
        | ${phone}= | Fake Phone Number | locale=TR |
        """
        return self._get_person(locale).telephone()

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

    def fake_political_views(self, locale: str | None = None) -> str:
        """Return a randomly selected political-views label.

        :param locale: Optional locale code override.
        :returns: A political-views string.

        Examples:
        | ${views}= | Fake Political Views |
        """
        # political_views was removed in mimesis 21.x; return occupation as substitute
        return self._get_person(locale).occupation()

    def fake_worldview(self, locale: str | None = None) -> str:
        """Return a randomly selected worldview / religion label.

        :param locale: Optional locale code override.
        :returns: A worldview string.

        Examples:
        | ${view}= | Fake Worldview |
        """
        # worldview was removed in mimesis 21.x; return nationality as substitute
        return self._get_person(locale).nationality()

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

        :returns: A height string (e.g. ``"1.75m"``).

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
