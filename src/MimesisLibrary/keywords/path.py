"""Path provider keywords — wraps :class:`mimesis.Path`."""

from __future__ import annotations


class PathKeywords:
    """Keywords for generating filesystem path fake data.

    :class:`mimesis.Path` is locale-independent.
    """

    def fake_root_path(self) -> str:
        """Return a randomly selected filesystem root path.

        :returns: A root path string (e.g. ``"/"`` or ``"C:\\"``).

        Examples:
        | ${root}= | Fake Root Path |
        """
        return self._path.root()  # type: ignore[attr-defined]

    def fake_home_path(self) -> str:
        """Return a randomly generated home directory path.

        :returns: A home directory path string.

        Examples:
        | ${home}= | Fake Home Path |
        """
        return self._path.home()  # type: ignore[attr-defined]

    def fake_user_path(self) -> str:
        """Return a randomly generated user directory path.

        :returns: A user directory path string.

        Examples:
        | ${user_path}= | Fake User Path |
        """
        return self._path.user()  # type: ignore[attr-defined]

    def fake_users_path(self) -> str:
        """Return a randomly generated path to the users directory.

        :returns: A users directory path string.

        Examples:
        | ${users}= | Fake Users Path |
        """
        return self._path.users_folder()  # type: ignore[attr-defined]

    def fake_project_dir(self) -> str:
        """Return a randomly generated project directory path.

        :returns: A project directory path string.

        Examples:
        | ${project}= | Fake Project Dir |
        """
        return self._path.project_dir()  # type: ignore[attr-defined]

    def fake_dev_dir(self) -> str:
        """Return a randomly generated development directory path.

        :returns: A development directory path string.

        Examples:
        | ${dev}= | Fake Dev Dir |
        """
        return self._path.dev_dir()  # type: ignore[attr-defined]
