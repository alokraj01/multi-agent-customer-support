"""Main customer service agent with agentic loop and failure handling."""

import json
from anthropic import AnthropicVertex
from src.state import ConversationState
from src.config import TOOLS, SYSTEM_PROMPT, TOOL_FALLBACK_CHAINS, CLAUDE_MODEL, MAX_TOKENS, MAX_AGENT_ITERATIONS, VERTEX_REGION, VERTEX_PROJECT_ID
from src.tools.account_tools import (
    lookup_customer, get_customer_orders, get_order_details,
    process_return, create_support_ticket
)
from src.tools.knowledge_tools import search_knowledge_base, get_policy_details, get_faq
from src.tools.product_tools import search_products, get_product_details, compare_products, check_availability


TOOL_FUNCTIONS = {
    "lookup_customer": lookup_customer,
    "get_customer_orders": get_customer_orders,
    "get_order_details": get_order_details,
    "process_return": process_return,
    "create_support_ticket": create_support_ticket,
    "search_knowledge_base": search_knowledge_base,
    "get_policy_details": get_policy_details,
    "get_faq": get_faq,
    "search_products": search_products,
    "get_product_details": get_product_details,
    "compare_products": compare_products,
    "check_availability": check_availability,
}


class CustomerServiceAgent:
    def __init__(self):
        self.client = AnthropicVertex(
            region=VERTEX_REGION,
            project_id=VERTEX_PROJECT_ID
        )
        self.state = ConversationState()
        self.messages = []
        self.tool_attempts = {}

    def get_system_prompt(self) -> str:
        return SYSTEM_PROMPT.format(state=self.state.to_context_string())

    def execute_tool(self, tool_name: str, tool_input: dict) -> str:
        """Execute a tool with attempt tracking for retry logic."""
        attempt_key = f"{tool_name}:{json.dumps(tool_input, sort_keys=True)}"
        self.tool_attempts[attempt_key] = self.tool_attempts.get(attempt_key, 0) + 1
        attempt_num = self.tool_attempts[attempt_key]

        if tool_name in TOOL_FUNCTIONS:
            result = TOOL_FUNCTIONS[tool_name](**tool_input)

            # Update conversation state
            result_data = json.loads(result.to_claude_response())
            if result.data:
                self.state.update_from_tool_result(tool_name, result.data)

            # Add attempt metadata
            result_data["attempt_number"] = attempt_num
            result_data["max_retries_reached"] = attempt_num >= 2

            if attempt_num >= 2 and result_data.get("status") == "error":
                result_data["hint"] = "Max retries reached. Try fallback or inform customer."
                result_data["fallback_tools"] = TOOL_FALLBACK_CHAINS.get(tool_name, [])

            return json.dumps(result_data, indent=2)

        return json.dumps({"status": "error", "error": f"Unknown tool: {tool_name}"})

    def process_message(self, user_message: str) -> str:
        """Process a user message through the agentic loop."""
        self.messages.append({"role": "user", "content": user_message})
        self.tool_attempts = {}

        iteration = 0
        while iteration < MAX_AGENT_ITERATIONS:
            iteration += 1

            response = self.client.messages.create(
                model=CLAUDE_MODEL,
                max_tokens=MAX_TOKENS,
                system=self.get_system_prompt(),
                tools=TOOLS,
                messages=self.messages
            )

            if response.stop_reason == "tool_use":
                tool_results = []

                print(f"\n  [Iteration {iteration} — using tools]")
                for block in response.content:
                    if block.type == "tool_use":
                        print(f"  → {block.name}({json.dumps(block.input)})")
                        result = self.execute_tool(block.name, block.input)
                        status = json.loads(result).get("status", "?")
                        print(f"  ← status: {status}")

                        tool_results.append({
                            "type": "tool_result",
                            "tool_use_id": block.id,
                            "content": result
                        })

                self.messages.append({"role": "assistant", "content": response.content})
                self.messages.append({"role": "user", "content": tool_results})
                continue

            else:
                text = "".join(b.text for b in response.content if hasattr(b, "text"))
                self.messages.append({"role": "assistant", "content": response.content})
                print(f"  [Resolved in {iteration} iteration(s)]")
                return text

        return "I'm having some technical difficulties. Let me connect you with a human agent."

    def reset(self):
        self.state = ConversationState()
        self.messages = []
        self.tool_attempts = {}
