import pytest

from app import create_app
from app.store import device_store


@pytest.fixture
def client():
    """Client de test Flask, sans lancer de vrai serveur."""
    app = create_app()
    app.config["TESTING"] = True
    with app.test_client() as test_client:
        yield test_client


@pytest.fixture(autouse=True)
def reset_store():
    """Remet le store dans son état initial (3 devices de démo) avant chaque test.

    Sans ça, un test qui supprime un device fausserait le test suivant.
    """
    device_store.reset()
    yield
