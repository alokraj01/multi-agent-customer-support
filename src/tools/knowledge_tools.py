"""Knowledge base search, policy lookup, and FAQ tools."""

from src.tool_result import ToolResult, ToolResultStatus
from src.data.knowledge_base import KNOWLEDGE_BASE, FAQS


def search_knowledge_base(query: str, category: str = None) -> ToolResult:
    try:
        query_lower = query.lower()
        results = []

        for kb_id, article in KNOWLEDGE_BASE.items():
            if category and article.get("category") != category:
                continue
            score = sum(1 for kw in article["keywords"] if kw in query_lower)
            if any(w in article["title"].lower() for w in query_lower.split()):
                score += 0.5
            if score > 0:
                results.append({
                    "title": article["title"],
                    "content": article["content"],
                    "relevance_score": score
                })

        results.sort(key=lambda x: x["relevance_score"], reverse=True)

        if not results:
            all_kw = set()
            for a in KNOWLEDGE_BASE.values():
                all_kw.update(a["keywords"])
            return ToolResult(
                status=ToolResultStatus.NO_RESULTS,
                data={"results": []},
                tool_name="search_knowledge_base",
                query_used=query,
                suggestions=[
                    "Try broader terms",
                    "Try get_policy_details for specific policies",
                    "Try get_faq for common questions",
                    f"Available topics: {', '.join(list(all_kw)[:10])}"
                ]
            )

        if results[0]["relevance_score"] < 1:
            return ToolResult(
                status=ToolResultStatus.PARTIAL,
                data={"results": results[:3]},
                tool_name="search_knowledge_base",
                query_used=query,
                suggestions=["Low relevance — consider rephrasing"]
            )

        return ToolResult(
            status=ToolResultStatus.SUCCESS,
            data={"results": results[:3]},
            tool_name="search_knowledge_base",
            query_used=query
        )
    except Exception as e:
        return ToolResult(
            status=ToolResultStatus.ERROR,
            data={},
            tool_name="search_knowledge_base",
            query_used=query,
            error_message=str(e),
            suggestions=["Try get_policy_details or get_faq"]
        )


def get_policy_details(policy_name: str) -> ToolResult:
    try:
        policy_map = {
            "return": "return_policy", "returns": "return_policy",
            "shipping": "shipping_policy", "delivery": "shipping_policy",
            "warranty": "warranty_info",
            "payment": "payment_methods",
            "price_match": "price_match", "price match": "price_match",
            "rewards": "loyalty_program", "loyalty": "loyalty_program",
            "international": "international_orders",
        }
        key = policy_map.get(policy_name.lower())
        if key and key in KNOWLEDGE_BASE:
            article = KNOWLEDGE_BASE[key]
            return ToolResult(
                status=ToolResultStatus.SUCCESS,
                data={"title": article["title"], "content": article["content"]},
                tool_name="get_policy_details",
                query_used=policy_name
            )
        return ToolResult(
            status=ToolResultStatus.NO_RESULTS,
            data={},
            tool_name="get_policy_details",
            query_used=policy_name,
            suggestions=[
                f"Available: {', '.join(set(policy_map.keys()))}",
                "Try search_knowledge_base for broader search"
            ]
        )
    except Exception as e:
        return ToolResult(
            status=ToolResultStatus.ERROR,
            data={},
            tool_name="get_policy_details",
            query_used=policy_name,
            error_message=str(e)
        )


def get_faq(topic: str = None) -> ToolResult:
    try:
        topic_lower = topic.lower() if topic else ""
        results = []
        for faq_id, faq in FAQS.items():
            if not topic or topic_lower in faq["question"].lower() or topic_lower in faq_id:
                results.append(faq)
        if not results:
            return ToolResult(
                status=ToolResultStatus.NO_RESULTS,
                data={"faqs": []},
                tool_name="get_faq",
                query_used=topic or "all",
                suggestions=[
                    "No FAQ found",
                    "Try search_knowledge_base",
                    f"FAQ topics: {', '.join(FAQS.keys())}"
                ]
            )
        return ToolResult(
            status=ToolResultStatus.SUCCESS,
            data={"faqs": results},
            tool_name="get_faq",
            query_used=topic or "all"
        )
    except Exception as e:
        return ToolResult(
            status=ToolResultStatus.ERROR,
            data={},
            tool_name="get_faq",
            query_used=topic or "all",
            error_message=str(e)
        )
