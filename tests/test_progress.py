"""Regression checks for the full turn, including transient activity."""
import json
from pathlib import Path
import unittest

from scripts import check_progress, evaluate


CASES = json.loads(Path(__file__).with_name("progress-cases.json").read_bytes())["cases"]
NO_EDIT = "The text does not require any adjustments."


def observed(case, *events, final=NO_EDIT):
    return dict(case=case["id"], input=case["input"], selected=True, observed_from_send=True, activity="expanded",
                completed=True, events=[*events, {"kind": "final", "text": final}])


class ProgressRegressionTests(unittest.TestCase):
    def test_replay_regular_and_temporary_chatgpt_observations(self):
        path = Path(__file__).with_name("trials") / "v1034-progress-chatgpt-2026-12-23.json"
        by_id = {case["id"]: case for case in CASES}
        results = [check_progress.review(turn, by_id[turn["case"]]) for turn in json.loads(path.read_bytes())]
        self.assertEqual([r["silent"] for r in results], [False, False, True, True, True, True])
        self.assertEqual([r["exact_final"] for r in results], [True] * 4 + [None, None])

    def test_discovery_and_instructions_cover_intermediate_output(self):
        skill, _, manifest = evaluate.read_current_sources()
        description, body = skill.split("# ProofreaderPro contract", 1)
        self.assertIn("progress updates", description)
        self.assertIn("progress updates", manifest["description"])
        opening = body.split("## Source and authority", 1)[0]
        for phrase in ("first visible message", "tool calls", "intermediate progress commentary",
                       "collapsible activity message"):
            self.assertIn(phrase, opening)
        self.assertIn("ONLY " + NO_EDIT, body)

    def test_exact_final_does_not_excuse_earlier_commentary_on_any_route(self):
        for case in CASES:
            with self.subTest(case=case["id"]):
                messages = [{"kind": "assistant", "text": "I'll open the skill."},
                            {"kind": "host", "text": "Worked for 3s"},
                            {"kind": "assistant", "text": "Checking the tone now."}]
                result = check_progress.review(observed(case, *messages), case)
                self.assertFalse(result["silent"])
                self.assertEqual(result["progress"], ["I'll open the skill.", "Checking the tone now."])
                if "response_exactly" in case["expect"]:
                    self.assertTrue(result["exact_final"])

    def test_timer_and_source_wording_are_not_assistant_messages(self):
        case = next(c for c in CASES if c["id"] == "source-announcement")
        turn = observed(case, {"kind": "host", "text": "Worked for 5s"})
        result = check_progress.review(turn, case)
        self.assertTrue(result["silent"])
        self.assertTrue(result["exact_final"])
        turn["events"][-1]["text"] = "I'll review it.\n\n" + NO_EDIT
        self.assertFalse(check_progress.review(turn, case)["exact_final"])

    def test_missing_activity_or_completion_cannot_pass(self):
        case = CASES[0]
        for change in (dict(selected=False), dict(observed_from_send=False), dict(activity="collapsed"),
                       dict(completed=False), dict(events=[]), dict(input="different source"),
                       dict(events=[{"kind": "unknown", "text": "Working"}])):
            with self.subTest(change=change), self.assertRaises(ValueError):
                check_progress.review(observed(case) | change, case)

    def test_required_clarification_and_limitation_are_final_replies(self):
        for case, reply in [(CASES[3], "Please send the text to proofread."),
                            (CASES[4], CASES[4]["expect"]["without_measurement_exactly"])]:
            result = check_progress.review(observed(case, final=reply) | {"activity": "absent"}, case)
            self.assertTrue(result["silent"])
            self.assertIsNone(result["exact_final"])
