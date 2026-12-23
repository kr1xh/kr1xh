import tempfile
import unittest
from pathlib import Path
from unittest import mock

from scripts import update_readme as u


def pr(repo, number, title, state="closed", merged=True, when="2026-11-01T00:00:00Z"):
    return {"repository_url": f"https://api.github.com/repos/{repo}", "number": number, "title": title,
            "state": state, "html_url": f"https://github.com/{repo}/pull/{number}", "closed_at": when if merged else None,
            "created_at": when}


class Sections(unittest.TestCase):
    def test_only_the_text_between_the_markers_changes(self):
        text = "a\n<!--X:START-->\nold\n<!--X:END-->\nb\n"
        self.assertEqual(u.replace_section(text, "X", "new"), "a\n<!--X:START-->\nnew\n<!--X:END-->\nb\n")

    def test_an_empty_section_is_filled(self):
        self.assertEqual(u.replace_section("<!--X:START-->\n<!--X:END-->", "X", "new"),
                         "<!--X:START-->\nnew\n<!--X:END-->")

    def test_a_missing_marker_is_an_error_not_a_silent_skip(self):
        with self.assertRaises(ValueError):
            u.replace_section("no markers here", "X", "new")


class Table(unittest.TestCase):
    def test_repos_are_grouped_and_ordered_by_merged_then_open_count(self):
        merged = [pr("a/one", 1, "fix one", when="2026-01-01T00:00:00Z"), pr("a/one", 2, "fix two", when="2026-02-01T00:00:00Z"),
                  pr("b/two", 3, "fix three")]
        opened = [pr("b/two", 4, "wip", state="open", merged=False), pr("c/three", 5, "new", state="open", merged=False)]
        rows = u.group(merged, opened)
        self.assertEqual([r["repo"] for r in rows], ["a/one", "b/two", "c/three"])
        self.assertEqual((rows[0]["merged"], rows[0]["open"]), (2, 0))
        self.assertEqual(rows[0]["latest"]["number"], 2)  # the most recently merged
        self.assertEqual(rows[2]["latest"]["number"], 5)  # no merged PR: the newest open one

    def test_a_row_shows_counts_focus_and_the_latest_pr(self):
        rows = u.group([pr("root-project/root", 7, "Fix a thing")], [])
        line = u.table(rows, "someone").splitlines()[-1]
        self.assertIn("1 merged", line)
        self.assertIn(u.FOCUS["root-project/root"], line)
        self.assertIn("#7</a> — Fix a thing", line)
        self.assertIn("author%3Asomeone", line)

    def test_a_repo_without_a_focus_line_falls_back_to_its_pr_titles(self):
        rows = u.group([pr("x/y", 1, "first"), pr("x/y", 2, "second", when="2026-12-01T00:00:00Z")], [])
        self.assertIn("second · first", u.table(rows, "someone"))


class Summary(unittest.TestCase):
    def test_the_summary_counts_merged_prs_projects_and_issues(self):
        text = u.summary([pr("a/b", 1, "t"), pr("c/d", 2, "t")], issues=[{}, {}, {}])
        self.assertIn("**2 merged upstream PRs**", text)
        self.assertIn("2 projects", text)
        self.assertIn("**3 issues filed**", text)


class Hidden(unittest.TestCase):
    def test_hidden_repos_are_not_in_the_profile(self):
        calls = iter([[pr("a/b", 1, "t"), pr("Rekin226/Agronaut", 2, "t")], [], [pr("Mher-DeLight/cpersist", 3, "t")]])
        with mock.patch.object(u, "search", lambda *a, **k: next(calls)), \
                mock.patch.object(u, "README", Path(tempfile.mkdtemp()) / "README.md"):
            u.README.write_text("".join(f"<!--{n}:START--><!--{n}:END-->" for n in
                                        ("SUMMARY", "UPSTREAM", "OPENPRS", "ISSUES", "FOOTER")), encoding="utf-8")
            u.main()
            text = u.README.read_text(encoding="utf-8")
        self.assertIn("a/b", text)
        self.assertNotIn("Agronaut", text)
        self.assertNotIn("cpersist", text)
        self.assertIn("**1 merged upstream PRs**", text)


if __name__ == "__main__":
    unittest.main()
