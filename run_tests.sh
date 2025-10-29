#!/bin/bash

# FastAPI Test Runner Script
# This script runs the complete test suite for the Mergington High School API

echo "🧪 Running FastAPI Tests for Mergington High School API"
echo "========================================================"

# Run tests with coverage
echo "Running tests with coverage..."
python -m pytest tests/ --cov=src --cov-report=term-missing --cov-report=html -v

echo ""
echo "✅ Tests completed!"
echo "📊 Coverage report generated in htmlcov/ directory"
echo "🌐 Open htmlcov/index.html in a browser to view detailed coverage report"