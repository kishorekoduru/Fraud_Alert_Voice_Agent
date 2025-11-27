"""
Tests for Fraud Alert Agent

This module contains tests for the fraud database and agent functionality.
"""

import pytest
import sqlite3
from pathlib import Path
import sys

# Add src to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from fraud_database import (
    init_database,
    get_fraud_case_by_username,
    update_fraud_case_status,
    get_all_fraud_cases,
    reset_case_status,
    DB_PATH
)


@pytest.fixture(scope="function")
def test_db():
    """Create a test database and clean up after tests."""
    # Remove existing test database if it exists
    if DB_PATH.exists():
        DB_PATH.unlink()
    
    # Initialize fresh database
    init_database()
    
    yield
    
    # Cleanup after test
    if DB_PATH.exists():
        DB_PATH.unlink()


def test_database_initialization(test_db):
    """Test that database initializes correctly with sample data."""
    cases = get_all_fraud_cases()
    
    # Should have 5 sample cases
    assert len(cases) == 5
    
    # All should be pending_review initially
    for case in cases:
        assert case['status'] == 'pending_review'
        assert case['user_name'] is not None
        assert case['security_identifier'] is not None


def test_get_fraud_case_by_username(test_db):
    """Test retrieving fraud case by username."""
    # Test with existing user
    case = get_fraud_case_by_username("John Smith")
    assert case is not None
    assert case['user_name'] == "John Smith"
    assert case['card_ending'] == "4242"
    assert case['status'] == 'pending_review'
    
    # Test case-insensitive search
    case2 = get_fraud_case_by_username("john smith")
    assert case2 is not None
    assert case2['user_name'] == "John Smith"
    
    # Test with non-existent user
    case3 = get_fraud_case_by_username("Non Existent User")
    assert case3 is None


def test_update_fraud_case_status(test_db):
    """Test updating fraud case status."""
    # Get a case
    case = get_fraud_case_by_username("Sarah Johnson")
    assert case is not None
    case_id = case['id']
    
    # Update to confirmed_safe
    success = update_fraud_case_status(
        case_id,
        'confirmed_safe',
        'Customer confirmed transaction as legitimate'
    )
    assert success is True
    
    # Verify update
    # Note: After update, case won't be returned by get_fraud_case_by_username
    # because it only returns pending_review cases
    all_cases = get_all_fraud_cases()
    updated_case = next((c for c in all_cases if c['id'] == case_id), None)
    assert updated_case is not None
    assert updated_case['status'] == 'confirmed_safe'
    assert 'legitimate' in updated_case['outcome_note']


def test_update_to_confirmed_fraud(test_db):
    """Test updating case to confirmed_fraud status."""
    case = get_fraud_case_by_username("Michael Chen")
    assert case is not None
    case_id = case['id']
    
    success = update_fraud_case_status(
        case_id,
        'confirmed_fraud',
        'Customer denied making the transaction'
    )
    assert success is True
    
    # Verify update
    all_cases = get_all_fraud_cases()
    updated_case = next((c for c in all_cases if c['id'] == case_id), None)
    assert updated_case['status'] == 'confirmed_fraud'


def test_update_to_verification_failed(test_db):
    """Test updating case to verification_failed status."""
    case = get_fraud_case_by_username("Emily Rodriguez")
    assert case is not None
    case_id = case['id']
    
    success = update_fraud_case_status(
        case_id,
        'verification_failed',
        'Customer failed security verification'
    )
    assert success is True
    
    # Verify update
    all_cases = get_all_fraud_cases()
    updated_case = next((c for c in all_cases if c['id'] == case_id), None)
    assert updated_case['status'] == 'verification_failed'


def test_reset_case_status(test_db):
    """Test resetting a case back to pending_review."""
    # Update a case first
    case = get_fraud_case_by_username("David Park")
    case_id = case['id']
    update_fraud_case_status(case_id, 'confirmed_safe', 'Test outcome')
    
    # Reset it
    success = reset_case_status("David Park")
    assert success is True
    
    # Verify it's back to pending
    case_after_reset = get_fraud_case_by_username("David Park")
    assert case_after_reset is not None
    assert case_after_reset['status'] == 'pending_review'
    assert case_after_reset['outcome_note'] == ''


def test_multiple_cases_same_user(test_db):
    """Test that only pending cases are returned when multiple exist."""
    # This test verifies the query returns only pending_review cases
    case = get_fraud_case_by_username("John Smith")
    assert case is not None
    
    # Mark it as resolved
    update_fraud_case_status(case['id'], 'confirmed_safe', 'Resolved')
    
    # Try to get it again - should return None since no pending cases
    case2 = get_fraud_case_by_username("John Smith")
    assert case2 is None


def test_case_data_integrity(test_db):
    """Test that all required fields are present in fraud cases."""
    cases = get_all_fraud_cases()
    
    required_fields = [
        'id', 'user_name', 'security_identifier', 'card_ending',
        'transaction_amount', 'merchant_name', 'transaction_category',
        'transaction_source', 'transaction_time', 'transaction_location',
        'status', 'created_at', 'updated_at'
    ]
    
    for case in cases:
        for field in required_fields:
            assert field in case
            assert case[field] is not None or field == 'outcome_note'


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
