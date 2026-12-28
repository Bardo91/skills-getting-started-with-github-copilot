from fastapi.testclient import TestClient

from src.app import activities, app


client = TestClient(app)


def test_unregister_participant():
    activity_name = "Chess Club"
    email = "test-unregister@mergington.edu"
    participants = activities[activity_name]["participants"]
    original_participants = participants.copy()

    try:
        participants.append(email)
        response = client.delete(
            f"/activities/{activity_name}/signup",
            params={"email": email},
        )

        assert response.status_code == 200
        assert email not in participants
        assert response.json() == {
            "message": f"Unregistered {email} from {activity_name}"
        }
    finally:
        participants[:] = original_participants


def test_unregister_unknown_participant():
    response = client.delete(
        "/activities/Chess Club/signup",
        params={"email": "not-signed-up@mergington.edu"},
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Student is not signed up"
