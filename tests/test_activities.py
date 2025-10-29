"""
Tests for the activities endpoint.
"""
import pytest


def test_get_activities_returns_all_activities(client, reset_activities):
    """Test that GET /activities returns all activities."""
    response = client.get("/activities")
    assert response.status_code == 200
    
    data = response.json()
    assert isinstance(data, dict)
    assert len(data) == 9  # We have 9 activities in our initial data
    
    # Check that key activities are present
    assert "Chess Club" in data
    assert "Programming Class" in data
    assert "Gym Class" in data
    assert "Soccer Team" in data


def test_get_activities_structure(client, reset_activities):
    """Test that activities have the correct structure."""
    response = client.get("/activities")
    assert response.status_code == 200
    
    data = response.json()
    chess_club = data["Chess Club"]
    
    # Check that each activity has the required fields
    assert "description" in chess_club
    assert "schedule" in chess_club
    assert "max_participants" in chess_club
    assert "participants" in chess_club
    
    # Check data types
    assert isinstance(chess_club["description"], str)
    assert isinstance(chess_club["schedule"], str)
    assert isinstance(chess_club["max_participants"], int)
    assert isinstance(chess_club["participants"], list)


def test_activities_initial_participants(client, reset_activities):
    """Test that activities have initial participants."""
    response = client.get("/activities")
    assert response.status_code == 200
    
    data = response.json()
    chess_club = data["Chess Club"]
    
    # Chess club should have initial participants
    assert len(chess_club["participants"]) == 2
    assert "michael@mergington.edu" in chess_club["participants"]
    assert "daniel@mergington.edu" in chess_club["participants"]