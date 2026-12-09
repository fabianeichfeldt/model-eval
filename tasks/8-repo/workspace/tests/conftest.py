import pytest
from quarry.settings import Settings


@pytest.fixture
def settings_factory():
    def make(**kw):
        return Settings(**kw)
    return make
