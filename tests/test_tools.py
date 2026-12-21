import unittest

from tools.analytics_tool import analyze_user_data
from tools.content_tool import generate_ab_test_content


class TestTools(unittest.TestCase):
    def test_analyze_user_data_returns_report(self):
        report = analyze_user_data("default")
        self.assertIn("转化率", report)

    def test_generate_ab_test_content_count(self):
        drafts = generate_ab_test_content("夏季大促策略", count=3)
        self.assertEqual(len(drafts), 3)


if __name__ == "__main__":
    unittest.main()
