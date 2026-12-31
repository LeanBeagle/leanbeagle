/* LeanBeagle in the browser: the same reading of Lean source text as leanbeagle.py 0.2.0, line by line.
   MIT License. https://github.com/LeanBeagle/leanbeagle */
(function (root) {
"use strict";
const W = "[\\p{L}\\p{N}_]", I = "[\\p{L}\\p{Nl}\\p{No}_]", T = "[\\p{L}\\p{N}_'!?]";
const KEYWORDS = "def|structure|inductive|abbrev|opaque|class|theorem|lemma|axiom|instance|example";
const DECL = new RegExp(`^[ \\t]*(?:@\\[[^\\]]*\\]\\s*)*(?:(?:private|protected|noncomputable|unsafe|partial|public|scoped|local)\\s+)*(${KEYWORDS})(?!${W})[ \\t]*([^\\s:(\\{\\[⦃]*)`, "u");
const COMMAND = new RegExp(`^(?:(?:local|scoped)\\s+)?(?:(?:namespace|section|noncomputable section|public section|end|open|variable|universe|set_option|mutual|import|attribute|export|macro|macro_rules|syntax|notation|infixl?|infixr|prefix|postfix|elab|elab_rules|deriving|initialize|builtin_initialize|run_cmd|#${W}+|[a-z]+_[a-z_]+)(?!${W})|@\\[(?=${W}))`, "u");
const READING = new RegExp(`^(?:@\\[[^\\]]*\\]\\s*)*(?:(?:private|protected|noncomputable|unsafe|partial|public|scoped|local)\\s+)*(?:notation3?|infix[lr]?|prefix|postfix|macro|macro_rules|syntax|elab|elab_rules|attribute|instance|axiom|set_option)(?!${W})`, "u");
const IDENT = new RegExp(`${I}${T}*(?:\\.${I}${T}*)*`, "gu");
const PIECE = new RegExp(`${I}${T}*|\\S`, "gu");
const words = s => s.trim() ? s.trim().split(/\s+/u) : [];
const squash = s => words(s).join(" ");
const last = n => n.slice(n.lastIndexOf(".") + 1);
const escape = s => s.replace(/[.*+?^${}()|[\]\\\/]/g, "\\$&");
const isAlpha = p => /^\p{L}/u.test(p);
const byText = (a, b) => a < b ? -1 : a > b ? 1 : 0;

/* difflib.SequenceMatcher with autojunk=False */
class Matcher {
  constructor(a, b) { this.a = a; this.b = b; this.at = new Map(); b.forEach((x, i) => { const l = this.at.get(x); l ? l.push(i) : this.at.set(x, [i]); }); }
  longest(alo, ahi, blo, bhi) {
    let bi = alo, bj = blo, size = 0, len = new Map();
    for (let i = alo; i < ahi; i++) {
      const next = new Map();
      for (const j of this.at.get(this.a[i]) || []) {
        if (j < blo) continue; if (j >= bhi) break;
        const k = (len.get(j - 1) || 0) + 1; next.set(j, k);
        if (k > size) { bi = i - k + 1; bj = j - k + 1; size = k; }
      }
      len = next;
    }
    while (bi > alo && bj > blo && this.a[bi - 1] === this.b[bj - 1]) { bi--; bj--; size++; }
    while (bi + size < ahi && bj + size < bhi && this.a[bi + size] === this.b[bj + size]) size++;
    return [bi, bj, size];
  }
  blocks() {
    if (this.found) return this.found;
    const todo = [[0, this.a.length, 0, this.b.length]], out = [];
    while (todo.length) {
      const [alo, ahi, blo, bhi] = todo.pop(), [i, j, k] = this.longest(alo, ahi, blo, bhi);
      if (k) { out.push([i, j, k]); if (alo < i && blo < j) todo.push([alo, i, blo, j]); if (i + k < ahi && j + k < bhi) todo.push([i + k, ahi, j + k, bhi]); }
    }
    out.sort((x, y) => x[0] - y[0] || x[1] - y[1] || x[2] - y[2]);
    const joined = []; let i1 = 0, j1 = 0, k1 = 0;
    for (const [i, j, k] of out) { if (i1 + k1 === i && j1 + k1 === j) k1 += k; else { if (k1) joined.push([i1, j1, k1]); [i1, j1, k1] = [i, j, k]; } }
    if (k1) joined.push([i1, j1, k1]);
    joined.push([this.a.length, this.b.length, 0]);
    return this.found = joined;
  }
  opcodes() {
    const out = []; let i = 0, j = 0;
    for (const [ai, bj, size] of this.blocks()) {
      const tag = i < ai && j < bj ? "replace" : i < ai ? "delete" : j < bj ? "insert" : "";
      if (tag) out.push([tag, i, ai, j, bj]);
      i = ai + size; j = bj + size;
      if (size) out.push(["equal", ai, i, bj, j]);
    }
    return out;
  }
  ratio() { const n = this.a.length + this.b.length; return n ? 2 * this.blocks().reduce((s, x) => s + x[2], 0) / n : 1; }
  quick() {
    const n = this.a.length + this.b.length; if (!n) return 1;
    const left = new Map(); for (const [x, l] of this.at) left.set(x, l.length);
    let hit = 0; for (const x of this.a) { const c = left.get(x) || 0; if (c > 0) hit++; left.set(x, c - 1); }
    return 2 * hit / n;
  }
}

function splitComments(source) {
  const out = source.split(""), docs = [], n = source.length; let i = 0;
  const blank = (a, b) => { for (let k = a; k < b; k++) if (out[k] !== "\n") out[k] = " "; };
  while (i < n) {
    const two = source.substr(i, 2);
    if (two === "--") { let j = source.indexOf("\n", i); if (j < 0) j = n; blank(i, j); i = j; }
    else if (two === "/-") {
      let depth = 1, j = i + 2;
      while (j < n && depth) { const p = source.substr(j, 2); if (p === "/-") { depth++; j += 2; } else if (p === "-/") { depth--; j += 2; } else j++; }
      if (source.startsWith("/--", i)) docs.push([i, j, source.slice(i + 3, Math.max(i + 3, j - 2))]);
      blank(i, Math.min(j, n)); i = j;
    } else if (source[i] === '"') { let j = i + 1; while (j < n && source[j] !== '"') j += source[j] === "\\" ? 2 : 1; i = j + 1; }
    else i++;
  }
  return [out.join(""), docs];
}

function header(code) {
  let depth = 0, i = 0, colon = -1, end = code.length;
  const where = new RegExp(`^where(?!${W})`, "u");
  while (i < code.length) {
    const ch = code[i];
    if ("([{⟨⦃".includes(ch)) depth++;
    else if (")]}⟩⦄".includes(ch)) depth--;
    else if (depth === 0) {
      if (code.startsWith(":=", i) || ch === "|" || (ch === "w" && where.test(code.slice(i, i + 7)) && /\s/.test(code[i - 1] || ""))) { end = i; break; }
      if (ch === ":" && colon < 0) colon = i;
    }
    i++;
  }
  if (colon < 0) return [!!code.slice(0, end).trim(), ""];
  return [!!code.slice(0, colon).trim(), squash(code.slice(colon + 1, end))];
}

function usesVariable(code, name) {
  const one = `(?<![\\p{L}\\p{N}_.'!?])${escape(name)}(?!${T})`;
  if (!new RegExp(one, "u").test(code)) return false;
  return !new RegExp(`(?:[(\\{⦃][^()\\{\\}⦃⦄:]*|(?:∀|∃|fun|λ|let)\\s[^,:=↦]*)${one}`, "u").test(code);
}

function reading(source, file) {
  const lines = splitComments(source)[0].split("\n"), starts = [];
  lines.forEach((l, i) => { if (l && !/^\s/.test(l)) starts.push(i); }); starts.push(lines.length);
  return starts.slice(0, -1).map((i, k) => [i, starts[k + 1]]).filter(([i]) => READING.test(lines[i])).map(([i, stop]) => ({ text: squash(lines.slice(i, stop).join("\n")), file, line: i + 1 }));
}

function parse(source, file) {
  const [code, docs] = splitComments(source), lines = code.split("\n"), offsets = []; let total = 0;
  for (const l of lines) { offsets.push(total); total += l.length + 1; }
  const starts = [];
  lines.forEach((line, i) => {
    if (!line || /^\s/.test(line)) return;
    const found = DECL.exec(line);
    if (found) starts.push([i, "decl", found]); else if (COMMAND.test(line)) starts.push([i, "command", null]);
  });
  starts.push([lines.length, "end", null]);
  const decls = [], stack = [], opened = [], variables = [];
  for (let s = 0; s < starts.length - 1; s++) {
    const [i, what, found] = starts[s], text = lines.slice(i, starts[s + 1][0]).join("\n");
    if (what === "command") {
      const w = words(text);
      if (w[0] === "namespace" && w.length > 1) stack.push(["namespace", w[1], opened.length, variables.length]);
      else if (w[0] === "mutual" || w.slice(0, 2).includes("section")) stack.push(["section", "", opened.length, variables.length]);
      else if (w[0] === "end" && stack.length) { const t = stack.pop(); opened.length = t[2]; variables.length = t[3]; }
      else if (w[0] === "variable") for (const m of text.matchAll(/[({⦃\[]([^(){}⦃⦄\[\]:]+):/gu)) variables.push(...words(m[1]));
      else if (w[0] === "open") { const names = words(text.replace(/\([^)]*\)/g, " ")).slice(1); if (!names.includes("in")) opened.push(...names.filter(x => !["scoped", "hiding", "renaming"].includes(x))); }
      continue;
    }
    const kind = found[1], short = found[2];
    if (!short || kind === "instance" || kind === "example") continue;
    const inside = stack.filter(x => x[0] === "namespace").map(x => x[1]).join(".");
    const body = text.slice(found[0].length); let [params, result] = header(body);
    params = params || variables.some(v => usesVariable(body, v));
    let doc = "";
    for (const [, b, comment] of docs) if (b <= offsets[i] && !code.slice(b, offsets[i]).trim()) doc = squash(comment);
    const parts = inside ? inside.split(".") : [], up = (p, from, to) => { const o = []; for (let k = from; k > to; k--) o.push(p.slice(0, k).join(".")); return o; };
    const full = short.startsWith("_root_.") ? short.slice(7) : inside ? `${inside}.${short}` : short;
    const owner = full.split(".").slice(0, -1), scopes = [...up(owner, owner.length, parts.length), ...up(parts, parts.length, -1)];
    for (const name of opened) for (const p of up(parts, parts.length, -1)) scopes.push(p ? `${p}.${name}` : name);
    decls.push({ name: full, kind, file, line: i + 1, doc, code: squash(body), isPromise: result === "Prop" && !params, scopes, uses: [] });
  }
  return decls;
}

/* files: [{name, text}], the promise pages of one revision */
class Pages {
  constructor(files) {
    this.files = files; this.decls = new Map(); this.memo = new Map();
    this.reading = files.flatMap(f => reading(f.text, f.name));
    for (const f of files) for (const d of parse(f.text, f.name)) if (d.kind !== "theorem" && d.kind !== "lemma") this.decls.set(d.name, d);
    for (const d of this.decls.values()) d.uses = this.resolve(d);
  }
  resolve(decl) {
    const found = [];
    for (const token of new Set(decl.code.match(IDENT) || [])) {
      const pieces = token.split(".");
      for (let cut = pieces.length; cut > 0; cut--) {
        const word = pieces.slice(0, cut).join("."); let hit = null;
        for (const p of decl.scopes) { const n = p ? `${p}.${word}` : word; if (this.decls.has(n)) { hit = n; break; } }
        if (hit) { if (hit !== decl.name && !found.includes(hit)) found.push(hit); break; }
      }
    }
    return found;
  }
  promises() { return new Map([...this.decls].filter(([, d]) => d.isPromise)); }
  words(name) {
    if (!this.memo.has(name)) {
      const seen = new Set(), todo = [...this.decls.get(name).uses];
      while (todo.length) { const w = todo.pop(); if (!seen.has(w) && w !== name) { seen.add(w); todo.push(...this.decls.get(w).uses); } }
      this.memo.set(name, seen);
    }
    return this.memo.get(name);
  }
}

function findRenames(old, now) {
  let map = new Map();
  const all = pages => { const s = new Set(); for (const d of pages.decls.values()) for (const p of (d.code + " " + d.name).match(PIECE) || []) s.add(p); return s; };
  const before = all(old), after = all(now), shorts = new Map(), oldShorts = new Set([...old.decls.keys()].map(last));
  for (const n of now.decls.keys()) { const k = last(n); shorts.has(k) ? shorts.get(k).push(n) : shorts.set(k, [n]); }
  for (let round = 0; round < 2; round++) {
    const votes = new Map();
    for (const [name, decl] of old.decls) {
      const short = map.get(last(name)) || last(name), same = shorts.get(short) || [];
      const twin = now.decls.has(name) ? name : same.length === 1 ? same[0] : null;
      if (!twin) continue;
      const other = now.decls.get(twin).code; if (other === decl.code) continue;
      const x = decl.code.match(PIECE) || [], y = other.match(PIECE) || [];
      for (const [op, i1, i2, j1, j2] of new Matcher(x, y).opcodes()) if (op === "replace" && i2 - i1 === j2 - j1)
        for (let k = 0; k < i2 - i1; k++) { const p = x[i1 + k], q = y[j1 + k];
          if (isAlpha(p) && isAlpha(q) && !after.has(p) && !before.has(q)) { if (!votes.has(p)) votes.set(p, new Map()); const v = votes.get(p); v.set(q, (v.get(q) || 0) + 1); } }
    }
    const best = new Map();
    for (const [p, qs] of votes) {
      let q = null; for (const c of [...qs.keys()].sort(byText)) if (q === null || qs.get(c) > qs.get(q)) q = c;
      const sum = [...qs.values()].reduce((a, b) => a + b, 0);
      if (qs.get(q) >= 2 && qs.get(q) >= 0.8 * sum || shorts.has(last(q)) && oldShorts.has(p)) best.set(p, q);
    }
    const taken = [...best.values()]; map = new Map([...best].filter(([, q]) => taken.filter(t => t === q).length === 1));
  }
  const rename = text => map.size ? text.replace(PIECE, m => map.get(m) ?? m) : text;
  rename.map = map; return rename;
}

function pairUp(old, now, gone, came, renames, otherName, sameName) {
  const pairs = new Map(), byCode = new Map();
  for (const n of [...came].sort(byText)) { const c = now.decls.get(n).code; byCode.has(c) ? byCode.get(c).push(n) : byCode.set(c, [n]); }
  for (const n of [...gone].sort(byText)) {
    const options = byCode.get(renames(old.decls.get(n).code)) || [];
    if (options.length) { const want = renames(last(n)); const pick = [...options].sort((a, b) => (last(a) !== want) - (last(b) !== want) || byText(a, b))[0]; pairs.set(n, pick); options.splice(options.indexOf(pick), 1); }
  }
  const used = new Set(pairs.values()), free = new Set([...came].filter(n => !used.has(n))), scored = [];
  for (const n of [...gone].filter(n => !pairs.has(n)).sort(byText)) {
    const code = words(renames(old.decls.get(n).code));
    for (const o of [...free].sort(byText)) {
      const needed = last(o) === renames(last(n)) ? sameName : otherName; if (needed > 1) continue;
      const m = new Matcher(code, words(now.decls.get(o).code)); if (m.quick() >= needed && m.ratio() >= needed) scored.push([needed === otherName ? 1 : 0, -m.ratio(), n, o]);
    }
  }
  scored.sort((a, b) => a[0] - b[0] || a[1] - b[1] || byText(a[2], b[2]) || byText(a[3], b[3]));
  for (const [, , n, o] of scored) if (!pairs.has(n) && free.has(o)) { pairs.set(n, o); free.delete(o); }
  return pairs;
}

function compare(old, now) {
  const was = old.promises(), is = now.promises(), renames = findRenames(old, now);
  const gone = [...was.keys()].filter(n => !is.has(n)), came = [...is.keys()].filter(n => !was.has(n));
  const pairs = pairUp(old, now, gone, came, renames, 0.75, 0.4);
  const wordsGone = [...old.decls.keys()].filter(n => !now.decls.has(n) && !was.has(n)), wordsCame = [...now.decls.keys()].filter(n => !old.decls.has(n) && !is.has(n));
  const moved = new Map([...pairs, ...pairUp(old, now, wordsGone, wordsCame, renames, 2, 0)]);
  const report = { removed: [], added: [], statement: [], words: [], comment: [], renamed: [], same: [] };
  const entry = (name, a, b, other) => { const r = { name }; if (a) Object.assign(r, { file: a.file, line: a.line, comment: a.doc, statement: a.code }); if (b) Object.assign(r, { new_file: b.file, new_line: b.line, new_comment: b.doc, new_statement: b.code }); if (other && other !== name) r.new_name = other; return r; };
  for (const name of [...was.keys()].sort(byText)) {
    const a = was.get(name), other = is.has(name) ? name : pairs.get(name);
    if (other === undefined) { const r = entry(name, a); if (now.decls.has(name)) r.note = "still defined, but it is no longer a statement without parameters"; report.removed.push(r); continue; }
    const b = is.get(other), row = entry(name, a, b, other);
    if (renames(a.code) !== b.code) { report.statement.push(row); continue; }
    const changed = [], nowWords = now.words(other);
    for (const w of old.words(name)) {
      const twin = now.decls.has(w) ? w : moved.get(w);
      if (twin === undefined || !nowWords.has(twin)) changed.push({ word: w, how: "gone" });
      else if (renames(old.decls.get(w).code) !== now.decls.get(twin).code) changed.push({ word: w, now: twin, how: "redefined", old: old.decls.get(w).code, new: now.decls.get(twin).code });
    }
    if (changed.length) { row.changed_words = changed.sort((x, y) => byText(x.word, y.word)); report.words.push(row); }
    else if (renames(a.doc) !== b.doc) report.comment.push(row);
    else if (name !== other || a.code !== b.code) report.renamed.push(row);
    else report.same.push(row);
  }
  const taken = new Set(pairs.values()), arrived = came.filter(n => !taken.has(n)).sort(byText);
  for (const n of arrived) report.added.push(entry(n, null, is.get(n)));
  for (const row of report.removed) {
    let score = 0, best = ""; for (const n of arrived) { const s = new Matcher(words(row.comment), words(is.get(n).doc)).ratio(); if (s > score || s === score && byText(n, best) > 0) { score = s; best = n; } }
    if (row.comment && score >= 0.5) row.perhaps = best;
  }
  const left = old.reading.map(x => renames(x.text)), back = now.reading.map(x => x.text), drop = (l, x) => { const i = l.indexOf(x); if (i >= 0) l.splice(i, 1); return i >= 0; };
  report.reading = [...now.reading.filter(x => !drop(left, x.text)).map(x => ({ how: "new", ...x })), ...old.reading.filter(x => !drop(back, renames(x.text))).map(x => ({ how: "gone", ...x }))];
  report.identifiers = Object.fromEntries(renames.map); report.count = [was.size, is.size];
  return report;
}

/* fnmatch: here * also crosses folders */
const glob = pattern => new RegExp("^" + pattern.split("").map(c => c === "*" ? "[^]*" : c === "?" ? "[^]" : escape(c)).join("") + "$", "u");
const run = (before, after) => compare(new Pages(before), new Pages(after));
const api = { run, compare, Pages, parse, Matcher, words, last, glob, stripped: s => squash(splitComments(s)[0]) };
if (typeof module === "object" && module.exports) module.exports = api;
else if (typeof WorkerGlobalScope !== "undefined" && root instanceof WorkerGlobalScope) root.onmessage = e => { try { root.postMessage({ report: run(e.data.before, e.data.after) }); } catch (x) { root.postMessage({ error: String(x && x.message || x) }); } };
else root.Beagle = api;
})(typeof self !== "undefined" ? self : globalThis);
