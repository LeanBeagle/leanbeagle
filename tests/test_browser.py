"""web/beagle.js must say what leanbeagle.py says. Needs Node, and is skipped without it."""
import json
import pathlib
import random
import shutil
import subprocess
import sys
import tempfile
import unittest

HERE = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE))
import leanbeagle  # noqa: E402
from test_leanbeagle import PAGE  # noqa: E402

LINES = ["section", "end", "variable (c : Chain)", "namespace X", "open Bank", "def z : Nat := 0", "-/", "/-",
         'local notation "x" => y', "@[simp] axiom q : VaultCovers", "structure S : Prop where", "  y : True"]


class Pages(leanbeagle.Pages):
    def __init__(self, text):
        found = [d for d in leanbeagle.parse(text, "P") if d.kind not in ("theorem", "lemma")]
        self.decls, self.memo, self.reading = {d.name: d for d in found}, {}, leanbeagle.reading(text, "P")
        for decl in self.decls.values():
            decl.uses = self.resolve(decl)


def damage(text, dice):
    for _ in range(dice.randint(1, 4)):
        lines = text.split("\n")
        i = dice.randrange(len(lines))
        what = dice.randrange(4)
        if what == 0:
            del lines[i]
        elif what == 1:
            lines.insert(i, dice.choice(LINES))
        elif what == 2:
            lines[i] = lines[i].replace("≤", "<") + dice.choice(["", " ∨ c.paused"])
        text = "\n".join(lines)
        if what == 3:
            word = dice.choice(["owed", "who", "Withdraw", "OnlyOwner", "Bank"])
            text = text.replace(word, word + "2")
    return text


@unittest.skipUnless(shutil.which("node"), "Node is not installed")
class SameAnswer(unittest.TestCase):
    def test_on_damaged_pages(self):
        dice = random.Random(1)
        cases = [(damage(PAGE, dice) if n % 3 else PAGE, damage(PAGE, dice)) for n in range(400)]
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder, "cases.json")
            path.write_text(json.dumps(cases), encoding="utf-8")
            code = ("const B=require(process.argv[1]),f=t=>[{name:'P',text:t}];console.log(JSON.stringify("
                    "JSON.parse(require('fs').readFileSync(process.argv[2])).map(([a,b])=>B.run(f(a),f(b)))))")
            done = subprocess.run(["node", "-e", code, str(HERE / "web" / "beagle.js"), str(path)], capture_output=True,
                                  text=True, encoding="utf-8", check=True)
        for (a, b), theirs in zip(cases, json.loads(done.stdout)):
            ours = leanbeagle.compare(Pages(a), Pages(b))
            del ours["cited"], theirs["count"]
            self.assertEqual(json.loads(json.dumps(ours)), theirs)


if __name__ == "__main__":
    unittest.main()
