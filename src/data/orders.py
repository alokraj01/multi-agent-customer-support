"""Mock order database."""

ORDERS = {
    "ord_101": {
        "order_id": "ord_101",
        "customer_id": "cust_001",
        "items": [{"product_id": "prod_001", "name": "ProSound Wireless Headphones", "price": 149.99, "quantity": 1}],
        "total": 149.99,
        "status": "delivered",
        "date": "2025-01-15"
    },
    "ord_102": {
        "order_id": "ord_102",
        "customer_id": "cust_001",
        "items": [{"product_id": "prod_008", "name": "PowerBank Ultra 20000", "price": 59.99, "quantity": 1}],
        "total": 59.99,
        "status": "shipped",
        "date": "2025-01-20"
    },
    "ord_103": {
        "order_id": "ord_103",
        "customer_id": "cust_001",
        "items": [{"product_id": "prod_002", "name": "BudgetSound Wireless Earbuds", "price": 49.99, "quantity": 1}],
        "total": 49.99,
        "status": "processing",
        "date": "2025-01-25"
    },
    "ord_201": {
        "order_id": "ord_201",
        "customer_id": "cust_002",
        "items": [{"product_id": "prod_007", "name": "SmartWatch Pro", "price": 349.99, "quantity": 1}],
        "total": 349.99,
        "status": "delivered",
        "date": "2025-01-18"
    }
}
