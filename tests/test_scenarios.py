"""
Integration tests for common customer scenarios.
Run with: pytest tests/test_scenarios.py -v
"""

import pytest
from src.agent import CustomerServiceAgent


class TestPolicyQuestions:
    def setup_method(self):
        self.agent = CustomerServiceAgent()

    def test_return_policy_question(self):
        response = self.agent.process_message("What's your return policy?")
        assert "30" in response or "return" in response.lower()

    def test_shipping_question(self):
        response = self.agent.process_message("How long does shipping take?")
        assert "day" in response.lower()


class TestProductSearch:
    def setup_method(self):
        self.agent = CustomerServiceAgent()

    def test_product_with_budget(self):
        response = self.agent.process_message("Best laptop under $1000?")
        assert "laptop" in response.lower() or "book" in response.lower()

    def test_product_no_results(self):
        response = self.agent.process_message("Gaming laptop under $500")
        # Should suggest nearest option, not just say "not found"
        assert "$" in response


class TestClarificationFlow:
    def setup_method(self):
        self.agent = CustomerServiceAgent()

    def test_return_asks_for_email(self):
        response = self.agent.process_message("I want to return something")
        assert "email" in response.lower() or "account" in response.lower()

    def test_return_full_flow(self):
        self.agent.process_message("I want to return something")
        self.agent.process_message("john@example.com")
        response = self.agent.process_message("The headphones")
        # Should ask for reason or show order details
        assert "headphone" in response.lower() or "reason" in response.lower()
