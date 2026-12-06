import unittest
from recommender import _local_recommendation

class RecommendationTests(unittest.TestCase):
    def test_offline_fallback_mentions_budget_and_category(self):
        result = _local_recommendation(5000, "Electronics", "Laptop for study")
        self.assertIn("₹5,000", result["recommendation"])
        self.assertIn("Electronics", result["recommendation"])
        self.assertEqual(result["source"], "Built-in offline recommendation")

if __name__ == "__main__":
    unittest.main()
