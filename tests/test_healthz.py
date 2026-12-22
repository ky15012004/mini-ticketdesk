from unittest.mock import patch

import pytest
from django.db.utils import OperationalError
from django.test import Client
from django.urls import reverse


@pytest.mark.django_db
def test_healthz_returns_ok_when_db_available(client: Client) -> None:
    response = client.get(reverse("healthz"))

    assert response.status_code == 200
    assert response.json() == {"status": "ok", "database": "ok"}


@pytest.mark.django_db
def test_healthz_returns_503_when_db_unavailable(client: Client) -> None:
    with patch("config.health.connection.cursor", side_effect=OperationalError("down")):
        response = client.get(reverse("healthz"))

    assert response.status_code == 503
    assert response.json() == {"status": "error", "database": "unavailable"}
