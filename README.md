<img src="brand/logo.svg" width="120" align="right" alt="A beagle with its nose in the air">

# LeanBeagle

**Sniffs out the promises that a Lean 4 repository lost between two commits.**

Lean checks that every proof is right. It does not tell you that a promise went missing, that its statement changed, or
that a word it is written in now means something else. That part is left to a human, and a plain `git diff` buries it
under renames, moved files and proofs.

LeanBeagle reads the promise pages of two git revisions and sorts every promise into one of these:

| Kind | Meaning |
|---|---|
| `removed` | It was promised, and no statement like it is left |
| `statement` | Still there, and it says something else |
| `words` | It reads the same, but a definition that it is written in changed |
| `added` | Only in the new revision |
| `comment` | The formal statement is the same, the English above it is not |
| `renamed` | Only names, files or identifiers changed |
| `reading` | A notation, macro, attribute, instance, option or axiom came or went. It can change what a whole page says |
| `cited` | The Markdown docs still name something that no Lean file has any more |

```bash
git clone https://github.com/LeanBeagle/leanbeagle
```

Or try it without installing anything: [walk a repository in your browser](https://leanbeagle.fun/walk/), or
[break a promise and try to get it past the beagle](https://leanbeagle.fun/hide/).

One Python file, standard library only. It reads source text from git and never runs Lean, or any code of the repository
it looks at.

## Use

```bash
python3 leanbeagle.py -C path/to/repo OLD NEW                 # a summary
python3 leanbeagle.py -C path/to/repo OLD NEW --format md     # a report with diffs, also: json
python3 leanbeagle.py -C path/to/repo OLD NEW --fail-on removed,cited   # exit code 1, for CI
```

A promise is a `def … : Prop` (or `structure`, `abbrev`, `inductive`) without parameters, in a file that `--pages`
selects. The default is `*/Audit/*.lean`, the convention of
[percolator-lean](https://github.com/aeyakovenko/percolator-lean). `--pages 'MyProject/Spec/*.lean'` for another layout.

## Example: Percolator's bug bounty, round 17

Round 17 runs on `54c7ebe` with its upgrade keys burned, so its programs stay at that commit. The repository moves on.
Who reads today's audit pages reads about other programs than the ones that hold the prize.

```bash
git clone https://github.com/aeyakovenko/percolator-lean
python3 leanbeagle.py -C percolator-lean 54c7ebe e0653a79
```

```
54c7ebe6 -> e0653a79: 516 promises, then 553

    1  No longer promised
   55  Statement changed
   65  Same statement, other meaning
   38  New promise
   31  Only the English changed
   46  Only names changed
  318  Exactly the same

AUDIT.md:212 cites ClosesExactlyTheBroke, which is gone from the code
```

(shortened: it also names each of these, and nine new instances and options on the pages)

Every change can be browsed on the [website](https://leanbeagle.fun), and the full report is in
[examples/percolator-round17.md](examples/percolator-round17.md). None of this says that something is wrong with either
version. It says which pages to read again.

## The rule is proved

When does the beagle call a promise "exactly the same"? When neither its text nor the text of any word it reaches
changed. [proof/NothingSlipsPast.lean](proof/NothingSlipsPast.lean) writes that rule as a small program and proves:

- `nothing_slips_past`: if any word that a promise reaches changed, the rule does not call it the same.
- `same_means_same`: if the rule calls it the same, it means the same, for every way of giving meaning to the text.

```bash
lean proof/NothingSlipsPast.lean    # Lean 4.36, no library; it prints the axioms used
```

This is a proof about the rule, not about `leanbeagle.py`. Reading the source, looking up names and matching renamed
identifiers are tested, not proved.

## In CI

```yaml
on: pull_request
jobs:
  promises:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
        with: { fetch-depth: 0 }
      - uses: LeanBeagle/leanbeagle@main
        with:
          old: ${{ github.event.pull_request.base.sha }}
          new: ${{ github.event.pull_request.head.sha }}
          fail-on: removed,cited
```

The report goes to the job summary.

## What it cannot do

- It reads text, not Lean's environment. Macros that make declarations, unusual layouts and `open … in` can fool it. It
  reports a macro or notation that is new on a promise page, and not one in another file.
- It does not say whether a changed statement is stronger or weaker.
- `words` follows definitions on the promise pages only. A definition elsewhere, such as in the program itself, can
  change too, and it does not say so.
- Matching a removed promise with a new name is a guess for anything but an identical statement. The report shows both.
- Identifiers that it takes for renamed are listed at the end of the report. Read that list.
- It checks no proof. Use the project's own build and axiom check for that, and tools such as
  [Comparator](https://github.com/leanprover/comparator) or
  [SafeVerify](https://github.com/GasStationManager/SafeVerify) to check a proof against a statement you trust.

Related: [lemryn-action](https://github.com/erangeles/lemryn-action) comments on pull requests with changed theorem
statements and new axioms. LeanBeagle compares any two commits, follows the words a promise is written in, and checks
the docs.

Independent work, open source, not affiliated with Solana Labs, Anza or Percolator's author. Written with the help of an AI.

## Tests

```bash
python3 -m unittest discover -s tests
node web/claim_test.js
```

`web/beagle.js` is the same tool for the browser, and the tests hold the two together. `web/claim.js` makes the
[claims](https://leanbeagle.fun/proof/#claim): a hash of a find and a hash-based one-time key in a Solana memo. Nobody
has audited it.

MIT License.
