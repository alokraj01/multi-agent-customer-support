"""Product search, details, comparison, and availability tools."""

from src.tool_result import ToolResult, ToolResultStatus
from src.data.products import PRODUCTS


def search_products(
    query: str = None,
    category: str = None,
    min_price: float = None,
    max_price: float = None,
    min_rating: float = None,
    in_stock_only: bool = True
) -> ToolResult:
    try:
        results = []
        for pid, p in PRODUCTS.items():
            if in_stock_only and not p.get("in_stock", True):
                continue
            if category and p["category"].lower() != category.lower():
                continue
            if min_price and p["price"] < min_price:
                continue
            if max_price and p["price"] > max_price:
                continue
            if min_rating and p["rating"] < min_rating:
                continue
            if query:
                searchable = f"{p['name']} {p['category']} {p.get('subcategory','')} {' '.join(p['features'])}".lower()
                if query.lower() not in searchable:
                    continue
            results.append({
                "id": pid,
                "name": p["name"],
                "category": p["category"],
                "price": p["price"],
                "rating": p["rating"],
                "reviews_count": p["reviews_count"],
                "in_stock": p["in_stock"],
                "key_features": p["features"][:3]
            })

        results.sort(key=lambda x: (-x["rating"], x["price"]))

        if not results:
            suggestions = ["Try broader search or remove filters"]
            if max_price:
                cat_products = [p for p in PRODUCTS.values() if not category or p["category"] == category]
                if cat_products:
                    cheapest = min(cat_products, key=lambda x: x["price"])
                    suggestions.append(f"Cheapest: {cheapest['name']} at ${cheapest['price']}")
            if category:
                cats = list(set(p["category"] for p in PRODUCTS.values()))
                suggestions.append(f"Categories: {', '.join(cats)}")
            if in_stock_only:
                suggestions.append("Try in_stock_only=false for out-of-stock with restock dates")
            return ToolResult(
                status=ToolResultStatus.NO_RESULTS,
                data={"products": [], "filters": {"query": query, "category": category, "max_price": max_price}},
                tool_name="search_products",
                query_used=query or "all",
                suggestions=suggestions
            )

        return ToolResult(
            status=ToolResultStatus.SUCCESS,
            data={"products": results, "total": len(results)},
            tool_name="search_products",
            query_used=query or "all"
        )
    except Exception as e:
        return ToolResult(
            status=ToolResultStatus.ERROR,
            data={},
            tool_name="search_products",
            query_used=query or "all",
            error_message=str(e)
        )


def get_product_details(product_id: str) -> ToolResult:
    try:
        if product_id in PRODUCTS:
            p = PRODUCTS[product_id]
            data = {**p, "found": True}
            if not p["in_stock"]:
                data["restock_date"] = p.get("restock_date", "Unknown")
            return ToolResult(
                status=ToolResultStatus.SUCCESS,
                data=data,
                tool_name="get_product_details",
                query_used=product_id
            )
        return ToolResult(
            status=ToolResultStatus.NO_RESULTS,
            data={"found": False},
            tool_name="get_product_details",
            query_used=product_id,
            suggestions=["Product ID not found", "Try search_products"]
        )
    except Exception as e:
        return ToolResult(
            status=ToolResultStatus.ERROR,
            data={},
            tool_name="get_product_details",
            query_used=product_id,
            error_message=str(e)
        )


def compare_products(product_ids: list) -> ToolResult:
    try:
        products = []
        for pid in product_ids:
            if pid in PRODUCTS:
                p = PRODUCTS[pid]
                products.append({
                    "id": p["id"], "name": p["name"], "price": p["price"],
                    "rating": p["rating"], "features": p["features"], "in_stock": p["in_stock"]
                })
        if len(products) < 2:
            return ToolResult(
                status=ToolResultStatus.NO_RESULTS,
                data={"success": False},
                tool_name="compare_products",
                query_used=str(product_ids),
                suggestions=["Need at least 2 valid product IDs", "Use search_products first"]
            )
        return ToolResult(
            status=ToolResultStatus.SUCCESS,
            data={
                "success": True,
                "products": products,
                "summary": {
                    "cheapest": min(products, key=lambda x: x["price"])["name"],
                    "highest_rated": max(products, key=lambda x: x["rating"])["name"],
                    "price_range": f"${min(p['price'] for p in products)} - ${max(p['price'] for p in products)}"
                }
            },
            tool_name="compare_products",
            query_used=str(product_ids)
        )
    except Exception as e:
        return ToolResult(
            status=ToolResultStatus.ERROR,
            data={},
            tool_name="compare_products",
            query_used=str(product_ids),
            error_message=str(e)
        )


def check_availability(product_id: str, quantity: int = 1) -> ToolResult:
    try:
        if product_id in PRODUCTS:
            p = PRODUCTS[product_id]
            available = p["in_stock"] and p["stock_quantity"] >= quantity
            data = {
                "product_name": p["name"],
                "available": available,
                "current_stock": p["stock_quantity"],
                "requested": quantity
            }
            if not p["in_stock"]:
                data["restock_date"] = p.get("restock_date", "Unknown")
                data["message"] = f"Out of stock. Expected: {data['restock_date']}"
            elif not available:
                data["message"] = f"Only {p['stock_quantity']} available"
            else:
                data["message"] = "Available"
            return ToolResult(
                status=ToolResultStatus.SUCCESS,
                data=data,
                tool_name="check_availability",
                query_used=product_id
            )
        return ToolResult(
            status=ToolResultStatus.NO_RESULTS,
            data={"found": False},
            tool_name="check_availability",
            query_used=product_id,
            suggestions=["Product not found"]
        )
    except Exception as e:
        return ToolResult(
            status=ToolResultStatus.ERROR,
            data={},
            tool_name="check_availability",
            query_used=product_id,
            error_message=str(e)
        )
