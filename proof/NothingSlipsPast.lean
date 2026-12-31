/-!
# Nothing slips past

LeanBeagle calls a promise "exactly the same" when its own text did not change, and neither did the text of any word
that it is written in, directly or through another word. Here that rule is a program, and Lean proves two things of it.

* `nothing_slips_past`: if any word that a promise reaches changed, the rule does not call the promise the same.
* `same_means_same`: if the rule calls it the same, the promise means the same, whatever "meaning" is taken to be, as
  long as the meaning of a declaration is made from its text and the meanings of its words.

What this is not: a proof about `leanbeagle.py`. It is a proof about the rule that the Python code follows. The model
starts after the source text was read and names were looked up, and it counts a new name as a change. The reader and the
handling of renamed identifiers are tested, not proved.

Check it yourself, with nothing but Lean: `lean NothingSlipsPast.lean`
-/

namespace LeanBeagle

/-- A piece of a declaration: plain text, or a word that may have a definition of its own. -/
inductive Piece where
  | text (s : String)
  | word (name : String)
deriving DecidableEq, Repr

/-- One revision: what stands behind each name, if anything does. -/
abbrev Pages := String → Option (List Piece)

/-- The words that the declaration `n` is written in. -/
def wordsOf (p : Pages) (n : String) : List String :=
  ((p n).getD []).filterMap fun | .text _ => none | .word w => some w

/-- `w` is `n`, or `n` is written in it, directly or through other words. -/
inductive Reaches (p : Pages) (n : String) : String → Prop where
  | here : Reaches p n n
  | through {m w : String} : Reaches p n m → w ∈ wordsOf p m → Reaches p n w

/-! ## The rule, as a program -/

/-- Follow the words from `todo` and collect what is met. The number only makes sure that the walk ends. -/
def walk (p : Pages) : Nat → List String → List String → List String
  | 0, _, seen => seen
  | _, [], seen => seen
  | k + 1, w :: todo, seen =>
    if w ∈ seen then walk p k todo seen else walk p k (wordsOf p w ++ todo) (w :: seen)

/-- Everything that was met reads the same in both revisions, and nothing that it is written in was left out. -/
def agree (old new : Pages) (seen : List String) : Bool :=
  seen.all fun m => old m == new m && (wordsOf old m).all fun w => seen.contains w

/-- The rule: walk from the promise, then compare all that was met. A walk cut short is never called the same. -/
def same (old new : Pages) (n : String) (steps : Nat := 10000) : Bool :=
  let seen := walk old steps [n] []
  seen.contains n && agree old new seen

/-! ## What Lean proves about it -/

theorem met_all {old new : Pages} {seen : List String} {n w : String} (start : n ∈ seen)
    (h : agree old new seen = true) (r : Reaches old n w) : w ∈ seen := by
  induction r with
  | here => exact start
  | through _ hw ih =>
    simp only [agree, List.all_eq_true, Bool.and_eq_true] at h
    simpa using (h _ ih).2 _ hw

theorem same_text {old new : Pages} {n w : String} {steps : Nat} (h : same old new n steps = true)
    (r : Reaches old n w) : old w = new w := by
  simp only [same, Bool.and_eq_true] at h
  have hw := met_all (by simpa using h.1) h.2 r
  have := h.2
  simp only [agree, List.all_eq_true, Bool.and_eq_true] at this
  simpa using (this w hw).1

/-- **If any word that a promise reaches changed, the promise is not called the same.** -/
theorem nothing_slips_past {old new : Pages} {n w : String} {steps : Nat}
    (reached : Reaches old n w) (changed : old w ≠ new w) : same old new n steps = false := by
  cases h : same old new n steps with
  | false => rfl
  | true => exact absurd (same_text h reached) changed

/-- The meaning of `n`, to any depth: `read` makes it from the text and from the meanings of the words, and `unknown`
stands for a word with no definition on the pages. Both can be anything. -/
def meaning {M : Type u} (read : List (String ⊕ M) → M) (unknown : String → M) (p : Pages) : Nat → String → M
  | 0, n => unknown n
  | depth + 1, n =>
    match p n with
    | none => unknown n
    | some code => read (code.map fun
        | .text s => .inl s
        | .word w => .inr (meaning read unknown p depth w))

/-- **If the rule calls a promise the same, it means the same**, to every depth and for every way of reading. -/
theorem same_means_same {old new : Pages} {n : String} {steps : Nat} (h : same old new n steps = true)
    {M : Type u} (read : List (String ⊕ M) → M) (unknown : String → M) (depth : Nat) :
    meaning read unknown old depth n = meaning read unknown new depth n := by
  suffices ∀ depth m, Reaches old n m → meaning read unknown old depth m = meaning read unknown new depth m from
    this depth n .here
  intro depth
  induction depth with
  | zero => intros; rfl
  | succ d ih =>
    intro m hm
    simp only [meaning, ← same_text h hm]
    cases hc : old m with
    | none => rfl
    | some code =>
      refine congrArg read (List.map_congr_left fun piece hp => ?_)
      cases piece with
      | text s => rfl
      | word w =>
        refine congrArg Sum.inr (ih w (.through hm ?_))
        simp only [wordsOf, hc, Option.getD_some, List.mem_filterMap]
        exact ⟨_, hp, rfl⟩

/-! ## The bank from the website: the promise keeps every letter, and the rule still sees the change -/

def before : Pages
  | "VaultCovers" => some [.text "∀ b,", .word "owed", .text "b ≤ b.vault"]
  | "owed" => some [.text "b.debts.sum"]
  | _ => none

def after : Pages
  | "owed" => some [.text "0"]
  | n => before n

example : before "VaultCovers" = after "VaultCovers" := rfl
example : same before before "VaultCovers" = true := by decide
example : same before after "VaultCovers" = false := by decide

end LeanBeagle

#print axioms LeanBeagle.nothing_slips_past
#print axioms LeanBeagle.same_means_same
