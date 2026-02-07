"""Mock product catalog."""

PRODUCTS = {
    "prod_001": {
        "id": "prod_001",
        "name": "ProSound Wireless Headphones",
        "category": "audio",
        "subcategory": "headphones",
        "price": 149.99,
        "rating": 4.5,
        "reviews_count": 1250,
        "features": ["Active noise cancellation", "40-hour battery", "Bluetooth 5.2", "Foldable"],
        "in_stock": True,
        "stock_quantity": 45,
        "description": "Premium wireless headphones with industry-leading noise cancellation."
    },
    "prod_002": {
        "id": "prod_002",
        "name": "BudgetSound Wireless Earbuds",
        "category": "audio",
        "subcategory": "earbuds",
        "price": 49.99,
        "rating": 4.2,
        "reviews_count": 3200,
        "features": ["8-hour battery", "IPX4 water resistant", "Touch controls"],
        "in_stock": True,
        "stock_quantity": 120,
        "description": "Affordable wireless earbuds with great sound quality."
    },
    "prod_003": {
        "id": "prod_003",
        "name": "UltraBook Pro 15",
        "category": "computers",
        "subcategory": "laptops",
        "price": 1299.99,
        "rating": 4.7,
        "reviews_count": 890,
        "features": ["Intel i7", "16GB RAM", "512GB SSD", "15.6\" 4K display"],
        "in_stock": True,
        "stock_quantity": 15,
        "description": "Powerful laptop for professionals and creators."
    },
    "prod_004": {
        "id": "prod_004",
        "name": "UltraBook Air 13",
        "category": "computers",
        "subcategory": "laptops",
        "price": 899.99,
        "rating": 4.6,
        "reviews_count": 2100,
        "features": ["Intel i5", "8GB RAM", "256GB SSD", "13.3\" display", "All-day battery"],
        "in_stock": True,
        "stock_quantity": 32,
        "description": "Thin and light laptop for everyday productivity."
    },
    "prod_005": {
        "id": "prod_005",
        "name": "GamerBook X17",
        "category": "computers",
        "subcategory": "laptops",
        "price": 1799.99,
        "rating": 4.8,
        "reviews_count": 650,
        "features": ["Intel i9", "32GB RAM", "1TB SSD", "RTX 4070", "17.3\" 165Hz"],
        "in_stock": False,
        "stock_quantity": 0,
        "restock_date": "2025-02-15",
        "description": "Ultimate gaming laptop with desktop-class performance."
    },
    "prod_006": {
        "id": "prod_006",
        "name": "StudyBook 14",
        "category": "computers",
        "subcategory": "laptops",
        "price": 549.99,
        "rating": 4.3,
        "reviews_count": 4500,
        "features": ["Intel i3", "8GB RAM", "128GB SSD", "14\" display"],
        "in_stock": True,
        "stock_quantity": 78,
        "description": "Affordable laptop perfect for students."
    },
    "prod_007": {
        "id": "prod_007",
        "name": "SmartWatch Pro",
        "category": "wearables",
        "subcategory": "smartwatches",
        "price": 349.99,
        "rating": 4.4,
        "reviews_count": 1800,
        "features": ["Heart rate monitor", "GPS", "5-day battery", "Water resistant 50m"],
        "in_stock": True,
        "stock_quantity": 55,
        "description": "Advanced smartwatch for fitness enthusiasts."
    },
    "prod_008": {
        "id": "prod_008",
        "name": "PowerBank Ultra 20000",
        "category": "accessories",
        "subcategory": "power",
        "price": 59.99,
        "rating": 4.6,
        "reviews_count": 5600,
        "features": ["20000mAh", "65W fast charging", "USB-C + USB-A"],
        "in_stock": True,
        "stock_quantity": 200,
        "description": "High-capacity power bank that can charge laptops."
    }
}
