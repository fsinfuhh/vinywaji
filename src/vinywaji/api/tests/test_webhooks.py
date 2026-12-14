import pytest
from django.urls import reverse
from rest_framework.test import APIClient

from vinywaji.core.models import WebhookConfig


@pytest.mark.django_db
def test_create_webhook(django_user_model):
    user = django_user_model.objects.create_user(username="alice")
    client = APIClient()
    client.force_authenticate(user=user)

    response = client.post(
        reverse("webhook-list"),
        {"description": "Test webhook", "amount": 150, "transaction_description": "test"},
    )

    assert response.status_code == 201
    assert len(response.data["trigger_key"]) <= WebhookConfig._meta.get_field("trigger_key").max_length
