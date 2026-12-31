#!/usr/bin/env python3
"""LeanBeagle: what did a Lean 4 project stop promising between two commits?

Lean checks that every proof is right. It does not tell you that a promise went missing, that its statement changed, or
that a word it is written in now means something else. This tool reads the promise pages of two git revisions and says so.

Standard library only. It reads source text and never runs Lean or any code of the repository.
"""
import argparse
import difflib
import fnmatch
import json
import re
import subprocess
import sys
from dataclasses import dataclass, field

__version__ = "0.2.0"

KEYWORDS = ("def", "structure", "inductive", "abbrev", "opaque", "class", "theorem", "lemma", "axiom", "instance",
            "example")
MODIFIER = r"(?:(?:private|protected|noncomputable|unsafe|partial|public|scoped|local)\s+)*"
ATTRIBUTE = r"(?:@\[[^\]]*\]\s*)*"
DECL = re.compile(rf"^[ \t]*{ATTRIBUTE}{MODIFIER}({'|'.join(KEYWORDS)})\b[ \t]*([^\s:({{\[⦃]*)")
# Whatever else starts a command at the left margin ends the declaration before it.
COMMAND = re.compile(
    r"^(?:(?:local|scoped)\s+)?(?:namespace|section|noncomputable section|public section|end|open|variable|universe|set_option|mutual|import|"
    r"attribute|export|macro|macro_rules|syntax|notation|infixl?|infixr|prefix|postfix|elab|elab_rules|deriving|"
    r"initialize|builtin_initialize|run_cmd|#\w+|@\[|[a-z]+_[a-z_]+)\b")
# These can change what a promise says without touching it or any word in it: a new `notation` for `≤` is enough.
READING = re.compile(rf"^{ATTRIBUTE}{MODIFIER}(?:notation3?|infix[lr]?|prefix|postfix|macro|macro_rules|syntax|elab|elab_rules|"
                     r"attribute|instance|axiom|set_option)\b")
IDENT = re.compile(r"[^\W\d][\w'!?₀-₉]*(?:\.[^\W\d][\w'!?₀-₉]*)*")


def git(repo, *args):
    done = subprocess.run(["git", "-C", repo, *args], capture_output=True)
    if done.returncode:
        raise SystemExit("leanbeagle: git " + " ".join(args[:2]) + ": " + done.stderr.decode(errors="replace").strip())
    return done.stdout


def split_comments(source):
    """Code with comments blanked (same length, same lines), and doc comments as (start, end, text)."""
    out, docs, i, n = list(source), [], 0, len(source)

    def blank(a, b):
        for k in range(a, b):
            if out[k] != "\n":
                out[k] = " "

    while i < n:
        two = source[i:i + 2]
        if two == "--":
            j = source.find("\n", i)
            j = n if j < 0 else j
            blank(i, j)
            i = j
        elif two == "/-":
            depth, j = 1, i + 2
            while j < n and depth:
                pair = source[j:j + 2]
                if pair == "/-":
                    depth, j = depth + 1, j + 2
                elif pair == "-/":
                    depth, j = depth - 1, j + 2
                else:
                    j += 1
            if source.startswith("/--", i):
                docs.append((i, j, source[i + 3:j - 2]))
            blank(i, j)
            i = j
        elif source[i] == '"':
            j = i + 1
            while j < n and source[j] != '"':
                j += 2 if source[j] == "\\" else 1
            i = j + 1
        else:
            i += 1
    return "".join(out), docs


def squash(text):
    return " ".join(text.split())


@dataclass
class Decl:
    name: str
    kind: str
    file: str
    line: int
    doc: str
    code: str        # the declaration without its own name, whitespace squashed
    is_prop: bool
    has_params: bool
    scopes: list = field(default_factory=list)  # prefixes in which its words are looked up
    uses: list = field(default_factory=list)

    @property
    def is_promise(self):
        return self.is_prop and not self.has_params


