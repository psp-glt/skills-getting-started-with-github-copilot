"""
Tests for the participant removal functionality.
"""
import pytest


def test_remove_participant_success(client, reset_activities, sample_activity):
    """Test successful removal of a participant."""
    # Use an existing participant
    email_to_remove = "michael@mergington.edu"
    
    response = client.delete(f"/activities/{sample_activity}/participants/{email_to_remove}")
    
    assert response.status_code == 200
    data = response.json()
    assert data["message"] == f"Removed {email_to_remove} from {sample_activity}"
    
    # Verify the participant was removed
    activities_response = client.get("/activities")
    activities_data = activities_response.json()
    assert email_to_remove not in activities_data[sample_activity]["participants"]


def test_remove_participant_nonexistent_activity(client, reset_activities):
    """Test removing participant from nonexistent activity."""
    response = client.delete("/activities/Nonexistent Activity/participants/test@mergington.edu")
    
    assert response.status_code == 404
    data = response.json()
    assert data["detail"] == "Activity not found"


def test_remove_nonexistent_participant(client, reset_activities, sample_activity):
    """Test removing a participant who is not signed up."""
    non_participant_email = "notregistered@mergington.edu"
    
    response = client.delete(f"/activities/{sample_activity}/participants/{non_participant_email}")
    
    assert response.status_code == 404
    data = response.json()
    assert data["detail"] == "Participant not found in this activity"


def test_remove_participant_then_signup_again(client, reset_activities, sample_activity):
    """Test removing a participant and then signing them up again."""
    email = "michael@mergington.edu"
    
    # Remove the participant
    remove_response = client.delete(f"/activities/{sample_activity}/participants/{email}")
    assert remove_response.status_code == 200
    
    # Sign them up again
    signup_response = client.post(
        f"/activities/{sample_activity}/signup",
        params={"email": email}
    )
    assert signup_response.status_code == 200
    
    # Verify they are back in the participants list
    activities_response = client.get("/activities")
    activities_data = activities_response.json()
    assert email in activities_data[sample_activity]["participants"]


def test_remove_all_participants_from_activity(client, reset_activities, sample_activity):
    """Test removing all participants from an activity."""
    # Get initial participants
    activities_response = client.get("/activities")
    activities_data = activities_response.json()
    initial_participants = activities_data[sample_activity]["participants"].copy()
    
    # Remove all participants
    for email in initial_participants:
        response = client.delete(f"/activities/{sample_activity}/participants/{email}")
        assert response.status_code == 200
    
    # Verify no participants remain
    final_activities_response = client.get("/activities")
    final_activities_data = final_activities_response.json()
    assert len(final_activities_data[sample_activity]["participants"]) == 0