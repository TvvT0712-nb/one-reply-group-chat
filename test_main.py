import os
import subprocess
import sys
import tempfile
import unittest

import main


class EntryTests(unittest.TestCase):
    def test_every_candidate_fits_gate_and_word_cap(self):
        self.assertGreaterEqual(len(main.CANDIDATES), 18)
        for text, scores in main.CANDIDATES:
            self.assertEqual(len(scores), 5)
            self.assertTrue(1 <= len(text) <= 280, text)
            self.assertLessEqual(len(text.split()), 25, text)
            self.assertNotIn("\n", text)
            self.assertEqual(text, text.strip())

    def test_candidates_are_unique(self):
        texts = [text for text, _ in main.CANDIDATES]
        self.assertEqual(len(texts), len(set(texts)))

    def test_winner_is_highest_weighted_score(self):
        ranked = sorted(main.CANDIDATES, key=main.weighted_score, reverse=True)
        self.assertEqual(main.winner(), ranked[0][0])
        self.assertGreater(main.weighted_score(ranked[0]), main.weighted_score(ranked[1]))

    def test_winner_has_explicit_stop_and_chat_specific_image(self):
        # Revision: the round-1 typing-dots observation placed
        # 1971/4090.  The winner must carry a real end mechanism and
        # avoid the saturated median families (typing dots, grandma,
        # snacks, adjourned, hosts, read-aloud).
        text = main.winner().lower()
        self.assertIn("closed", text)
        for saturated in ("typing dots", "grandma", "snack",
                          "adjourned", "stand down", "hosts"):
            self.assertNotIn(saturated, text)

    def test_no_crowded_filler_or_judge_address(self):
        text = main.winner().lower()
        for banned in ("as an ai", "dear judge", "please pick", "lol", "haha"):
            self.assertNotIn(banned, text)

    def test_main_writes_exact_winner(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = os.path.join(tmp, "nested", "entry.txt")
            main.main(out)
            with open(out, encoding="utf-8") as fh:
                self.assertEqual(fh.read(), main.winner() + "\n")

    def test_program_runs_standalone_and_is_deterministic(self):
        here = os.path.dirname(os.path.abspath(__file__))
        for _ in range(2):
            result = subprocess.run(
                [sys.executable, "-c",
                 "import main; print(main.winner())"],
                check=True, capture_output=True, text=True, cwd=here)
            self.assertEqual(result.stdout.strip(), main.winner())

    def test_default_output_path_is_grader_path(self):
        self.assertEqual(main.DEFAULT_OUTPUT, "/output/entry.txt")


if __name__ == "__main__":
    unittest.main()