def header(code):
    """(has parameters, result type) from the text after the name, up to `:=`, `where` or `|` at depth 0."""
    depth, i, colon, end = 0, 0, -1, len(code)
    while i < len(code):
        ch = code[i]
        if ch in "([{⟨⦃":
            depth += 1
        elif ch in ")]}⟩⦄":
            depth -= 1
        elif depth == 0:
            if code.startswith(":=", i) or ch == "|" or re.match(r"where\b", code[i:]) and code[i - 1:i].isspace():
                end = i
                break
            if ch == ":" and colon < 0:
                colon = i
        i += 1
    if colon < 0:
        return bool(code[:end].strip()), ""
    return bool(code[:colon].strip()), squash(code[colon + 1:end])


def uses_variable(code, name):
    """Does `code` use the section variable `name`, and not one of its own with the same name?"""
    one = rf"(?<![\w.'!?]){re.escape(name)}(?![\w'!?])"
    if not re.search(one, code):
        return False
    return not re.search(rf"(?:[({{⦃][^(){{}}⦃⦄:]*|(?:∀|∃|fun|λ|let)\s[^,:=↦]*){one}", code)


def reading(source, file):
    """The commands of a page that change how the rest of it is read: (text, file, line)."""
    lines = split_comments(source)[0].split("\n")
    starts = [i for i, line in enumerate(lines) if line and not line[0].isspace()] + [len(lines)]
    return [(squash("\n".join(lines[i:stop])), file, i + 1) for i, stop in zip(starts, starts[1:]) if READING.match(lines[i])]


def parse(source, file):
    code, docs = split_comments(source)
    lines = code.split("\n")
    offsets, total = [], 0
    for line in lines:
        offsets.append(total)
        total += len(line) + 1

    starts = []
    for i, line in enumerate(lines):
        if not line or line[0].isspace():
            continue
        found = DECL.match(line)
        if found:
            starts.append((i, "decl", found))
        elif COMMAND.match(line):
            starts.append((i, "command", None))
    starts.append((len(lines), "end", None))

    decls, stack, opened, variables = [], [], [], []
    for (i, what, found), (stop, _, _) in zip(starts, starts[1:]):
        text = "\n".join(lines[i:stop])
        if what == "command":
            words = text.split()
            if words[0] == "namespace" and len(words) > 1:
                stack.append(("namespace", words[1], len(opened), len(variables)))
            elif words[0] == "mutual" or "section" in words[:2]:
                stack.append(("section", "", len(opened), len(variables)))
            elif words[0] == "end" and stack:
                _, _, opens, names = stack.pop()
                del opened[opens:], variables[names:]
            elif words[0] == "variable":
                for binder in re.findall(r"[({⦃\[]([^(){}⦃⦄\[\]:]+):", text):
                    variables.extend(binder.split())
            elif words[0] == "open":
                names = re.sub(r"\([^)]*\)", " ", text).split()[1:]
                if "in" not in names:
                    opened.extend(w for w in names if w not in ("scoped", "hiding", "renaming"))
            continue
        kind, short = found.group(1), found.group(2)
        if not short or kind in ("instance", "example"):
            continue
        inside = ".".join(name for sort, name, *_ in stack if sort == "namespace")
        body = text[found.end():]
        has_params, result = header(body)
        has_params = has_params or any(uses_variable(body, v) for v in variables)
        doc = ""
        for a, b, comment in docs:
            if b <= offsets[i] and not code[b:offsets[i]].strip():
                doc = squash(comment)
        parts = inside.split(".") if inside else []
        prefixes = [".".join(parts[:k]) for k in range(len(parts), -1, -1)]
        full = short[7:] if short.startswith("_root_.") else f"{inside}.{short}" if inside else short
        owner = full.split(".")[:-1]
        prefixes = [".".join(owner[:k]) for k in range(len(owner), len(parts), -1)] + prefixes
        for name in opened:
            for prefix in [".".join(parts[:k]) for k in range(len(parts), -1, -1)]:
                prefixes.append(f"{prefix}.{name}" if prefix else name)
        decls.append(Decl(full, kind, file, i + 1, doc, squash(body), result == "Prop", has_params, prefixes))
    return decls


