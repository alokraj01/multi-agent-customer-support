"""Mock knowledge base articles and FAQs."""

KNOWLEDGE_BASE = {
    "return_policy": {
        "title": "Return Policy",
        "category": "policies",
        "content": (
            "TechGadgets Return Policy:\n"
            "- Standard returns: 30 days from delivery for unused items in original packaging\n"
            "- Defective items: 90 days from delivery, we cover return shipping\n"
            "- Final sale items: Cannot be returned\n"
            "- Refund timeline: 3-5 business days after we receive the item\n"
            "- Refunds go back to original payment method\n"
            "- Exchanges available for same item in different color/size"
        ),
        "keywords": ["return", "refund", "exchange", "money back", "send back"]
    },
    "shipping_policy": {
        "title": "Shipping Information",
        "category": "policies",
        "content": (
            "TechGadgets Shipping Options:\n"
            "- Standard: 5-7 business days, free on orders over $50\n"
            "- Express: 2-3 business days, $9.99\n"
            "- Next-day: Order by 2pm, $19.99\n"
            "- International: 10-15 business days, rates vary\n"
            "All orders include tracking via email."
        ),
        "keywords": ["shipping", "delivery", "tracking", "how long", "when arrive"]
    },
    "warranty_info": {
        "title": "Warranty Information",
        "category": "policies",
        "content": (
            "TechGadgets Warranty:\n"
            "- Standard: 1 year on all electronics\n"
            "- Extended: Available for 2 or 3 years\n"
            "- Covers: Manufacturing defects, hardware failures\n"
            "- Does not cover: Physical damage, water damage, normal wear\n"
            "- Claims: Contact support with order number, repair/replacement in 7-10 days"
        ),
        "keywords": ["warranty", "guarantee", "broken", "defect", "coverage", "repair"]
    },
    "payment_methods": {
        "title": "Payment Methods",
        "category": "general",
        "content": (
            "Accepted Payments:\n"
            "- Credit/debit cards: Visa, Mastercard, Amex, Discover\n"
            "- PayPal, Apple Pay, Google Pay\n"
            "- TechGadgets Gift Cards\n"
            "- Affirm financing for orders over $100"
        ),
        "keywords": ["payment", "pay", "credit card", "paypal", "financing", "gift card"]
    },
    "price_match": {
        "title": "Price Match Policy",
        "category": "policies",
        "content": (
            "We match prices from Amazon, Best Buy, and Walmart.\n"
            "Requirements: identical item, in stock at competitor, within 14 days of purchase.\n"
            "Does not apply to marketplace sellers, refurbished, or clearance items."
        ),
        "keywords": ["price match", "cheaper", "lower price", "competitor", "best price"]
    },
    "loyalty_program": {
        "title": "TechRewards Loyalty Program",
        "category": "general",
        "content": (
            "TechRewards:\n"
            "- Standard: 1 point per $1\n"
            "- Gold (500+ points): 1.5 points per $1, free express shipping\n"
            "- Platinum (2000+ points): 2 points per $1, early access to sales\n"
            "- Redeem: 100 points = $5 off\n"
            "- Points expire after 12 months of inactivity"
        ),
        "keywords": ["rewards", "points", "loyalty", "member", "discount", "gold", "platinum"]
    }
}

FAQS = {
    "track_order": {
        "question": "How do I track my order?",
        "answer": "Use the tracking link in your shipping confirmation email, log into your account, or contact support with your order number."
    },
    "cancel_order": {
        "question": "Can I cancel my order?",
        "answer": "Orders can be cancelled within 1 hour if they haven't started processing. After that, wait for delivery and initiate a return."
    },
    "change_address": {
        "question": "Can I change my shipping address?",
        "answer": "You can change your address before the order ships. Once shipped, we cannot redirect packages."
    },
    "gift_receipt": {
        "question": "How do I get a gift receipt?",
        "answer": "Select 'This is a gift' at checkout, or contact support after ordering."
    }
}
