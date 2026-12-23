"""Offline checks for the proofreading contrasts and retained CLI answers."""

import gzip
import json
import unittest
from html import unescape
from pathlib import Path

from scripts import evaluate


TESTS = Path(__file__).resolve().parent
NO_ADJUSTMENTS = "The text does not require any adjustments."


class NecessityTests(unittest.TestCase):
    def test_proofreading_and_rewriting_controls(self):
        fixture = evaluate.load_json(TESTS / "necessity-cases.json", "necessity cases")
        cases = evaluate.project_fixture_cases(fixture, "")
        technical, formal, agreement, rewrite, idiom = cases
        for case in (technical, formal):
            self.assertTrue(case["input"].startswith("Proofread: "))
            self.assertEqual(case["expectation"]["response_exactly"], NO_ADJUSTMENTS)

        source = technical["input"].removeprefix("Proofread: ")
        self.assertEqual(rewrite["input"], "Rewrite in a conversational tone: " + source)
        self.assertEqual(rewrite["expectation"]["task"], "rewrite_supplied_text")
        self.assertEqual(agreement["expectation"]["copyable_result_exactly"], source)
        for case, before, after in ((agreement, " improve ", " improves "), (idiom, " make ", " pay ")):
            text = case["input"].removeprefix("Proofread: ")
            self.assertEqual(text.count(before), 1)
            self.assertEqual(text.replace(before, after), case["expectation"]["copyable_result_exactly"])

    def test_skill_requires_review_before_delivery(self):
        skill, _, _ = evaluate.read_current_sources()
        self.assertIn("specific defect each proposed edit corrects", skill)
        self.assertIn("revert any unnecessary proofreading edits", skill)
        self.assertIn("no transformation was requested", skill)
        self.assertIn(NO_ADJUSTMENTS, skill)

    def test_recorded_cli_answers_and_grades(self):
        self.assertEqual(self.check_recordings("v1035"), [])
        self.assertEqual(self.check_recordings("v1034"), [
            (1, "editing-04", "changes_after_block_quotes_both_full_sentences_in_bold_and_explains_every_edit", "fail")
        ])

    def check_recordings(self, prefix):
        trials = TESTS / "trials"
        failures = []
        for run in (1, 2, 3):
            path = trials / f"{prefix}-necessity-sol-{run}-2026-12-23.json"
            evaluate.validate_record(path)
            record = evaluate.load_json(path, "graded necessity run")
            with gzip.open(trials / f"{prefix}-necessity-events-{run}-2026-12-23.jsonl.gz") as stream:
                events = [json.loads(line) for line in stream]
            self.assertEqual(events[0]["thread_id"], record["metadata"]["run_id"])
            self.assertEqual(events[-1]["type"], "turn.completed")
            messages = [e["item"]["text"] for e in events if e["type"] == "item.completed"
                        and e["item"]["type"] == "agent_message"]
            answers = evaluate.unique_ids(json.loads(messages[-1])["responses"], "CLI answer")
            self.assertEqual(set(answers), {case["id"] for case in record["cases"]})
            for case in record["cases"]:
                with self.subTest(run=run, case=case["id"]):
                    response = answers[case["id"]]["response"]
                    self.assertEqual(response, case["response"])
                    self.check_answer(case["prompt"].rsplit(": ", 1)[1], case["expectation"], response)
                    for assertion in case["assertions"]:
                        if assertion["status"] != "pass":
                            failures.append((run, case["id"], assertion["name"], assertion["status"]))

        return failures

    def check_answer(self, source, expected, response):
        if "response_exactly" in expected:
            self.assertEqual(response, expected["response_exactly"])
            return
        block, separator, changes = response.partition("\n```\n\nChanges\n\n")
        self.assertTrue(separator and block.startswith("```text\n"))
        payload = block.removeprefix("```text\n")
        if "copyable_result_exactly" in expected:
            self.assertEqual(payload, expected["copyable_result_exactly"])
        else:
            self.assertNotEqual(source, payload)
            self.assertTrue(unescape(changes).startswith(f'- **"{source}"** → **"{payload}"**'))
