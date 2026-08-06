from fastapi.testclient import TestClient

from src.app import activities


def test_unregister_participant_removes_email_from_activity(client):
    # Arrange
    activity_name = "Chess Club"
    email = "test-student@example.com"
    activity = activities[activity_name]

    if email in activity["participants"]:
        activity["participants"].remove(email)

    # Act
    signup_response = client.post(f"/activities/{activity_name}/signup?email={email}")
    unregister_response = client.delete(f"/activities/{activity_name}/participants/{email}")

    # Assert
    assert signup_response.status_code == 200
    assert unregister_response.status_code == 200
    assert email not in activity["participants"]


def test_unregister_participant_returns_404_when_not_found(client):
    # Arrange
    activity_name = "Chess Club"
    email = "unknown@example.com"

    # Act
    response = client.delete(f"/activities/{activity_name}/participants/{email}")

    # Assert
    assert response.status_code == 404
    assert response.json()["detail"] == "Participant not found"


def test_activities_endpoint_is_not_cached(client):
    # Arrange
    expected_cache_control = "no-store"

    # Act
    response = client.get("/activities")

    # Assert
    assert response.status_code == 200
    assert response.headers.get("cache-control") == expected_cache_control
