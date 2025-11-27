"""
Sample Fraud Case Data

This module contains fake fraud cases for testing the fraud alert agent.
All data is completely fictional and for demonstration purposes only.
"""

SAMPLE_FRAUD_CASES = [
    {
        "user_name": "John Smith",
        "security_identifier": "12345",
        "card_ending": "4242",
        "transaction_amount": 1299.99,
        "merchant_name": "TechGadgets International",
        "transaction_category": "e-commerce",
        "transaction_source": "alibaba.com",
        "transaction_time": "2025-11-27 14:23:00",
        "transaction_location": "Shanghai, China",
        "status": "pending_review"
    },
    {
        "user_name": "Sarah Johnson",
        "security_identifier": "67890",
        "card_ending": "8765",
        "transaction_amount": 2499.50,
        "merchant_name": "Luxury Fashion Outlet",
        "transaction_category": "retail",
        "transaction_source": "fashionlux.ru",
        "transaction_time": "2025-11-27 09:15:00",
        "transaction_location": "Moscow, Russia",
        "status": "pending_review"
    },
    {
        "user_name": "Michael Chen",
        "security_identifier": "54321",
        "card_ending": "1234",
        "transaction_amount": 599.00,
        "merchant_name": "Global Electronics Store",
        "transaction_category": "e-commerce",
        "transaction_source": "amazon.com",
        "transaction_time": "2025-11-27 18:45:00",
        "transaction_location": "Seattle, USA",
        "status": "pending_review"
    },
    {
        "user_name": "Emily Rodriguez",
        "security_identifier": "98765",
        "card_ending": "5678",
        "transaction_amount": 3750.00,
        "merchant_name": "Premium Travel Services",
        "transaction_category": "travel",
        "transaction_source": "traveldeals.xyz",
        "transaction_time": "2025-11-27 11:30:00",
        "transaction_location": "Dubai, UAE",
        "status": "pending_review"
    },
    {
        "user_name": "David Park",
        "security_identifier": "11111",
        "card_ending": "9999",
        "transaction_amount": 89.99,
        "merchant_name": "QuickMart Convenience",
        "transaction_category": "retail",
        "transaction_source": "quickmart-local.com",
        "transaction_time": "2025-11-27 16:20:00",
        "transaction_location": "Los Angeles, USA",
        "status": "pending_review"
    }
]
