"""Food provider keywords — wraps :class:`mimesis.Food`."""

from __future__ import annotations

from mimesis import Food

from MimesisLibrary.utils import resolve_locale


class FoodKeywords:
    """Keywords for generating food-related fake data.

    :class:`mimesis.Food` is locale-dependent; keywords accept an optional
    ``locale`` parameter.
    """

    def _get_food(self, locale: str | None) -> Food:
        """Return a Food provider, using per-call locale if given."""
        seed = getattr(self, "_seed", None)
        if locale is not None:
            return Food(locale=resolve_locale(locale), seed=seed)
        return self._food  # type: ignore[attr-defined]

    def fake_dish(self, locale: str | None = None) -> str:
        """Return a randomly selected dish name.

        :param locale: Optional locale code override.
        :returns: A dish name string.

        Examples:
        | ${dish}= | Fake Dish |           |
        | ${dish}= | Fake Dish | locale=TR |
        """
        return self._get_food(locale).dish()

    def fake_drink(self, locale: str | None = None) -> str:
        """Return a randomly selected drink name.

        :param locale: Optional locale code override.
        :returns: A drink name string.

        Examples:
        | ${drink}= | Fake Drink |
        """
        return self._get_food(locale).drink()

    def fake_fruit(self, locale: str | None = None) -> str:
        """Return a randomly selected fruit name.

        :param locale: Optional locale code override.
        :returns: A fruit name string.

        Examples:
        | ${fruit}= | Fake Fruit |           |
        | ${fruit}= | Fake Fruit | locale=TR |
        """
        return self._get_food(locale).fruit()

    def fake_vegetable(self, locale: str | None = None) -> str:
        """Return a randomly selected vegetable name.

        :param locale: Optional locale code override.
        :returns: A vegetable name string.

        Examples:
        | ${veg}= | Fake Vegetable |
        """
        return self._get_food(locale).vegetable()

    def fake_spice(self, locale: str | None = None) -> str:
        """Return a randomly selected spice name.

        :param locale: Optional locale code override.
        :returns: A spice name string.

        Examples:
        | ${spice}= | Fake Spice |
        """
        return self._get_food(locale).spices()
