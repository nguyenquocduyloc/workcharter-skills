from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from check import check_listing  # noqa: E402


class ListingTests(unittest.TestCase):
    def test_complete_listing_with_ansi_is_accepted(self):
        output = "\x1b[?25l│\n◇  Found 2 skills\n\x1b[?25h│\n│    example\n│\n│      Description.\n│    second-skill\n"
        check_listing(output, ["second-skill", "example"])

    def test_singular_listing_is_accepted(self):
        check_listing("◇  Found 1 skill\n│    example\n", ["example"])

    def test_missing_extra_duplicate_and_wrong_count_fail(self):
        for output in ("◇  Found 1 skills\n│    example\n", "◇  Found 2 skills\n│    example\n│    unexpected\n",
                       "◇  Found 2 skills\n│    example\n│    example\n", "◇  Found 3 skills\n│    example\n│    second-skill\n"):
            with self.subTest(output=output), self.assertRaisesRegex(ValueError, "differs from mirror.json"):
                check_listing(output, ["example", "second-skill"])


if __name__ == "__main__":
    unittest.main()
