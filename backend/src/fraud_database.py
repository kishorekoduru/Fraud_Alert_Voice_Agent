"""
Fraud Alert Database Module

This module handles all database operations for fraud case management.
Uses SQLite for simplicity and ease of setup.
"""

import sqlite3
import logging
from datetime import datetime
from pathlib import Path
from typing import Optional, List, Dict, Any

logger = logging.getLogger(__name__)

# Database file path
DB_PATH = Path(__file__).parent / "fraud_cases.db"


def get_connection() -> sqlite3.Connection:
    """Get a database connection with row factory for dict-like access."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_database() -> None:
    """
    Initialize the database schema and populate with sample data.
    Creates the fraud_cases table if it doesn't exist.
    """
    conn = get_connection()
    cursor = conn.cursor()

    # Create fraud_cases table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS fraud_cases (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_name TEXT NOT NULL,
            security_identifier TEXT NOT NULL,
            card_ending TEXT NOT NULL,
            transaction_amount REAL NOT NULL,
            merchant_name TEXT NOT NULL,
            transaction_category TEXT NOT NULL,
            transaction_source TEXT NOT NULL,
            transaction_time TEXT NOT NULL,
            transaction_location TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'pending_review',
            outcome_note TEXT,
            created_at TEXT NOT NULL,
            updated_at TEXT NOT NULL
        )
    """)

    # Check if we already have data
    cursor.execute("SELECT COUNT(*) as count FROM fraud_cases")
    count = cursor.fetchone()["count"]

    if count == 0:
        logger.info("Populating database with sample fraud cases...")
        from sample_fraud_data import SAMPLE_FRAUD_CASES

        for case in SAMPLE_FRAUD_CASES:
            cursor.execute("""
                INSERT INTO fraud_cases (
                    user_name, security_identifier, card_ending,
                    transaction_amount, merchant_name, transaction_category,
                    transaction_source, transaction_time, transaction_location,
                    status, outcome_note, created_at, updated_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                case["user_name"],
                case["security_identifier"],
                case["card_ending"],
                case["transaction_amount"],
                case["merchant_name"],
                case["transaction_category"],
                case["transaction_source"],
                case["transaction_time"],
                case["transaction_location"],
                case["status"],
                case.get("outcome_note", ""),
                datetime.now().isoformat(),
                datetime.now().isoformat()
            ))

        conn.commit()
        logger.info(f"Database initialized with {len(SAMPLE_FRAUD_CASES)} sample cases")
    else:
        logger.info(f"Database already contains {count} fraud cases")

    conn.close()


def get_fraud_case_by_username(username: str) -> Optional[Dict[str, Any]]:
    """
    Retrieve a pending fraud case by customer username.

    Args:
        username: The customer's name (case-insensitive)

    Returns:
        Dictionary containing fraud case data, or None if not found
    """
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM fraud_cases
        WHERE LOWER(user_name) = LOWER(?)
        AND status = 'pending_review'
        ORDER BY created_at DESC
        LIMIT 1
    """, (username,))

    row = cursor.fetchone()
    conn.close()

    if row:
        return dict(row)
    return None


def update_fraud_case_status(
    case_id: int,
    status: str,
    outcome_note: str
) -> bool:
    """
    Update the status and outcome of a fraud case.

    Args:
        case_id: The ID of the fraud case
        status: New status (confirmed_safe, confirmed_fraud, verification_failed)
        outcome_note: Description of the outcome

    Returns:
        True if update was successful, False otherwise
    """
    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute("""
            UPDATE fraud_cases
            SET status = ?,
                outcome_note = ?,
                updated_at = ?
            WHERE id = ?
        """, (status, outcome_note, datetime.now().isoformat(), case_id))

        conn.commit()
        success = cursor.rowcount > 0

        if success:
            logger.info(f"Updated fraud case {case_id} to status: {status}")
        else:
            logger.warning(f"No fraud case found with ID: {case_id}")

        conn.close()
        return success

    except Exception as e:
        logger.error(f"Error updating fraud case: {e}")
        conn.close()
        return False


def get_all_fraud_cases() -> List[Dict[str, Any]]:
    """
    Retrieve all fraud cases for debugging/monitoring.

    Returns:
        List of dictionaries containing fraud case data
    """
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM fraud_cases ORDER BY created_at DESC")
    rows = cursor.fetchall()
    conn.close()

    return [dict(row) for row in rows]


def reset_case_status(username: str) -> bool:
    """
    Reset a fraud case back to pending_review status for testing.

    Args:
        username: The customer's name

    Returns:
        True if reset was successful, False otherwise
    """
    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute("""
            UPDATE fraud_cases
            SET status = 'pending_review',
                outcome_note = '',
                updated_at = ?
            WHERE LOWER(user_name) = LOWER(?)
        """, (datetime.now().isoformat(), username))

        conn.commit()
        success = cursor.rowcount > 0
        conn.close()
        return success

    except Exception as e:
        logger.error(f"Error resetting fraud case: {e}")
        conn.close()
        return False
