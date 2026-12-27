import unittest
from pathlib import Path
from route import route, explain, RULES
class Tests(unittest.TestCase):
    def test_matrix(self):
        for task, expected in [
            ("طراحی فارسی", "penka-persian-rtl-advanced"),("Arabic RTL form", "penka-persian-rtl-advanced"),("رابط دو زبانه", "penka-persian-rtl-advanced"),("راست‌چین", "penka-persian-rtl-advanced"),("رفع باگ وردپرس", "wordpress-pro"),
            ("React UI", "react-expert"),("Node API", "penka-backend"),("امنیت Keycloak", "penka-authentication-engineering"),
            ("بررسی ظاهر", "penka-design-critique"),("چت ریل تایم", "penka-chat-engineering"),("PostgreSQL migration", "penka-migration-validation"),
            ("دسترس‌پذیری", "penka-accessibility"),("لیکوید گلس", "penka-liquid-glass-advanced"),("افزونه مرورگر", "penka-browser-extensions"),
            ("تست فروشگاه", "penka-ecommerce"),("جذب متقاضی", "penka-hr-ats"),("بانک دانش", "rag-architect"),
            ("رفع کندی انتشار", "penka-performance")
        ]:
            with self.subTest(task=task): self.assertIn(expected,route(task))
    def test_stack_references(self):
        for task, expected in [("PHP Laravel", "laravel-specialist"), ("NestJS websocket", "nestjs-expert"), ("React RTL", "penka-persian-rtl-advanced"), ("Postgres RLS", "supabase-postgres-best-practices"), ("FastAPI Python", "fastapi-expert"), ("Playwright E2E", "playwright-expert"), ("RAG knowledge base", "rag-architect"), ("ساخت MCP server", "mcp-developer"), ("لگ انیمیشن", "animation-performance"), ("minimal patch", "ponytail"), ("مدل دامنه", "domain-modeling")]:
            with self.subTest(task=task): self.assertIn(expected,route(task))
    def test_risk_deferred(self):
        x=explain("wordpress rtl security bug ui database"); self.assertIn("penka-security",x["selected"]); self.assertIn("penka-database",x["deferred"]); self.assertEqual(len(x["selected"]),4)
    def test_default(self): self.assertEqual(route("other"),["penka-engineering"])
    def test_names(self):
        root=Path(__file__).resolve().parents[2]
        for s,_,_ in RULES: self.assertTrue((root/s/"SKILL.md").is_file(),s)
    def test_coverage(self):
        x=explain("Next.js React frontend RTL security")
        self.assertIn("nextjs-developer",x["selected"])
        self.assertIn("penka-persian-rtl-advanced",x["selected"])
        self.assertIn("penka-security",x["selected"])
        self.assertNotIn("react-expert",x["selected"])
        self.assertTrue(any(c["skill"]=="react-expert" for c in x["covered"]))
    def test_project_constraints(self):
        x=explain("WordPress PHP admin plugin")
        self.assertIn("penka-wordpress-engineering",x["followup"])
        self.assertNotIn("php-pro",x["selected"])
    def test_risk_not_hidden(self):
        x=explain("security authentication bug accessibility migration",1)
        self.assertIn("penka-authentication-engineering",x["deferred_risks"])
        self.assertIn("penka-accessibility",x["deferred_risks"])
        self.assertIn("penka-migration-validation",x["deferred_risks"])
    def test_limit(self):
        with self.assertRaises(ValueError): explain("release",0)
if __name__=="__main__": unittest.main()
