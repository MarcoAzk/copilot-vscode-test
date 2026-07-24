from fastapi.testclient import TestClient

from src.app import app, activities


client = TestClient(app)


def test_unregister_participant_removes_email_from_activity():
    activity_name = "Chess Club"
    email = "test-student@example.com"
    activity = activities[activity_name]

    if email in activity["participants"]:
        activity["participants"].remove(email)

    signup_response = client.post(f"/activities/{activity_name}/signup?email={email}")
    assert signup_response.status_code == 200

    unregister_response = client.delete(f"/activities/{activity_name}/participants/{email}")
    assert unregister_response.status_code == 200
    assert email not in activity["participants"]


def test_unregister_participant_returns_404_when_not_found():
    response = client.delete("/activities/Chess Club/participants/unknown@example.com")
    assert response.status_code == 404


def test_activities_endpoint_is_not_cached():
    response = client.get("/activities")
    assert response.status_code == 200
    assert response.headers.get("cache-control") == "no-store"
