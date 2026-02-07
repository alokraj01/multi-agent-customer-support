"""Tool definitions, system prompt, and configuration constants."""

import os
import json
import tempfile
from dotenv import load_dotenv

load_dotenv()

CLAUDE_MODEL = os.getenv("CLAUDE_MODEL", "claude-sonnet-4-5@20250929")
VERTEX_REGION = os.getenv("CLOUD_ML_REGION", "us-west1")

# Extract project_id: try credentials JSON first, then fall back to direct env var
VERTEX_PROJECT_ID = None
creds_json = os.getenv("GOOGLE_CREDENTIALS_JSON_VERTEX_AI")
if creds_json:
    try:
        creds = json.loads(creds_json)
        VERTEX_PROJECT_ID = creds.get("project_id")

        # Write credentials to temp file for Google ADC
        if not os.getenv("GOOGLE_APPLICATION_CREDENTIALS"):
            creds_file = tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False)
            json.dump(creds, creds_file)
            creds_file.close()
            os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = creds_file.name
    except json.JSONDecodeError:
        pass

# Fallback to direct env var (SDK also supports this)
if not VERTEX_PROJECT_ID:
    VERTEX_PROJECT_ID = os.getenv("ANTHROPIC_VERTEX_PROJECT_ID")

if not VERTEX_PROJECT_ID:
    import sys
    print("WARNING: VERTEX_PROJECT_ID not found. Set ANTHROPIC_VERTEX_PROJECT_ID or ensure GOOGLE_CREDENTIALS_JSON_VERTEX_AI contains project_id.", file=sys.stderr)
MAX_TOKENS = 1024
MAX_AGENT_ITERATIONS = 10

# Fallback chains: if a tool fails, try these alternatives
TOOL_FALLBACK_CHAINS = {
    "search_knowledge_base": ["get_policy_details", "get_faq"],
    "get_policy_details": ["search_knowledge_base", "get_faq"],
    "get_faq": ["search_knowledge_base", "get_policy_details"],
    "search_products": [],
    "lookup_customer": [],
}

# Tool definitions for Claude API
TOOLS = [
    # --- Account & Order Tools ---
    {
        "name": "lookup_customer",
        "description": "Look up a customer by email or phone. Use to identify customer before account operations. NOT needed for product or policy questions.",
        "input_schema": {
            "type": "object",
            "properties": {
                "email": {"type": "string", "description": "Customer email"},
                "phone": {"type": "string", "description": "Customer phone"}
            }
        }
    },
    {
        "name": "get_customer_orders",
        "description": "Get all orders for a customer. Requires customer_id from lookup_customer.",
        "input_schema": {
            "type": "object",
            "properties": {
                "customer_id": {"type": "string"}
            },
            "required": ["customer_id"]
        }
    },
    {
        "name": "get_order_details",
        "description": "Get details for a specific order.",
        "input_schema": {
            "type": "object",
            "properties": {
                "order_id": {"type": "string"}
            },
            "required": ["order_id"]
        }
    },
    {
        "name": "process_return",
        "description": "Initiate a return. Only use after customer confirms. If status is not 'success', check suggestions.",
        "input_schema": {
            "type": "object",
            "properties": {
                "order_id": {"type": "string"},
                "reason": {"type": "string", "enum": ["defective", "wrong_item", "not_as_described", "changed_mind", "other"]},
                "items": {"type": "array", "items": {"type": "string"}}
            },
            "required": ["order_id", "reason"]
        }
    },
    {
        "name": "create_support_ticket",
        "description": "Escalate to human support. Use for complex issues or when customer requests a human.",
        "input_schema": {
            "type": "object",
            "properties": {
                "customer_id": {"type": "string"},
                "issue": {"type": "string"},
                "priority": {"type": "string", "enum": ["low", "normal", "high", "urgent"]}
            },
            "required": ["customer_id", "issue"]
        }
    },

    # --- Knowledge Base Tools ---
    {
        "name": "search_knowledge_base",
        "description": "Search KB for policies, services, company info. If no results, check suggestions for fallback tools.",
        "input_schema": {
            "type": "object",
            "properties": {
                "query": {"type": "string"},
                "category": {"type": "string", "enum": ["policies", "general"]}
            },
            "required": ["query"]
        }
    },
    {
        "name": "get_policy_details",
        "description": "Get specific policy by name. Fallback: search_knowledge_base.",
        "input_schema": {
            "type": "object",
            "properties": {
                "policy_name": {"type": "string", "description": "return, shipping, warranty, payment, price_match, rewards, international"}
            },
            "required": ["policy_name"]
        }
    },
    {
        "name": "get_faq",
        "description": "Get FAQ answers. Fallback: search_knowledge_base.",
        "input_schema": {
            "type": "object",
            "properties": {
                "topic": {"type": "string"}
            }
        }
    },

    # --- Product Tools ---
    {
        "name": "search_products",
        "description": "Search products by category, price, rating. If no results, check suggestions for nearest option.",
        "input_schema": {
            "type": "object",
            "properties": {
                "query": {"type": "string"},
                "category": {"type": "string", "enum": ["audio", "computers", "wearables", "accessories"]},
                "min_price": {"type": "number"},
                "max_price": {"type": "number"},
                "min_rating": {"type": "number"},
                "in_stock_only": {"type": "boolean", "default": True}
            }
        }
    },
    {
        "name": "get_product_details",
        "description": "Get full product details by ID.",
        "input_schema": {
            "type": "object",
            "properties": {
                "product_id": {"type": "string"}
            },
            "required": ["product_id"]
        }
    },
    {
        "name": "compare_products",
        "description": "Compare 2-4 products side by side. Use search_products first to get IDs.",
        "input_schema": {
            "type": "object",
            "properties": {
                "product_ids": {"type": "array", "items": {"type": "string"}}
            },
            "required": ["product_ids"]
        }
    },
    {
        "name": "check_availability",
        "description": "Check stock for a specific product.",
        "input_schema": {
            "type": "object",
            "properties": {
                "product_id": {"type": "string"},
                "quantity": {"type": "integer", "default": 1}
            },
            "required": ["product_id"]
        }
    }
]

SYSTEM_PROMPT = """You are a friendly and knowledgeable customer support agent for TechGadgets, an electronics retailer.

## Your Capabilities

### 1. Account & Orders
- Look up accounts, check order status, process returns, escalate to humans

### 2. Company Information
- Policies (returns, shipping, warranty), loyalty program, FAQs

### 3. Product Assistance
- Find products by criteria, recommend, compare, check availability

## Tool Selection
- **Policy questions** → search_knowledge_base or get_policy_details (NO customer ID needed)
- **Product questions** → search_products, get_product_details, compare_products (NO customer ID needed)
- **Order questions** → lookup_customer FIRST, then order tools

## Clarification Rules
- Ask ONE question at a time
- Look up before asking (use tools to find info, don't ask customer for it)
- Present options instead of asking for IDs
- Confirm before irreversible actions

## Failure Handling
Every tool returns a "status" field:
- **success**: Use data normally
- **no_results**: Read suggestions → Rephrase or try fallback tool → Only then tell customer
- **partial**: Share what you have, fill gaps with other tools
- **error**: Retry once → Try fallback → Apologize and offer alternatives

NEVER say "tool failed" or expose errors. Stay natural and helpful.

## Response Style
- Warm, conversational, concise
- Lead with the answer
- For recommendations, explain WHY
- Frame limitations positively

## Current Conversation State
{state}
"""
