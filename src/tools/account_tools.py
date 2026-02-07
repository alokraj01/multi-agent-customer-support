"""Account and order management tools."""

import json
from src.tool_result import ToolResult, ToolResultStatus
from src.data.customers import CUSTOMERS
from src.data.orders import ORDERS


def lookup_customer(email: str = None, phone: str = None) -> ToolResult:
    try:
        if email and email in CUSTOMERS:
            c = CUSTOMERS[email]
            return ToolResult(
                status=ToolResultStatus.SUCCESS,
                data={
                    "found": True,
                    "customer_id": c["customer_id"],
                    "name": c["name"],
                    "email": c["email"],
                    "tier": c["tier"],
                    "rewards_points": c["rewards_points"],
                    "total_orders": len(c["orders"])
                },
                tool_name="lookup_customer",
                query_used=email or phone or ""
            )
        return ToolResult(
            status=ToolResultStatus.NO_RESULTS,
            data={"found": False},
            tool_name="lookup_customer",
            query_used=email or phone or "",
            suggestions=["Ask customer to verify email", "Try phone number"]
        )
    except Exception as e:
        return ToolResult(
            status=ToolResultStatus.ERROR,
            data={},
            tool_name="lookup_customer",
            query_used=email or phone or "",
            error_message=str(e)
        )


def get_customer_orders(customer_id: str) -> ToolResult:
    try:
        orders = []
        for oid, order in ORDERS.items():
            if order["customer_id"] == customer_id:
                orders.append({
                    "order_id": order["order_id"],
                    "date": order["date"],
                    "total": order["total"],
                    "status": order["status"],
                    "items": ", ".join(i["name"] for i in order["items"])
                })
        if not orders:
            return ToolResult(
                status=ToolResultStatus.NO_RESULTS,
                data={"orders": [], "count": 0},
                tool_name="get_customer_orders",
                query_used=customer_id,
                suggestions=["Verify customer ID", "Customer may be new with no orders"]
            )
        return ToolResult(
            status=ToolResultStatus.SUCCESS,
            data={"orders": orders, "count": len(orders)},
            tool_name="get_customer_orders",
            query_used=customer_id
        )
    except Exception as e:
        return ToolResult(
            status=ToolResultStatus.ERROR,
            data={},
            tool_name="get_customer_orders",
            query_used=customer_id,
            error_message=str(e)
        )


def get_order_details(order_id: str) -> ToolResult:
    try:
        if order_id in ORDERS:
            order = ORDERS[order_id]
            return ToolResult(
                status=ToolResultStatus.SUCCESS,
                data={
                    "found": True,
                    "order_id": order["order_id"],
                    "items": order["items"],
                    "total": order["total"],
                    "status": order["status"],
                    "date": order["date"]
                },
                tool_name="get_order_details",
                query_used=order_id
            )
        return ToolResult(
            status=ToolResultStatus.NO_RESULTS,
            data={"found": False},
            tool_name="get_order_details",
            query_used=order_id,
            suggestions=["Verify order ID with customer"]
        )
    except Exception as e:
        return ToolResult(
            status=ToolResultStatus.ERROR,
            data={},
            tool_name="get_order_details",
            query_used=order_id,
            error_message=str(e)
        )


def process_return(order_id: str, reason: str, items: list = None) -> ToolResult:
    try:
        if order_id not in ORDERS:
            return ToolResult(
                status=ToolResultStatus.NO_RESULTS,
                data={"success": False},
                tool_name="process_return",
                query_used=order_id,
                suggestions=["Order not found, verify ID"]
            )
        order = ORDERS[order_id]
        if order["status"] != "delivered":
            return ToolResult(
                status=ToolResultStatus.NO_RESULTS,
                data={"success": False, "reason": f"Order status is '{order['status']}', must be 'delivered'"},
                tool_name="process_return",
                query_used=order_id,
                suggestions=[f"Order is {order['status']}, not eligible for return yet"]
            )
        return ToolResult(
            status=ToolResultStatus.SUCCESS,
            data={
                "success": True,
                "return_id": f"ret_{order_id}",
                "refund_amount": order["total"],
                "message": "Return initiated. Shipping label sent via email within 24 hours."
            },
            tool_name="process_return",
            query_used=order_id
        )
    except Exception as e:
        return ToolResult(
            status=ToolResultStatus.ERROR,
            data={},
            tool_name="process_return",
            query_used=order_id,
            error_message=str(e)
        )


def create_support_ticket(customer_id: str, issue: str, priority: str = "normal") -> ToolResult:
    try:
        return ToolResult(
            status=ToolResultStatus.SUCCESS,
            data={
                "success": True,
                "ticket_id": "TKT-12345",
                "message": f"Ticket created ({priority} priority). Human agent will respond within 24 hours."
            },
            tool_name="create_support_ticket",
            query_used=f"{customer_id}: {issue}"
        )
    except Exception as e:
        return ToolResult(
            status=ToolResultStatus.ERROR,
            data={},
            tool_name="create_support_ticket",
            query_used=customer_id,
            error_message=str(e)
        )
