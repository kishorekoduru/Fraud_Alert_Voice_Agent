#!/usr/bin/env python3
"""
Helper script to view and reset fraud cases for testing.

Usage:
    python view_cases.py              # View all cases
    python view_cases.py reset john   # Reset John Smith's case
"""

import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent / "src"))

from fraud_database import get_all_fraud_cases, reset_case_status
import json


def view_all_cases():
    """Display all fraud cases in a readable format."""
    cases = get_all_fraud_cases()
    
    print("\n" + "="*80)
    print("FRAUD CASES DATABASE")
    print("="*80 + "\n")
    
    for case in cases:
        print(f"Case ID: {case['id']}")
        print(f"Customer: {case['user_name']}")
        print(f"Security ID: {case['security_identifier']}")
        print(f"Card Ending: {case['card_ending']}")
        print(f"Amount: ${case['transaction_amount']:.2f}")
        print(f"Merchant: {case['merchant_name']}")
        print(f"Location: {case['transaction_location']}")
        print(f"Time: {case['transaction_time']}")
        print(f"Status: {case['status']}")
        if case['outcome_note']:
            print(f"Outcome: {case['outcome_note']}")
        print("-" * 80)
    
    print(f"\nTotal cases: {len(cases)}")
    print()


def reset_case(username):
    """Reset a case back to pending_review status."""
    success = reset_case_status(username)
    if success:
        print(f"✓ Successfully reset case for {username}")
    else:
        print(f"✗ Failed to reset case for {username}")


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "reset":
        if len(sys.argv) < 3:
            print("Usage: python view_cases.py reset <username>")
            sys.exit(1)
        
        # Join remaining args as username
        username = " ".join(sys.argv[2:])
        reset_case(username)
        print()
        view_all_cases()
    else:
        view_all_cases()
