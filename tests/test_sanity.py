"""Sanity tests for the AltStreamSDK package."""

from importlib.metadata import version

import altstreamsdk


def test_package_import() -> None:
    """Verify that the SDK can be imported."""
    assert altstreamsdk.__name__ == "altstreamsdk"


def test_package_version() -> None:
    """Verify that the package metadata is available."""
    assert version("altstreamsdk")
