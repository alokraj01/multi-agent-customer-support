"""Standardized tool result wrapper for failure handling."""

import json
from dataclasses import dataclass, field
from typing import Optional, List
from enum import Enum


class ToolResultStatus(Enum):
    SUCCESS = "success"
    NO_RESULTS = "no_results"
    PARTIAL = "partial"
    ERROR = "error"


@dataclass
class ToolResult:
    status: ToolResultStatus
    data: dict
    tool_name: str
    query_used: str
    suggestions: List[str] = field(default_factory=list)
    error_message: Optional[str] = None

    def to_claude_response(self) -> str:
        response = {
            "status": self.status.value,
            "data": self.data,
            "tool_used": self.tool_name,
            "query_used": self.query_used,
        }

        if self.status == ToolResultStatus.NO_RESULTS:
            response["suggestions"] = self.suggestions
            response["hint"] = (
                "No results found. Consider: "
                "1) Rephrasing with broader terms, "
                "2) Trying an alternative tool, "
                "3) Asking the customer to clarify."
            )

        elif self.status == ToolResultStatus.ERROR:
            response["error"] = self.error_message
            response["hint"] = (
                "Tool error. Consider: "
                "1) Retrying once, "
                "2) Using a fallback tool, "
                "3) Informing the customer and offering alternatives."
            )

        elif self.status == ToolResultStatus.PARTIAL:
            response["hint"] = (
                "Partial info. Consider: "
                "1) Searching with different terms, "
                "2) Using another tool for missing details, "
                "3) Sharing what you have."
            )

        return json.dumps(response, indent=2)
