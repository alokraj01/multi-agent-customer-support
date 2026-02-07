"""Conversation state management."""

from dataclasses import dataclass, field
from typing import Optional, List
from enum import Enum


class ConversationStatus(Enum):
    ACTIVE = "active"
    AWAITING_CLARIFICATION = "awaiting_clarification"
    RESOLVED = "resolved"
    ESCALATED = "escalated"


@dataclass
class ConversationState:
    customer_id: Optional[str] = None
    customer_email: Optional[str] = None
    customer_name: Optional[str] = None
    primary_intent: Optional[str] = None
    order_id: Optional[str] = None
    product_interests: List[str] = field(default_factory=list)
    status: ConversationStatus = ConversationStatus.ACTIVE
    clarification_needed: list = field(default_factory=list)
    actions_taken: list = field(default_factory=list)

    def to_context_string(self) -> str:
        parts = ["Current conversation state:"]
        if self.customer_id:
            parts.append(f"- Customer: {self.customer_name} ({self.customer_email})")
        else:
            parts.append("- Customer: Not yet identified (may not be needed)")
        if self.primary_intent:
            parts.append(f"- Intent: {self.primary_intent}")
        if self.order_id:
            parts.append(f"- Order: {self.order_id}")
        if self.product_interests:
            parts.append(f"- Product interests: {', '.join(self.product_interests)}")
        if self.actions_taken:
            parts.append(f"- Tools used: {', '.join(self.actions_taken)}")
        if self.clarification_needed:
            parts.append(f"- Still need: {', '.join(self.clarification_needed)}")
        return "\n".join(parts)

    def update_from_tool_result(self, tool_name: str, result: dict):
        if tool_name == "lookup_customer" and result.get("found"):
            self.customer_id = result["customer_id"]
            self.customer_email = result["email"]
            self.customer_name = result["name"]
        elif tool_name == "search_products" and result.get("products"):
            categories = set(p.get("category", "") for p in result["products"])
            self.product_interests.extend(categories)
        self.actions_taken.append(tool_name)
