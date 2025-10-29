"""
Integration tests for the complete workflow of the application.
"""
import pytest


def test_complete_workflow(client, reset_activities):
    """Test a complete workflow: view activities, signup, remove participant."""
    new_email = "workflow@mergington.edu"
    activity = "Programming Class"
    
    # 1. Get initial activities
    initial_response = client.get("/activities")
    assert initial_response.status_code == 200
    initial_data = initial_response.json()
    initial_participants = len(initial_data[activity]["participants"])
    
    # 2. Sign up for an activity
    signup_response = client.post(
        f"/activities/{activity}/signup",
        params={"email": new_email}
    )
    assert signup_response.status_code == 200
    
    # 3. Verify signup worked
    after_signup_response = client.get("/activities")
    after_signup_data = after_signup_response.json()
    assert len(after_signup_data[activity]["participants"]) == initial_participants + 1
    assert new_email in after_signup_data[activity]["participants"]
    
    # 4. Remove the participant
    remove_response = client.delete(f"/activities/{activity}/participants/{new_email}")
    assert remove_response.status_code == 200
    
    # 5. Verify removal worked
    final_response = client.get("/activities")
    final_data = final_response.json()
    assert len(final_data[activity]["participants"]) == initial_participants
    assert new_email not in final_data[activity]["participants"]


def test_multiple_activities_signup(client, reset_activities):
    """Test signing up for multiple activities."""
    email = "multi@mergington.edu"
    activities_to_join = ["Chess Club", "Programming Class", "Art Workshop"]
    
    # Sign up for multiple activities
    for activity in activities_to_join:
        response = client.post(
            f"/activities/{activity}/signup",
            params={"email": email}
        )
        assert response.status_code == 200
    
    # Verify participant is in all activities
    activities_response = client.get("/activities")
    activities_data = activities_response.json()
    
    for activity in activities_to_join:
        assert email in activities_data[activity]["participants"]


def test_edge_case_special_characters_in_email(client, reset_activities):
    """Test signup and removal with special characters in email."""
    special_email = "test.user+tag@mergington.edu"
    activity = "Science Club"
    
    # Signup with special email
    signup_response = client.post(
        f"/activities/{activity}/signup",
        params={"email": special_email}
    )
    assert signup_response.status_code == 200
    
    # Verify signup
    activities_response = client.get("/activities")
    activities_data = activities_response.json()
    assert special_email in activities_data[activity]["participants"]
    
    # Remove participant
    remove_response = client.delete(f"/activities/{activity}/participants/{special_email}")
    assert remove_response.status_code == 200
    
    # Verify removal
    final_response = client.get("/activities")
    final_data = final_response.json()
    assert special_email not in final_data[activity]["participants"]