class Pages:
    """The declarations of every promise page at one revision."""

    def __init__(self, repo, rev, patterns):
        self.repo = repo
        self.sha = git(repo, "rev-parse", "--verify", rev + "^{commit}").decode().strip()
        self.listed = git(repo, "ls-tree", "-r", "-z", "--name-only", self.sha).decode().split("\0")
        self.files = [f for f in self.listed if f.endswith(".lean") and any(fnmatch.fnmatch(f, p) for p in patterns)]
        self.decls, self.repeated, self.reading = {}, [], []
        for file in self.files:
            source = git(repo, "cat-file", "blob", f"{self.sha}:{file}").decode(errors="replace")
            self.reading += reading(source, file)
            for decl in parse(source, file):
                if decl.kind in ("theorem", "lemma"):
                    continue
                if decl.name in self.decls:
                    self.repeated.append(decl.name)
                self.decls[decl.name] = decl
        for decl in self.decls.values():
            decl.uses = self.resolve(decl)
        self.memo = {}

    def resolve(self, decl):
        found = []
        for token in dict.fromkeys(IDENT.findall(decl.code)):
            pieces = token.split(".")
            for cut in range(len(pieces), 0, -1):
                word = ".".join(pieces[:cut])
                hit = next((f"{p}.{word}" if p else word for p in decl.scopes
                            if (f"{p}.{word}" if p else word) in self.decls), None)
                if hit:
                    if hit != decl.name and hit not in found:
                        found.append(hit)
                    break
        return found

    def mentions(self, word):
        """Is the word still in any Lean file of this revision? Then the text may mean that one."""
        done = subprocess.run(["git", "-C", self.repo, "grep", "-qwF", "-e", word, self.sha, "--", "*.lean"],
                              capture_output=True)
        return done.returncode == 0

    def cited(self):
        """Names in backticks in the Markdown files: (file, line, name)."""
        for file in self.listed:
            if file.endswith(".md"):
                text = git(self.repo, "cat-file", "blob", f"{self.sha}:{file}").decode(errors="replace")
                for number, line in enumerate(text.split("\n"), 1):
                    for word in re.findall(r"`([^`\s]+)`", line):
                        if IDENT.fullmatch(word):
                            yield file, number, word

    def promises(self):
        return {name: d for name, d in self.decls.items() if d.is_promise}

    def words(self, name):
        """Every declaration that `name` is written in, directly or through another one."""
        if name not in self.memo:
            seen, todo = [], list(self.decls[name].uses)
            while todo:
                word = todo.pop()
                if word not in seen and word != name:
                    seen.append(word)
                    todo.extend(self.decls[word].uses)
            self.memo[name] = seen
        return self.memo[name]


PIECE = re.compile(r"[^\W\d][\w'!?₀-₉]*|\S")
last = lambda name: name.rsplit(".", 1)[-1]


class Renames:
    """Identifiers that were only renamed: gone from every page, and one that was on no page stands in their place."""

    def __init__(self, old, new):
        self.map = {}
        before = {p for d in old.decls.values() for p in PIECE.findall(d.code + " " + d.name)}
        after = {p for d in new.decls.values() for p in PIECE.findall(d.code + " " + d.name)}
        shorts = {}
        for name in new.decls:
            shorts.setdefault(last(name), []).append(name)
        for _ in range(2):  # the second time, declarations that were renamed themselves are compared too
            votes = {}
            for name, decl in old.decls.items():
                short = self.map.get(last(name), last(name))
                twin = name if name in new.decls else shorts[short][0] if len(shorts.get(short, [])) == 1 else None
                if not twin:
                    continue
                x, y = PIECE.findall(decl.code), PIECE.findall(new.decls[twin].code)
                for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, x, y, autojunk=False).get_opcodes():
                    if op == "replace" and i2 - i1 == j2 - j1:
                        for p, q in zip(x[i1:i2], y[j1:j2]):
                            if p[0].isalpha() and q[0].isalpha() and p not in after and q not in before:
                                votes.setdefault(p, {}).setdefault(q, 0)
                                votes[p][q] += 1
            best = {p: max(sorted(qs), key=qs.get) for p, qs in votes.items()}
            best = {p: q for p, q in best.items() if votes[p][q] >= 2 and votes[p][q] >= 0.8 * sum(votes[p].values())
                    or last(q) in shorts and p in {last(n) for n in old.decls}}
            taken = list(best.values())
            self.map = {p: q for p, q in best.items() if taken.count(q) == 1}

    def __call__(self, text):
        return PIECE.sub(lambda m: self.map.get(m[0], m[0]), text) if self.map else text


