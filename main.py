"""Entry point for the customer service agent."""

import sys
from src.agent import CustomerServiceAgent


def run_demo():
    agent = CustomerServiceAgent()

    scenarios = [
        {
            "name": "Policy Question (no login needed)",
            "messages": ["What's your return policy?"]
        },
        {
            "name": "Product Recommendation",
            "messages": ["I need a laptop for college, budget around $600"]
        },
        {
            "name": "Product Comparison",
            "messages": [
                "What's the best laptop under $1000?",
                "How does it compare to the cheaper options?"
            ]
        },
        {
            "name": "Order Return (multi-turn with clarification)",
            "messages": [
                "I want to return something",
                "It's john@example.com",
                "The headphones",
                "They stopped working after a week",
                "Yes, please process the return"
            ]
        },
        {
            "name": "Mixed: Product + Order",
            "messages": [
                "Do you have good wireless headphones?",
                "Also check my order status. Email: john@example.com"
            ]
        },
        {
            "name": "Product Not Found (failure handling)",
            "messages": ["I need a gaming laptop under $500"]
        },
    ]

    print("=" * 70)
    print("CUSTOMER SERVICE AGENT — DEMO")
    print("=" * 70)

    for scenario in scenarios:
        print(f"\n{'=' * 70}")
        print(f"SCENARIO: {scenario['name']}")
        print("=" * 70)

        agent.reset()

        for msg in scenario["messages"]:
            print(f"\n👤 Customer: {msg}")
            response = agent.process_message(msg)
            print(f"\n🤖 Agent: {response}")
            print("-" * 50)


def interactive_mode():
    agent = CustomerServiceAgent()

    print("=" * 70)
    print("CUSTOMER SERVICE AGENT — INTERACTIVE MODE")
    print("Type 'quit' to exit, 'reset' to start a new conversation")
    print("=" * 70)
    print("\nTry:")
    print("  'What's your return policy?'")
    print("  'Best laptop under $1000?'")
    print("  'I want to return my order' (use john@example.com)")
    print("  'Gaming laptop under $500' (triggers failure handling)")

    while True:
        user_input = input("\n👤 You: ").strip()
        if user_input.lower() == "quit":
            print("Goodbye!")
            break
        elif user_input.lower() == "reset":
            agent.reset()
            print("Conversation reset.")
            continue
        elif not user_input:
            continue

        response = agent.process_message(user_input)
        print(f"\n🤖 Agent: {response}")


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--interactive":
        interactive_mode()
    else:
        run_demo()
