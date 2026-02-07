"""Mock customer database."""

CUSTOMERS = {
    "john@example.com": {
        "customer_id": "cust_001",
        "name": "John Smith",
        "email": "john@example.com",
        "phone": "+1-555-0123",
        "tier": "gold",
        "rewards_points": 750,
        "orders": ["ord_101", "ord_102", "ord_103"]
    },
    "sarah@example.com": {
        "customer_id": "cust_002",
        "name": "Sarah Johnson",
        "email": "sarah@example.com",
        "phone": "+1-555-0456",
        "tier": "standard",
        "rewards_points": 120,
        "orders": ["ord_201"]
    }
}