def pair_up(old, new, gone, came, renames, other_name, same_name):
    """Match names that left with names that arrived: same statement first, then the most similar one."""
    pairs, by_code = {}, {}
    for name in sorted(came):
        by_code.setdefault(new.decls[name].code, []).append(name)
    for name in sorted(gone):
        options = by_code.get(renames(old.decls[name].code), [])
        if options:
            pairs[name] = min(options, key=lambda o: (last(o) != renames(last(name)), o))
            options.remove(pairs[name])
    free = set(came) - set(pairs.values())
    scored = []
    for name in sorted(set(gone) - set(pairs)):
        code = renames(old.decls[name].code).split()
        for other in sorted(free):
            needed = same_name if last(other) == renames(last(name)) else other_name
            if needed > 1:
                continue
            matcher = difflib.SequenceMatcher(None, code, new.decls[other].code.split(), autojunk=False)
            if matcher.quick_ratio() >= needed and matcher.ratio() >= needed:
                scored.append((needed == other_name, -matcher.ratio(), name, other))
    for _, _, name, other in sorted(scored):
        if name not in pairs and other in free:
            pairs[name] = other
            free.discard(other)
    return pairs


def compare(old, new, cited=()):
    was, now = old.promises(), new.promises()
    renames = Renames(old, new)
    gone, came = set(was) - set(now), set(now) - set(was)
    pairs = pair_up(old, new, gone, came, renames, 0.75, 0.4)
    # Words are paired too, so that a moved helper is not reported as a new meaning.
    words_gone = {n for n in old.decls if n not in new.decls and n not in was}
    words_came = {n for n in new.decls if n not in old.decls and n not in now}
    moved = {**pairs, **pair_up(old, new, words_gone, words_came, renames, 2.0, 0.0)}

    report = {"removed": [], "added": [], "statement": [], "words": [], "comment": [], "renamed": [], "same": []}
    for name in sorted(was):
        a = was[name]
        other = name if name in now else pairs.get(name)
        if other is None:
            row = entry(name, a, None)
            if name in new.decls:
                row["note"] = "still defined, but it is no longer a statement without parameters"
            report["removed"].append(row)
            continue
        b = now[other]
        row = entry(name, a, b, other)
        if renames(a.code) != b.code:
            report["statement"].append(row)
            continue
        changed = []
        now_words = set(new.words(other))
        for word in old.words(name):
            twin = word if word in new.decls else moved.get(word)
            if twin is None or twin not in now_words:
                changed.append({"word": word, "how": "gone"})
            elif renames(old.decls[word].code) != new.decls[twin].code:
                changed.append({"word": word, "now": twin, "how": "redefined", "old": old.decls[word].code,
                                "new": new.decls[twin].code})
        if changed:
            row["changed_words"] = sorted(changed, key=lambda c: c["word"])
            report["words"].append(row)
        elif renames(a.doc) != b.doc:
            report["comment"].append(row)
        elif name != other or a.code != b.code:
            report["renamed"].append(row)
        else:
            report["same"].append(row)
    arrived = sorted(came - set(pairs.values()))
    for name in arrived:
        report["added"].append(entry(name, None, now[name]))
    for row in report["removed"]:
        # A hint for the reader and no more: the new promise whose comment is most like the lost one's.
        score, best = max(((difflib.SequenceMatcher(None, row["comment"].split(), now[n].doc.split(),
                                                    autojunk=False).ratio(), n) for n in arrived), default=(0, ""))
        if row["comment"] and score >= 0.5:
            row["perhaps"] = best
    report["identifiers"] = renames.map
    left = [renames(text) for text, _, _ in old.reading]
    fresh = [row for row in new.reading if not (row[0] in left and left.remove(row[0]) is None)]
    came_back = [text for text, _, _ in new.reading]
    lost = [row for row in old.reading if not (renames(row[0]) in came_back and came_back.remove(renames(row[0])) is None)]
    report["reading"] = [{"how": how, "text": text, "file": file, "line": line}
                         for how, rows in (("new", fresh), ("gone", lost)) for text, file, line in rows]
    shorts = {last(n) for n in new.decls}
    lost = {last(n): n for n in old.decls if last(n) not in shorts}
    report["cited"] = [{"file": file, "line": line, "name": word, "was": lost[last(word)]}
                       for file, line, word in cited if last(word) in lost and not new.mentions(last(word))]
    return report


