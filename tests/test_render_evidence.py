"""Keep retained GFM render evidence bound to literal generated responses."""

from __future__ import annotations

import hashlib
import re
import unittest
from html import unescape
from html.parser import HTMLParser
from pathlib import Path

from scripts import evaluate


ROOT = Path(__file__).resolve().parent.parent


def literal_changes_quotes(markdown: str, source: str, result: str) -> list[str]:
    """Derive display expectations from raw quotations, independently of HTML."""
    quotes = ['"' + unescape(span) + '"'
              for span in re.findall(r'\*\*"(.*?)"\*\*', markdown, re.DOTALL)]
    if quotes[:2] != ['"' + source + '"', '"' + result + '"']:
        raise ValueError("full original/revised quotation pair is missing or altered")
    if any(quote[1:-1] not in source and quote[1:-1] not in result for quote in quotes[2:]):
        raise ValueError("explanation quotation is not a literal source/result span")
    return quotes


class RenderedText(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.strong_depth = 0
        self.pre_depth = 0
        self.bold_spans: list[str] = []
        self.code_blocks: list[str] = []
        self.interpreted_quote_tags: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag == "pre":
            self.pre_depth += 1
            self.code_blocks.append("")
        if tag == "strong" and not self.pre_depth:
            if not self.strong_depth:
                self.bold_spans.append("")
            self.strong_depth += 1
        if self.strong_depth and tag in {"em", "code", "del", "s"}:
            self.interpreted_quote_tags.append(tag)

    def handle_endtag(self, tag: str) -> None:
        if tag == "strong" and not self.pre_depth:
            self.strong_depth -= 1
        if tag == "pre":
            self.pre_depth -= 1

    def handle_data(self, data: str) -> None:
        if self.pre_depth:
            self.code_blocks[-1] += data
        if self.strong_depth:
            self.bold_spans[-1] += data


class RenderEvidenceTests(unittest.TestCase):
    def test_gfm_evidence_matches_bound_responses_and_literal_bold_quotations(self) -> None:
        for proof_name, record_prefix, capture_date in (
            ("review-markdown-render-2026-11-16.json", "review-markdown-sol", "2026-11-16"),
            ("host-behavior-markdown-render-2026-11-16.json", "host-behavior-markdown-sol", "2026-11-16"),
            ("host-facts-markdown-render-2026-11-16.json", "host-facts-markdown-sol", "2026-11-16"),
            ("audit-fixes-markdown-render-2026-11-25.json", "audit-fixes-markdown-sol", "2026-11-25"),
            ("count-routing-markdown-render-2026-11-25.json", "count-routing-markdown-sol", "2026-11-25"),
        ):
            with self.subTest(proof=proof_name):
                self.check_render_evidence(proof_name, record_prefix, capture_date)

    def test_resource_v3_accepted_run_render_evidence(self) -> None:
        self.check_render_evidence(
            "resource-execution-v3-markdown-render-2026-11-25.json",
            "resource-execution-v3-markdown-sol", "2026-11-25", numbers=(2, 3),
        )

    def test_resource_v4_accepted_run_render_evidence(self) -> None:
        self.check_render_evidence(
            "resource-execution-v4-markdown-render-2026-11-25.json",
            "resource-execution-v4-markdown-sol", "2026-11-25",
        )

    def test_proofing_fix_accepted_run_render_evidence(self) -> None:
        self.check_render_evidence(
            "proofing-fix-markdown-render-2026-11-28.json",
            "proofing-fix-markdown-sol", "2026-11-28",
        )

    def test_v1012_accepted_run_render_evidence(self) -> None:
        self.check_render_evidence(
            "v1012-markdown-render-2026-11-28.json",
            "v1012-markdown-sol", "2026-11-28",
        )

    def test_v1015_accepted_run_render_evidence(self) -> None:
        self.check_render_evidence(
            "v1015-markdown-render-2026-11-28.json",
            "v1015-markdown-sol", "2026-11-28",
        )

    def test_v1016_accepted_run_render_evidence(self) -> None:
        self.check_render_evidence(
            "v1016-markdown-render-2026-11-28.json",
            "v1016-markdown-sol", "2026-11-28",
        )

    def test_v1017_accepted_run_render_evidence(self) -> None:
        self.check_render_evidence(
            "v1017-markdown-render-2026-11-28.json",
            "v1017-markdown-sol", "2026-11-28",
        )

    def test_v1018_accepted_run_render_evidence(self) -> None:
        self.check_render_evidence(
            "v1018-markdown-render-2026-11-28.json",
            "v1018-markdown-sol", "2026-11-28",
        )

    def test_v1021_run_render_evidence(self) -> None:
        self.check_render_evidence(
            "v1021-markdown-render-2026-11-28.json",
            "v1021-markdown-sol", "2026-11-28",
        )

    def test_v1022_run_render_evidence(self) -> None:
        self.check_render_evidence(
            "v1022-markdown-render-2026-11-29.json",
            "v1022-markdown-sol", "2026-11-29",
        )

    def test_v1029_run_render_evidence(self) -> None:
        self.check_render_evidence(
            "v1029-markdown-render-2026-11-29.json",
            "v1029-markdown-sol", "2026-11-29", explanation_quotes=True,
        )

    def test_v1030_run_render_evidence(self) -> None:
        self.check_render_evidence(
            "v1030-markdown-render-2026-11-29.json",
            "v1030-markdown-sol", "2026-11-29", explanation_quotes=True,
        )

    def test_v1034_run_render_evidence(self) -> None:
        self.check_render_evidence(
            "v1034-markdown-render-2026-12-23.json",
            "v1034-markdown-sol", "2026-12-23", explanation_quotes=True,
        )

    def test_v1035_run_render_evidence(self) -> None:
        self.check_render_evidence(
            "v1035-markdown-render-2026-12-23.json",
            "v1035-markdown-sol", "2026-12-23", explanation_quotes=True,
        )

    def test_explanation_quote_check_preserves_literal_entities_and_rejects_added_punctuation(self) -> None:
        source, result = "Use &amp; and **draft**.", "Use &amp; and **drafts**."
        pair = ('**"Use &#38;amp&#59; and &#42;&#42;draft&#42;&#42;&#46;"** → '
                '**"Use &#38;amp&#59; and &#42;&#42;drafts&#42;&#42;&#46;"**')
        self.assertEqual(literal_changes_quotes(pair + ' — Replaced **"draft"**.', source, result),
                         ['"' + source + '"', '"' + result + '"', '"draft"'])
        for damaged in (pair + ' — Removed **"draft,"**.',
                        pair + ' — Added **"unrelated"**.',
                        pair.split(" → ", 1)[1]):
            with self.subTest(damaged=damaged), self.assertRaises(ValueError):
                literal_changes_quotes(damaged, source, result)

    def test_native_chrome_clipboard_evidence_preserves_actual_source(self) -> None:
        proof = evaluate.load_json(
            ROOT / "tests/trials/native-markdown-chrome-1.0.15-2026-11-28.json", "native copy evidence")
        self.assertEqual(proof["kind"], "native-markdown-clipboard-observations")
        fixture_path = ROOT / proof["fixture_path"]
        self.assertEqual(hashlib.sha256(fixture_path.read_bytes()).hexdigest(), proof["fixture_sha256"])
        fixtures = {case["id"]: case for case in evaluate.load_json(fixture_path, "native fixtures")["cases"]}
        seen = set()
        for observation in proof["observations"]:
            identity = observation["mode"], observation["case_id"]
            with self.subTest(mode=identity[0], case=identity[1]):
                self.assertNotIn(identity, seen)
                seen.add(identity)
                self.assertTrue(observation["plugin_explicitly_selected"])
                self.assertEqual(observation["source_copy_control"], "Copy message")
                self.assertEqual(observation["result_copy_control"], "Copy code")
                self.assertEqual(observation["outcome"], "passed")
                for field in ("submitted_prompt", "source", "copied_text"):
                    value = observation["source_text" if field == "source" else field]
                    self.assertEqual(evaluate.sha256(value), observation[field + "_sha256"])
                fixture = fixtures[identity[1]]
                copied = observation["copied_text"]
                if "expected_copied_text" in fixture:
                    self.assertEqual(observation["submitted_prompt"], fixture["input"])
                    self.assertEqual(copied, fixture["expected_copied_text"])
                else:
                    source = fixture["input"].split("Source:\n", 1)[1]
                    self.assertEqual(observation["source_text"], source)
                    self.assertEqual(observation["submitted_prompt"].split("Source: ", 1)[1], source)
                    for span in fixture["required_literal_spans"]:
                        self.assertIn(span, copied)
                    self.assertEqual(copied.count("\\"), source.count("\\"))
                    self.assertNotIn("&#", copied)
                before = observation["source_text"].split("\n", 1)[0]
                after = copied.split("\n", 1)[0]
                self.assertIn('"' + before + '"', observation["rendered_bold_spans"])
                self.assertIn('"' + after + '"', observation["rendered_bold_spans"])
        self.assertEqual(seen, {(mode, case_id) for mode in ("chat", "work") for case_id in fixtures})

    def check_render_evidence(self, proof_name: str, record_prefix: str, capture_date: str,
                              *, numbers: tuple[int, ...] = (1, 2, 3),
                              explanation_quotes: bool = False) -> None:
        proof = evaluate.load_json(ROOT / "tests/trials" / proof_name, "render evidence")
        self.assertEqual(proof["kind"], "markdown-render-verification")
        seen: set[tuple[str, str]] = set()
        expected: set[tuple[str, str]] = set()
        records = {}
        snapshots = {}
        for number in numbers:
            relative = f"tests/trials/{record_prefix}-{number}-{capture_date}.json"
            evaluate.validate_record(ROOT / relative)
            records[relative] = evaluate.load_json(ROOT / relative, "bound record")
            snapshots[relative] = evaluate.load_json(ROOT / records[relative]["snapshot_file"], "bound snapshot")
            expected.update((relative, case["id"]) for case in snapshots[relative]["cases"])
        for observation in proof["observations"]:
            identity = observation["source_record"], observation["case_id"]
            with self.subTest(record=identity[0], case=identity[1]):
                self.assertNotIn(identity, seen)
                seen.add(identity)
                self.assertIn(identity, expected)
                record = records[identity[0]]
                snapshot = snapshots[identity[0]]
                case = next(case for case in record["cases"] if case["id"] == identity[1])
                source_case = next(case for case in snapshot["cases"] if case["id"] == identity[1])
                self.assertEqual(observation["response_sha256"], evaluate.sha256(case["response"]))
                html = observation["rendered_html"]
                self.assertEqual(observation["rendered_html_sha256"], hashlib.sha256(html.encode("utf-8")).hexdigest())
                fenced = re.match(r"\A(`{3,})text\n(.*?)\n\1(?:\n|\Z)", case["response"], re.DOTALL)
                self.assertIsNotNone(fenced)
                assert fenced is not None
                result = fenced[2]
                longest = max((len(run) for run in re.findall(r"`+", result)), default=0)
                self.assertGreater(len(fenced[1]), longest)
                source = source_case["input"].split("Source:\n", 1)[1]
                parsed = RenderedText()
                parsed.feed(html)
                parsed.close()
                expected_quotes = ['"' + source + '"', '"' + result + '"']
                if explanation_quotes:
                    expected_quotes = literal_changes_quotes(case["response"][fenced.end():], source, result)
                self.assertEqual(parsed.bold_spans, expected_quotes)
                self.assertEqual(parsed.code_blocks, [result + "\n"])
                self.assertEqual(parsed.interpreted_quote_tags, [])
                self.assertEqual((parsed.strong_depth, parsed.pre_depth), (0, 0))
        self.assertTrue(seen)
        self.assertEqual(seen, expected)


if __name__ == "__main__":
    unittest.main()
