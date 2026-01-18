"""Basic tests for azping package."""

import pytest
from azping import __version__


def test_version():
    """Test that version is defined."""
    assert __version__ == "0.1.0"


def test_package_imports():
    """Test that main modules can be imported."""
    from azping.cli import main
    from azping.core import auth
    from azping.utils import output

    assert main is not None
    assert auth is not None
    assert output is not None