def entry(name, a, b, other=None):
    row = {"name": name}
    if a:
        row.update(file=a.file, line=a.line, comment=a.doc, statement=a.code)
    if b:
        row.update(new_file=b.file, new_line=b.line, new_comment=b.doc, new_statement=b.code)
    if other and other != name:
        row["new_name"] = other
    return row


TITLES = [
    ("removed", "No longer promised", "In the old revision, and no statement like it in the new one."),
    ("statement", "Statement changed", "The promise is still there and says something else. Stronger or weaker is for a "
                                       "human to judge."),
    ("words", "Same statement, other meaning", "The promise reads the same, apart from renamed identifiers. A definition it is "
                                              "written in does not."),
    ("added", "New promise", "Only in the new revision."),
    ("comment", "Only the English changed", "The formal statement is the same; the comment above it is not."),
    ("renamed", "Only names changed", "Of the promise, its file, or an identifier in it."),
]


def link(base, sha, file, line):
    return f"[{file}:{line}]({base}/blob/{sha}/{file}#L{line})" if base else f"`{file}:{line}`"


def shorten(text, limit):
    return text if len(text) <= limit else text[:limit - 1].rstrip() + "…"


def markdown(report, old, new, base, limit):
    lines = ["# What is still promised?", "",
             f"`{old.sha[:8]}` → `{new.sha[:8]}`: {len(old.promises())} promises on {len(old.files)} pages, then "
             f"{len(new.promises())} on {len(new.files)}.", "",
             "| | Promises |", "|---|---:|"]
    lines += [f"| {title} | {len(report[key])} |" for key, title, _ in TITLES]
    lines += [f"| Exactly the same | {len(report['same'])} |",
              f"| Commands that can change how a page is read | {len(report['reading'])} |",
              f"| Names that the docs still cite and no Lean file has | {len(report['cited'])} |", "",
              "Read from the source text. This is not a proof and not an audit: it tells a reader where to look.", ""]
    if report["cited"]:
        lines += [f"## Cited in the docs, gone from the code ({len(report['cited'])})", ""]
        lines += [f"- {link(base, new.sha, c['file'], c['line'])} cites `{c['name']}`, which was `{c['was']}`"
                  for c in report["cited"]] + [""]
    if report["reading"]:
        lines += [f"## Can change how a page is read ({len(report['reading'])})", "",
                  "Notation, macros, attributes, instances, options and axioms that are new or gone. One of these can give "
                  "a promise another meaning, or prove it, without touching its text.", ""]
        lines += [f"- {c['how']}: `{shorten(c['text'], limit)}` ("
                  f"{link(base, (new if c['how'] == 'new' else old).sha, c['file'], c['line'])})"
                  for c in report["reading"]] + [""]
    for key, title, about in TITLES:
        rows = report[key]
        if not rows:
            continue
        lines += [f"## {title} ({len(rows)})", ""] + ([about, ""] if about else [])
        for row in rows:
            name = f"**`{row['name']}`**" + (f" → `{row['new_name']}`" if "new_name" in row else "")
            places = []
            if "file" in row:
                places.append(link(base, old.sha, row["file"], row["line"]))
            if "new_file" in row:
                places.append(link(base, new.sha, row["new_file"], row["new_line"]))
            lines.append(f"- {name} ({' → '.join(places)})")
            comment = row.get("comment") if key == "removed" else row.get("new_comment")
            if comment and key != "renamed":
                lines.append(f"  - {shorten(comment, limit)}")
            if "note" in row:
                lines.append(f"  - Note: {row['note']}.")
            if "perhaps" in row:
                lines.append(f"  - Perhaps replaced by `{row['perhaps']}`: its comment is similar.")
            if key == "statement":
                lines += ["", "  ```diff"] + ["  " + l for l in word_diff(row["statement"], row["new_statement"])] + [
                    "  ```", ""]
            for word in row.get("changed_words", []):
                lines.append(f"  - `{word['word']}` {word['how']}")
        lines.append("")
    if report["identifiers"]:
        lines += [f"## Identifiers taken as renamed ({len(report['identifiers'])})", "",
                  "Gone from every page, with a new one in the same place. If one of these is not a renaming, a change "
                  "is hidden above.", ""]
        lines += [f"- `{a}` → `{b}`" for a, b in sorted(report["identifiers"].items())]
    return "\n".join(lines).rstrip() + "\n"


