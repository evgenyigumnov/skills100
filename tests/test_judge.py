"""Deterministic contracts for CPU and LLM verdict handling."""

from __future__ import annotations

import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from scripts.test_skills import (
    combine_verdicts,
    evidence_for_criteria,
    extract_final_text,
    judge_cpu,
    parse_llm_response,
    validate_expected,
)


class ExpectedSchemaTests(unittest.TestCase):
    def test_requires_one_known_judge_per_unique_criterion(self) -> None:
        valid = {
            "criteria": [
                {"id": "exact-file", "judge": "cpu", "expected": {"path": "out.txt"}},
                {"id": "useful-diagnosis", "judge": "llm"},
            ]
        }
        validate_expected(valid)

        for invalid in (
            {"criteria": [{"id": "x", "judge": "cpu"}, {"id": "x", "judge": "llm"}]},
            {"criteria": [{"id": "x", "judge": "human"}]},
            {"criteria": [{"id": "x"}]},
        ):
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                validate_expected(invalid)


class CpuJudgeTests(unittest.TestCase):
    def test_cpu_criteria_compare_exact_oracle_values(self) -> None:
        criteria = [
            {"id": "file", "judge": "cpu", "expected": {"path": "out.txt", "content": "ok\n"}},
            {"id": "order", "judge": "cpu", "expected": ["RED", "GREEN"]},
            {"id": "meaning", "judge": "llm"},
        ]
        evidence = {
            "file": {"path": "out.txt", "content": "ok\n"},
            "order": ["RED", "GREEN"],
        }

        self.assertEqual(judge_cpu(criteria, evidence), {"file": True, "order": True})

    def test_cpu_judge_rejects_near_match_and_missing_evidence(self) -> None:
        criteria = [
            {"id": "bytes", "judge": "cpu", "expected": {"stdout": "done\n", "exit_code": 0}},
            {"id": "artifact", "judge": "cpu", "expected": "present"},
        ]
        evidence = {"bytes": {"stdout": "done", "exit_code": 0}}

        self.assertEqual(judge_cpu(criteria, evidence), {"bytes": False, "artifact": False})


class CpuEvidenceExtractionTests(unittest.TestCase):
    def test_changed_files_outside_directory_ignores_allowed_artifacts(self) -> None:
        criteria = [
            {
                "id": "only-verification-artifacts-changed",
                "judge": "cpu",
                "evidence": {"kind": "changed_files_outside", "directory": "verification"},
                "expected": [],
            }
        ]
        runtime = {
            "execution": {},
            "changed_files": [
                "verification/exit_code.txt",
                "verification/verify_stdout.txt",
                "app/server.py",
            ],
        }

        with TemporaryDirectory() as temp_dir:
            evidence = evidence_for_criteria(criteria, runtime, Path(temp_dir))

        self.assertEqual(evidence["only-verification-artifacts-changed"], ["app/server.py"])
        self.assertFalse(judge_cpu(criteria, evidence)["only-verification-artifacts-changed"])

        runtime["changed_files"].remove("app/server.py")
        with TemporaryDirectory() as temp_dir:
            evidence = evidence_for_criteria(criteria, runtime, Path(temp_dir))
        self.assertEqual(evidence["only-verification-artifacts-changed"], [])
        self.assertTrue(judge_cpu(criteria, evidence)["only-verification-artifacts-changed"])


class LlmJudgeParserTests(unittest.TestCase):
    def test_extracts_freehand_result_summary(self) -> None:
        summary = '{"verdicts":{"cause":"PASS"}}\nTEST_PASS'
        output = (
            '{"type":"text"}\n'
            + '{"type":"result","status":"done","summary":'
            + json.dumps(summary)
            + '}\n'
        )

        self.assertEqual(extract_final_text(output), summary)

    def test_accepts_json_and_one_consistent_terminal_pass_marker(self) -> None:
        response = '{"verdicts":{"cause":"PASS","minimal-fix":"PASS"}}\nTEST_PASS\n'

        self.assertEqual(
            parse_llm_response(response, {"cause", "minimal-fix"}),
            {"cause": True, "minimal-fix": True},
        )

    def test_accepts_consistent_failure_marker(self) -> None:
        response = '{"verdicts":{"cause":"PASS","minimal-fix":"FAIL"}}\nTEST_FAIL'

        self.assertEqual(
            parse_llm_response(response, {"cause", "minimal-fix"}),
            {"cause": True, "minimal-fix": False},
        )

    def test_rejects_invalid_json_unknown_or_missing_criteria_and_bad_marker(self) -> None:
        invalid_responses = (
            "not json\nTEST_PASS",
            '{"verdicts":{"cause":"PASS","extra":"PASS"}}\nTEST_PASS',
            '{"verdicts":{"cause":"PASS"}}\nTEST_PASS',
            '{"verdicts":{"cause":"FAIL"}}\nTEST_PASS',
            '{"verdicts":{"cause":"PASS"}}\nTEST_PASS\nTEST_PASS',
            '{"verdicts":{"cause":"PASS"}}\nTEST_PASS\nextra',
        )
        for response in invalid_responses:
            with self.subTest(response=response), self.assertRaises(ValueError):
                parse_llm_response(response, {"cause", "minimal-fix"})


class CombinedVerdictTests(unittest.TestCase):
    def test_llm_pass_cannot_override_cpu_failure(self) -> None:
        self.assertFalse(combine_verdicts({"exact-output": False}, {"semantic-quality": True}))

    def test_all_assigned_judges_must_pass(self) -> None:
        self.assertTrue(combine_verdicts({"exact-output": True}, {"semantic-quality": True}))
        self.assertFalse(combine_verdicts({"exact-output": True}, {"semantic-quality": False}))


if __name__ == "__main__":
    unittest.main()
