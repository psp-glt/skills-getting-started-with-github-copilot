"""
Tests for the root endpoint and basic application functionality.
"""
import pytest
from fastapi.testclient import TestClient


def test_root_redirect(client):
    """Test that the root endpoint redirects to the static HTML page."""
    response = client.get("/")
    assert response.status_code == 200
    # The redirect should lead us to the static page eventually


def test_app_title():
    """Test that the application has the correct title."""
    from src.app import app
    assert app.title == "Mergington High School API"


def test_app_description():
    """Test that the application has the correct description.""" 
    from src.app import app
    assert app.description == "API for viewing and signing up for extracurricular activities"