def word_diff(a, b, around=6):
    """The parts that differ, with a few words around them, as lines of a diff."""
    a, b = a.split(), b.split()
    out = []
    for group in difflib.SequenceMatcher(None, a, b, autojunk=False).get_grouped_opcodes(around):
        i1, i2, j1, j2 = group[0][1], group[-1][2], group[0][3], group[-1][4]
        out += ["- " + " ".join(a[i1:i2]), "+ " + " ".join(b[j1:j2])]
    return out


def terminal(report, old, new):
    lines = [f"{old.sha[:8]} -> {new.sha[:8]}: {len(old.promises())} promises, then {len(new.promises())}", ""]
    lines += [f"{len(report[key]):5}  {title}" for key, title, _ in TITLES]
    lines += [f"{len(report['same']):5}  Exactly the same", ""]
    lines += [f"{c['file']}:{c['line']} cites {c['name']}, which is gone from the code" for c in report["cited"]]
    lines += [f"{c['file']}:{c['line']} can change how the page is read ({c['how']}): {shorten(c['text'], 100)}"
              for c in report["reading"]]
    for key, title, _ in TITLES[:3]:
        for row in report[key]:
            lines.append(f"{title}: {row['name']}" + (f" -> {row['new_name']}" if "new_name" in row else "")
                         + (f" (perhaps replaced by {row['perhaps']})" if "perhaps" in row else ""))
    return "\n".join(lines)


def main(argv=None):
    parser = argparse.ArgumentParser(prog="leanbeagle", description=__doc__.split("\n")[0])
    parser.add_argument("old", help="git revision to start from, such as the deployed commit")
    parser.add_argument("new", nargs="?", default="HEAD", help="git revision to compare with (default: HEAD)")
    parser.add_argument("-C", "--repo", default=".", help="path of the git repository")
    parser.add_argument("--pages", action="append", metavar="GLOB",
                        help="which files hold promises (default: */Audit/*.lean); may be repeated")
    parser.add_argument("--format", choices=("text", "md", "json"), default="text")
    parser.add_argument("--link", metavar="URL", help="repository URL for links in Markdown")
    parser.add_argument("--width", type=int, default=400, help="longest comment to print in Markdown")
    parser.add_argument("--fail-on", default="", metavar="KINDS",
                        help="exit with 1 if there is one of these, comma separated: removed, statement, words, "
                             "comment, renamed, added, reading, cited")
    parser.add_argument("--version", action="version", version=__version__)
    args = parser.parse_args(argv)

    kinds = [k.strip() for k in args.fail_on.split(",") if k.strip()]
    unknown = set(kinds) - {key for key, _, _ in TITLES} - {"cited", "reading"}
    if unknown:
        parser.error("--fail-on does not know " + ", ".join(sorted(unknown)))
    patterns = args.pages or ["*/Audit/*.lean", "Audit/*.lean"]
    for rev in (args.old, args.new):
        if rev.startswith("-"):
            parser.error("a revision cannot start with '-'")
    old, new = Pages(args.repo, args.old, patterns), Pages(args.repo, args.new, patterns)
    if not old.promises() and not new.promises():
        raise SystemExit("leanbeagle: no promise found. A promise is a `def … : Prop` without parameters in a file that "
                         "--pages selects: " + ", ".join(patterns))
    report = compare(old, new, list(new.cited()))
    if args.format == "json":
        json.dump({"old": old.sha, "new": new.sha, "pages": patterns, **report}, sys.stdout, indent=1,
                  ensure_ascii=False)
        print()
    elif args.format == "md":
        print(markdown(report, old, new, (args.link or "").rstrip("/"), args.width), end="")
    else:
        print(terminal(report, old, new))
    return int(any(report[k] for k in kinds))


if __name__ == "__main__":
    sys.exit(main())
