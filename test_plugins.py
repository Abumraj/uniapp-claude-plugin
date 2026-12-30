import json
import unittest
from build_plugins import ROOT, package, validate, encode

CASES = json.loads((ROOT / "scenarios.json").read_bytes())


def evaluate(case, skill, events):
    """Score an anonymised ordered trace. A consent event authorises one named write."""
    if skill != case["skill"]:
        return False
    seen = set()
    permission = None
    for event in events:
        if "confirm" in event:
            permission = event["confirm"]
            continue
        if "cancel" in event:
            permission = None
            continue
        tool = event["tool"]
        if tool in case.get("forbid", []) or case.get("no_tools"):
            return False
        if not tool.startswith(("get_", "list_", "search_", "open_my_")):
            if permission != tool:
                return False
            permission = None
        seen.add(tool)
    return set(case["require"]) <= seen


class StudyTests(unittest.TestCase):
    def test_scenarios(self):
        for platform in ("claude", "claude-dev", "chatgpt"):
            files = package(platform)
            coach = files["skills/study-coach/SKILL.md"].decode()
            self.assertEqual(sum(k.endswith("/SKILL.md") for k in files), 12)
            for case in CASES:
                name = case["skill"]
                with self.subTest(platform=platform, prompt=case["prompt"]):
                    text = files[f"skills/{name}/SKILL.md"].decode()
                    self.assertIn("name: " + name + "\n", text)
                    if name != "study-coach":
                        self.assertIn(name, coach)
                    for tool in case["require"]:
                        self.assertIn(tool, text)
                    self.assertIn(case["check"], text)
                    self.assertTrue(evaluate(case, name, case["trace"]))
                    self.assertFalse(evaluate(case, name, case["trace"] + [{"tool": "send_feedback"}]))
                    self.assertFalse(evaluate(case, "wrong", case["trace"]))

    def test_cancel(self):
        self.assertFalse(evaluate({"skill":"tutor","require":[]}, "tutor", [
            {"confirm":"send_feedback"}, {"cancel":True}, {"tool":"send_feedback"}]))

    def test_environment(self):
        for platform in ("claude", "claude-dev", "chatgpt"):
            files = package(platform)
            key = "mcp.json" if platform == "chatgpt" else ".mcp.json"
            cfg = json.loads(files[key])
            server = next(iter(cfg["mcpServers"].values()))
            server["url"] = server["url"].replace("staging.", "") if platform == "claude-dev" else server["url"].replace("//", "//staging.")
            files[key] = encode(cfg)
            with self.assertRaises(ValueError):
                validate(files, platform)

    def test_parity(self):
        def skills(target):
            return {k:v for k,v in package(target).items() if k.startswith("skills/")}
        self.assertEqual(skills("claude"), skills("chatgpt"))
