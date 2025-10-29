"""
Tests for the signup functionality.
"""
import pytest


def test_signup_success(client, reset_activities, sample_email, sample_activity):
    """Test successful signup for an activity."""
    response = client.post(
        f"/activities/{sample_activity}/signup",
        params={"email": sample_email}
    )
    
    assert response.status_code == 200
    data = response.json()
    assert data["message"] == f"Signed up {sample_email} for {sample_activity}"
    
    # Verify the participant was added
    activities_response = client.get("/activities")
    activities_data = activities_response.json()
    assert sample_email in activities_data[sample_activity]["participants"]


def test_signup_nonexistent_activity(client, reset_activities, sample_email):
    """Test signup for a nonexistent activity."""
    response = client.post(
        "/activities/Nonexistent Activity/signup",
        params={"email": sample_email}
    )
    
    assert response.status_code == 404
    data = response.json()
    assert data["detail"] == "Activity not found"


def test_signup_duplicate_participant(client, reset_activities, sample_activity):
    """Test signup for an activity when already signed up."""
    # Try to sign up an existing participant
    existing_email = "michael@mergington.edu"
    
    response = client.post(
        f"/activities/{sample_activity}/signup",
        params={"email": existing_email}
    )
    
    assert response.status_code == 400
    data = response.json()
    assert data["detail"] == "Student already signed up"


def test_signup_multiple_participants(client, reset_activities, sample_activity):
    """Test signing up multiple new participants."""
    emails = ["new1@mergington.edu", "new2@mergington.edu", "new3@mergington.edu"]
    
    for email in emails:
        response = client.post(
            f"/activities/{sample_activity}/signup",
            params={"email": email}
        )
        assert response.status_code == 200
    
    # Verify all participants were added
    activities_response = client.get("/activities")
    activities_data = activities_response.json()
    participants = activities_data[sample_activity]["participants"]
    
    for email in emails:
        assert email in participants