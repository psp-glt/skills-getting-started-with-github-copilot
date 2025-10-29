# FastAPI Tests for Mergington High School API

This directory contains comprehensive pytest tests for the Mergington High School extracurricular activities API.

## Test Structure

### Test Files

- **`test_app.py`** - Tests for basic application functionality (root redirect, app metadata)
- **`test_activities.py`** - Tests for the `/activities` endpoint (data structure, content validation)
- **`test_signup.py`** - Tests for the signup functionality (`POST /activities/{name}/signup`)
- **`test_remove_participant.py`** - Tests for participant removal (`DELETE /activities/{name}/participants/{email}`)
- **`test_integration.py`** - End-to-end integration tests covering complete workflows
- **`conftest.py`** - Test fixtures and configuration

### Test Coverage

Our test suite provides **100% code coverage** of the FastAPI application, testing:

- ✅ All API endpoints (`/`, `/activities`, signup, remove participant)
- ✅ Success scenarios (normal operations)
- ✅ Error scenarios (404s, 400s, validation errors)
- ✅ Edge cases (special characters, multiple operations)
- ✅ Data integrity (participant lists, state management)
- ✅ Complete workflows (signup → remove → signup again)

## Running Tests

### Quick Run
```bash
# Run all tests
pytest tests/

# Run with verbose output
pytest tests/ -v

# Run specific test file
pytest tests/test_signup.py -v
```

### With Coverage
```bash
# Run tests with coverage report
pytest tests/ --cov=src --cov-report=term-missing

# Generate HTML coverage report
pytest tests/ --cov=src --cov-report=html
```

### Using the Test Script
```bash
# Run the complete test suite with coverage
./run_tests.sh
```

## Test Features

### Fixtures
- **`client`** - TestClient for making HTTP requests
- **`reset_activities`** - Resets activity data before/after each test
- **`sample_email`** - Provides a test email address
- **`sample_activity`** - Provides a test activity name

### Key Test Scenarios

1. **Basic Functionality Tests**
   - Root endpoint redirects correctly
   - Activities endpoint returns proper data structure
   - All initial activities are present

2. **Signup Tests**
   - Successful participant signup
   - Duplicate signup prevention
   - Nonexistent activity handling
   - Multiple participant registration

3. **Removal Tests**
   - Successful participant removal
   - Nonexistent participant handling
   - Nonexistent activity handling
   - Re-signup after removal

4. **Integration Tests**
   - Complete user workflows
   - Multiple activity participation
   - Special character handling in emails

## Dependencies

The following packages are required for testing:

```
pytest>=8.0.0
pytest-asyncio>=1.2.0
pytest-cov>=7.0.0
httpx>=0.28.0
```

## Test Data

Tests use the same initial activity data as the main application, ensuring consistency between test and production environments. The `reset_activities` fixture ensures each test starts with a clean state.

## Continuous Integration

These tests are designed to run in CI/CD pipelines and provide reliable validation of API functionality across different environments.