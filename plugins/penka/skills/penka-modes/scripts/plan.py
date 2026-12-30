#!/usr/bin/env python3
"""Suggest mode-specific starting skills without activating them."""
import argparse
import importlib.util
import json
from pathlib import Path

PROFILES = {
    "quick": {"limit": 2, "followup": ["focused regression"]},
    "balanced": {"limit": 3, "followup": ["focused regression", "adjacent behavior"]},
    "deep": {"limit": 5, "followup": ["architecture", "failure paths", "integration checks"]},
    "design": {"limit": 3, "followup": ["responsive layout", "accessibility", "visual comparison"]},
    "security": {"limit": 3, "followup": ["trust boundaries", "negative authorization tests", "evidence"]},
}
def plan(task, mode, router_path, project=None, budget=None):
    if mode=='auto':
        import re
        mode=next((m for m,pattern in [
          ('security',r'security|\bauth(?:orization|entication)?\b|permission|امنیت|کنترل دسترسی|ورود|رمزنگاری'),
          ('deep','migrat|architect|refactor|database|دیتابیس|معماری|مهاجرت'),
          ('design','design|layout|css|تراز|هم.پوشانی|واکنش.گرا|align|محاذاة|متجاوب|выравнив|адаптивн|响应式|对齐|طراحی|ظاهر|ریسپانسیو|دارک مود|responsive|dark mode'),
          ('quick','typo|quick|غلط املایی|سریع')] if re.search(pattern,task,re.I)),'balanced')
    spec = importlib.util.spec_from_file_location("penka_router", router_path)
    router = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(router)
    priority={"design":"penka-design-critique","security":"penka-security"}.get(mode)
    if mode=="design" and "penka-responsive-inspector" in router.route(task):
        priority="penka-responsive-inspector"
    routing=router.explain(task,project=project,limit=PROFILES[mode]["limit"],priority=priority,budget=budget)
    root = router_path.parents[2]
    routing["guide_bytes"] = sum((root/s/"SKILL.md").stat().st_size for s in routing["selected"] if (root/s/"SKILL.md").exists())
    if budget is not None:
        routing["over_budget_bytes"]=max(0,routing["guide_bytes"]-budget)
    return {"mode": mode, "routing": routing, "recommended_checks": PROFILES[mode]["followup"],
            "note": "Suggestions do not activate skills or establish test results."}

if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("task")
    p.add_argument("--mode", choices=[*PROFILES,"auto"], default="auto")
    p.add_argument("--project")
    p.add_argument("--bytes",type=int)
    a = p.parse_args()
    path = Path(__file__).resolve().parents[2] / "penka-smart-skill-routing/scripts/route.py"
    print(json.dumps(plan(a.task, a.mode, path, a.project, a.bytes), ensure_ascii=False, indent=2))
