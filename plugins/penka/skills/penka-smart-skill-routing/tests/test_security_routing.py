"""Regression cases for security, workflow, and UI routing."""
import importlib.util
import unittest
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "scripts" / "route.py"
spec = importlib.util.spec_from_file_location("penka_router", path)
router = importlib.util.module_from_spec(spec)
spec.loader.exec_module(router)


class RoutingTests(unittest.TestCase):
    def test_domain_specific_requests(self):
        cases = [
            ("بررسی امنیت افزونه وردپرس", "penka-wordpress-security-review"),
            ("بررسی امنیت پرداخت فروشگاه", "penka-ecommerce-security-review"),
            ("prompt injection در MCP", "penka-ai-mcp-security"),
            ("اسکن کلیدهای API", "penka-secrets-exposure-review"),
            ("تست گیت لیکس", "penka-tool-gitleaks"),
            ("n8n webhook", "penka-workflow-automation"),
            ("رفع باگ react", "react-expert"),
            ("شفاف ترکیبی", "penka-design-collection"),
        ]
        for request, expected in cases:
            with self.subTest(request=request):
                self.assertIn(expected, router.explain(request)["selected"])

    def test_generic_store_does_not_select_specific_glass_style(self):
        selected = router.explain("یه فروشگاه بساز")["selected"]
        self.assertNotIn("penka-design-collection", selected)


if __name__ == "__main__":
    unittest.main()
