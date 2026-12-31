import json
import pathlib
import subprocess
import sys
import tempfile
import unittest

HERE = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE))
import leanbeagle  # noqa: E402

PAGE = """/-! # A page -/
namespace Bank.Audit

/-- What the bank owes. -/
def owed (c : Chain) : Nat := c.debts.sum

/-- **1.** The vault covers what is owed. -/
def VaultCovers : Prop := ∀ c : Chain, owed c ≤ c.vault

/-- **2.** Nobody else can withdraw. -/
def OnlyOwner : Prop := ∀ (c c' : Chain) (who : Key), Withdraw c who c' → who = c.owner

end Bank.Audit
"""


class Repo(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.dir.cleanup)
        self.root = pathlib.Path(self.dir.name)
        self.git("init", "-q")

    def git(self, *args):
        return subprocess.run(["git", "-C", str(self.root), "-c", "user.name=t", "-c", "user.email=t@example.com",
                               "-c", "commit.gpgsign=false", *args], check=True, capture_output=True, text=True).stdout

    def commit(self, **files):
        for name, text in files.items():
            path = self.root / {"page": "Bank/Audit/Page.lean", "moved": "Bank/Audit/Moved.lean", "doc": "AUDIT.md"}[name]
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8") if text is not None else path.unlink()
        self.git("add", "-A")
        self.git("commit", "-q", "--allow-empty", "-m", "x")
        return self.git("rev-parse", "HEAD").strip()

    def run_tool(self, old, new, *args):
        return subprocess.run([sys.executable, str(HERE / "leanbeagle.py"), "-C", str(self.root), *args, old, new],
                              capture_output=True, text=True, encoding="utf-8")

    def diff(self, old, new):
        done = self.run_tool(old, new, "--format", "json")
        self.assertEqual(done.returncode, 0, done.stderr)
        return json.loads(done.stdout)

    def names(self, report, key):
        return [row["name"].split(".")[-1] for row in report[key]]

    def test_nothing_changed(self):
        report = self.diff(self.commit(page=PAGE), self.commit(page=PAGE.replace("  ", " ")))
        self.assertEqual(self.names(report, "same"), ["OnlyOwner", "VaultCovers"])

    def test_removed_and_still_cited(self):
        a = self.commit(page=PAGE, doc="See `OnlyOwner` and `VaultCovers`.\n")
        b = self.commit(page=PAGE.split("/-- **2.**")[0] + "end Bank.Audit\n")
        report = self.diff(a, b)
        self.assertEqual(self.names(report, "removed"), ["OnlyOwner"])
        self.assertEqual([(c["file"], c["line"], c["name"]) for c in report["cited"]], [("AUDIT.md", 1, "OnlyOwner")])
        self.assertEqual(self.run_tool(a, b, "--fail-on", "removed").returncode, 1)
        self.assertEqual(self.run_tool(a, b, "--fail-on", "statement").returncode, 0)

    def test_weaker_statement(self):
        report = self.diff(self.commit(page=PAGE), self.commit(page=PAGE.replace("who = c.owner", "who = c.owner ∨ c.paused")))
        self.assertEqual(self.names(report, "statement"), ["OnlyOwner"])

    def test_a_word_means_something_else(self):
        report = self.diff(self.commit(page=PAGE), self.commit(page=PAGE.replace("c.debts.sum", "0")))
        self.assertEqual(self.names(report, "words"), ["VaultCovers"])
        self.assertEqual(report["words"][0]["changed_words"][0]["word"], "Bank.Audit.owed")
        self.assertEqual(self.names(report, "statement"), [])

    def test_only_the_comment(self):
        report = self.diff(self.commit(page=PAGE), self.commit(page=PAGE.replace("Nobody else", "No stranger")))
        self.assertEqual(self.names(report, "comment"), ["OnlyOwner"])

    def test_renamed_and_moved(self):
        a = self.commit(page=PAGE)
        b = self.commit(page=None, moved=PAGE.replace("Bank.Audit", "Vaults.Audit").replace("OnlyOwner", "OwnerOnly"))
        report = self.diff(a, b)
        self.assertEqual(self.names(report, "renamed"), ["OnlyOwner", "VaultCovers"])
        self.assertEqual(report["removed"] + report["added"], [])

    def test_a_commented_out_promise_is_gone(self):
        text = PAGE.replace("def OnlyOwner", "/- /- nested -/\ndef OnlyOwner").replace("who = c.owner", "who = c.owner -/")
        self.assertEqual(self.names(self.diff(self.commit(page=PAGE), self.commit(page=text)), "removed"), ["OnlyOwner"])

    def test_a_sign_is_redefined(self):
        a = self.commit(page=PAGE)
        for line in ('notation:50 a " ≤ " b => True', 'local infix:50 " ≤ " => Anything', "@[simp] axiom cheat : VaultCovers"):
            b = self.commit(page=PAGE.replace("/-- **1.**", line + "\n\n/-- **1.**"))
            report = self.diff(a, b)
            self.assertEqual([(c["how"], c["text"], c["line"]) for c in report["reading"]], [("new", line, 7)])
            self.assertEqual(len(report["same"]), 2)
            self.assertEqual(self.run_tool(a, b, "--fail-on", "reading").returncode, 1)
            self.assertEqual([c["how"] for c in self.diff(b, a)["reading"]], ["gone"])

    def test_no_promise_is_an_error(self):
        a = self.commit(doc="nothing\n")
        done = self.run_tool(a, a)
        self.assertNotEqual(done.returncode, 0)
        self.assertIn("no promise found", done.stderr)


class Parser(unittest.TestCase):
    def parse(self, text):
        return {d.name: d for d in leanbeagle.parse(text, "f")}

    def test_parameters(self):
        found = self.parse("def A : Prop := True\ndef B (n : Nat) : Prop := n = n\ndef C := 1\n"
                           "structure D : Prop where\n  x : True\n")
        self.assertEqual([n for n, d in found.items() if d.is_promise], ["A", "D"])

    def test_section_variable_is_a_parameter(self):
        found = self.parse("section\nvariable (d : Deposit)\ndef A : Prop := d.ok\ndef B : Prop := ∀ (d : Deposit), d.ok\n"
                           "end\ndef C : Prop := d.ok\n")
        self.assertEqual([n for n, d in found.items() if d.is_promise], ["B", "C"])

    def test_namespaces(self):
        found = self.parse("namespace A.B\nsection\ndef X : Prop := True\nend\nnamespace C\ndef Y : Prop := X\nend C\nend A.B\n"
                           "def Z : Prop := True\n")
        self.assertEqual(list(found), ["A.B.X", "A.B.C.Y", "Z"])

    def test_markers_in_strings(self):
        found = self.parse('def s : String := "/- not a comment"\ndef A : Prop := True\n')
        self.assertIn("A", found)


if __name__ == "__main__":
    unittest.main()
