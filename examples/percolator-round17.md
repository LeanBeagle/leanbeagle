# What is still promised?

`54c7ebe6` → `e0653a79`: 516 promises on 85 pages, then 553 on 91.

| | Promises |
|---|---:|
| No longer promised | 1 |
| Statement changed | 55 |
| Same statement, other meaning | 65 |
| New promise | 38 |
| Only the English changed | 31 |
| Only names changed | 46 |
| Exactly the same | 318 |
| Commands that can change how a page is read | 9 |
| Names that the docs still cite and no Lean file has | 1 |

Read from the source text. This is not a proof and not an audit: it tells a reader where to look.

## Cited in the docs, gone from the code (1)

- [AUDIT.md:212](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/AUDIT.md#L212) cites `ClosesExactlyTheBroke`, which was `Percolator.Core.Audit.PortfolioText.ClosesExactlyTheBroke`

## Can change how a page is read (9)

Notation, macros, attributes, instances, options and axioms that are new or gone. One of these can give a promise another meaning, or prove it, without touching its text.

- new: `instance (c : Chain) (m : Rec.Market) : Decidable (Young c m) := by unfold Young infer_instance` ([Percolator/Core/Audit/Exit.lean:57](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Core/Audit/Exit.lean#L57))
- new: `instance (step fee margin : Nat) : Decidable (CoversFiveMoves step fee margin) := by unfold CoversFiveMoves; infer_instance` ([Percolator/Core/Audit/Positions.lean:15](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Core/Audit/Positions.lean#L15))
- new: `set_option autoImplicit false` ([Percolator/Reward/Audit/ClaimQuote.lean:31](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Reward/Audit/ClaimQuote.lean#L31))
- new: `set_option autoImplicit false` ([Percolator/Reward/Audit/EveryBidderPaid.lean:24](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Reward/Audit/EveryBidderPaid.lean#L24))
- new: `set_option autoImplicit false` ([Percolator/Reward/Audit/History.lean:24](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Reward/Audit/History.lean#L24))
- new: `set_option autoImplicit false` ([Percolator/Reward/Audit/Program.lean:9](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Reward/Audit/Program.lean#L9))
- new: `set_option autoImplicit false` ([Percolator/Reward/Audit/SettleEpoch.lean:41](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Reward/Audit/SettleEpoch.lean#L41))
- new: `instance (d : Call) : Decidable d.live := by unfold Call.live infer_instance` ([Percolator/Reward/Audit/StartEpoch.lean:47](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Reward/Audit/StartEpoch.lean#L47))
- new: `set_option autoImplicit false` ([Percolator/Reward/Audit/SubmitBid.lean:26](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Reward/Audit/SubmitBid.lean#L26))

## No longer promised (1)

In the old revision, and no statement like it in the new one.

- **`Percolator.Core.Audit.PortfolioText.ClosesExactlyTheBroke`** ([Percolator/Core/Audit/Portfolio.lean:195](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Core/Audit/Portfolio.lean#L195))
  - 11. Op 12 closes exactly the broke positions, all of them in one call. It is refused if none is broke. Of a closed position nothing is left, and I have no free money left either. So a position becomes bad debt only if its unpaid gain, its own locked money and my free money cannot pay its loss, after my free money has paid what my positions in older markets still owed. WARNING: because older marke…
  - Perhaps replaced by `Percolator.Core.Audit.PortfolioText.ClosesExactlyWhatGoes`: its comment is similar.

## Statement changed (55)

The promise is still there and says something else. Stronger or weaker is for a human to judge.

- **`Percolator.Audit.Keepers.NobodyIsNamed`** ([Percolator/Audit/Keepers.lean:57](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Audit/Keepers.lean#L57) → [Percolator/Audit/Keepers.lean:59](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Audit/Keepers.lean#L59))
  - What these calls ask is asked of the accounts; no condition names the caller (a takeover names the taker).

  ```diff
  - PayIn.Works ∧ Reward.Audit.SettleEpoch.Works ∧ Reward.Audit.StartEpoch.Works ∧ Oracles.Audit.AdapterRecord.WhoCan ∧ Oracles.Audit.AdapterCrank.WhoCan ∧ Oracles.Audit.EwmaCrank.WhoCan ∧ Insurance.Audit.InitPoolCall.OnlyAndAlwaysIfAllowed
  + PayIn.Works ∧ Reward.Audit.SettleEpoch.Works ∧ Reward.Audit.StartEpoch.Works ∧ Reward.Audit.Collect.Works ∧ Oracles.Audit.AdapterRecord.WhoCan ∧ Oracles.Audit.AdapterCrank.WhoCan ∧ Oracles.Audit.EwmaCrank.WhoCan ∧ BufferPools.Audit.InitPoolCall.OnlyAndAlwaysIfAllowed
  ```

- **`Percolator.Audit.Keepers.OnlyTheirAccounts`** ([Percolator/Audit/Keepers.lean:64](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Audit/Keepers.lean#L64) → [Percolator/Audit/Keepers.lean:66](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Audit/Keepers.lean#L66))
  - Each of these calls changes only the accounts that it is about.

  ```diff
  - TakeoverText.OnlyTheseAccounts ∧ Reward.Audit.SettleEpoch.NothingElseChanges ∧ Reward.Audit.StartEpoch.NothingElseChanges ∧ Oracles.Audit.AdapterRecord.NothingElse ∧ Oracles.Audit.AdapterCrank.NothingElse ∧ Oracles.Audit.EwmaCrank.NothingElse ∧ PayIn.GoalGetsIt ∧ Insurance.Audit.InitPoolCall.PayerPaysTheRent
  + TakeoverText.OnlyTheseAccounts ∧ Reward.Audit.SettleEpoch.NothingElseChanges ∧ Reward.Audit.StartEpoch.NothingElseChanges ∧ Reward.Audit.Collect.NothingElseChanges ∧ Oracles.Audit.AdapterRecord.NothingElse ∧ Oracles.Audit.AdapterCrank.NothingElse ∧ Oracles.Audit.EwmaCrank.NothingElse ∧ PayIn.GoalGetsIt ∧ BufferPools.Audit.InitPoolCall.PayerPaysTheRent
  ```

- **`Percolator.Core.Audit.Cranks.WindDown.Effect`** ([Percolator/Core/Audit/Cranks.lean:188](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Core/Audit/Cranks.lean#L188) → [Percolator/Core/Audit/Cranks.lean:188](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Core/Audit/Cranks.lean#L188))

  ```diff
  - = { d.mkt.before with status := STATUS_WINDDOWN } ∧ d.mkt.OnlyDataChanges ∧ MarketAt d.mkt.new
  + = { d.mkt.before with status := STATUS_WINDDOWN, windDownSlot := d.c.slot } ∧ d.mkt.OnlyDataChanges ∧ MarketAt d.mkt.new
  ```

- **`Percolator.Core.Audit.CreateMarket.ExactlyAsAsked`** ([Percolator/Core/Audit/CreateMarket.lean:94](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Core/Audit/CreateMarket.lean#L94) → [Percolator/Core/Audit/CreateMarket.lean:90](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Core/Audit/CreateMarket.lean#L90))
  - 2. The new market is exactly what you asked for, with the next number of the dex. Every field is listed here; the others are 0: it has no price, and nobody has a position in it. The oracle can give the first price from the next slot on (Op 4), and no step limits it. If no price comes for `maxStaleness` slots, anybody can wind the market down.

  ```diff
  - maxFrontBps := d.terms.maxFrontBps.toUInt16 rewardRecipient := d.terms.rewardRecipient, insuranceAuth := d.terms.insuranceAuth bufferAuth := d.terms.bufferAuth kLong := K_ZERO, kShort := K_ZERO,
  + maxFrontBps := d.terms.maxFrontBps.toUInt16 rewardRecipient := d.terms.rewardRecipient, crossMarginBufferAuth := d.terms.crossMarginBufferAuth bankruptcyBufferAuth := d.terms.bankruptcyBufferAuth, minBankruptcyBufferBps := d.terms.minBankruptcyBufferBps kLong := K_ZERO, kShort := K_ZERO,
  ```

- **`Percolator.Core.Audit.Exit.EverybodyCanLeave`** ([Percolator/Core/Audit/Exit.lean:199](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Core/Audit/Exit.lean#L199) → [Percolator/Core/Audit/Exit.lean:238](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Core/Audit/Exit.lean#L238))
  - **Everybody can take their money out at the same time.** Whatever anybody did before: take any portfolios of one DEX without an open position, in any order. If each owner signs one withdrawal of all their free money, every one of them succeeds, also the last. Each account gets exactly the free money of those who named it, the vault pays exactly that, no free and no locked money is left in these p…

  ```diff
  - portfolioAt c l.1 with capital := 0 }) ∧ ∀ k, k
  + portfolioAt c l.1 with capital := 0, bankrupt := if free c l.1 = 0 then (portfolioAt c l.1).bankrupt else 0 }) ∧ ∀ k, k
  ```

- **`Percolator.Core.Audit.Exit.EverybodyLeavesADeadMarket`** ([Percolator/Core/Audit/Exit.lean:223](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Core/Audit/Exit.lean#L223) → [Percolator/Core/Audit/Exit.lean:289](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Core/Audit/Exit.lean#L289))
  - **Everybody gets out of a dead market.** If the holders of a dead market hold no positions in other markets, then after calls that nobody has to sign (`NobodyStuckEver`, in the same two slots) all of them can take out all their money, each with one withdrawal, in any order, in the slot `later`. If no gain is cut (`NoGainCut`), all their money is then at least what they had, less `lossNow`, plus t…

  ```diff
  - List Pubkey) (into : Pubkey → Pubkey), DeadMarket dep c dex mkt → Holders c dep.progId dex mkt holders → (∀ p ∈ holders, ∀
  + List Pubkey) (into : Pubkey → Pubkey) (later : UInt64), DeadMarket dep c dex mkt → Holders c dep.progId dex mkt holders → c.slot ≤ later → (c.slot < later ∨ WoundDownBefore c mkt) → (∀ p ∈ holders, ∀
  - p => (p, into p) ∃ calls c₁ c', calls ≤ 2 + 3 * holders.length ∧ Unsigned dep.progId c calls c₁ ∧ Released c₁ dep.progId
  + p => (p, into p) ∃ first calls c₀ c₁ c', first ≤ 1 ∧ first + calls ≤ 2 + 3 * holders.length ∧ Unsigned dep.progId c first c₀ ∧ Unsigned dep.progId { c₀ with slot := later } calls c₁ ∧ Released c₁ dep.progId
  - holders → PaidOut c c₁ mkt holders) ∧ Leave dep.progId dex c₁ (asking c₁ leavers) c' ∧ c'.slot = c.slot ∧ ∀ p ∈ holders, positions
  + holders → PaidOut c c₁ mkt holders fun _ => 0) ∧ Leave dep.progId dex c₁ (asking c₁ leavers) c' ∧ c'.slot = later ∧ ∀ p ∈ holders, positions
  ```

- **`Percolator.Core.Audit.Exit.EverybodyLeavesTheDex`** ([Percolator/Core/Audit/Exit.lean:265](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Core/Audit/Exit.lean#L265) → [Percolator/Core/Audit/Exit.lean:334](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Core/Audit/Exit.lean#L334))
  - **Everybody gets out of a DEX whose markets are over**, also who has positions in several of them. First, calls that nobody has to sign resolve every market and close every position: now they start the wind-downs, at most one for each market, and everything else happens in any slot `later` (this one, if every wind-down started before it). Then each holder takes out all their money with one withdr…

  ```diff
  - List Pubkey) (into : Pubkey → Pubkey), Reached Percolator.Core.program dep c → DexOf
  + List Pubkey) (into : Pubkey → Pubkey) (later : UInt64), Reached Percolator.Core.program dep c → DexOf
  - dex) < 2 ^ 64) → let leavers := holders.map fun p => (p, into p) ∃ calls c₁ c', calls ≤ 2 * markets.length +
  + dex) < 2 ^ 64) → c.slot ≤ later → (c.slot < later ∨ ∀ m ∈ markets, (marketAt c m).status = STATUS_RESOLVED ∨ WoundDownBefore c m) → let leavers := holders.map fun p => (p, into p) ∃ first calls c₀ c₁ c', first ≤ markets.length ∧ first + calls ≤ 2 * markets.length +
  - * holders.length ∧ Unsigned dep.progId c calls c₁ ∧ (∀ m ∈
  + * holders.length ∧ Unsigned dep.progId c first c₀ ∧ Unsigned dep.progId { c₀ with slot := later } calls c₁ ∧ (∀ m ∈
  - c₁ leavers) c' ∧ c'.slot = c.slot ∧ ∀ p ∈ holders, positions
  + c₁ leavers) c' ∧ c'.slot = later ∧ ∀ p ∈ holders, positions
  ```

- **`Percolator.Core.Audit.Exit.MarketOpensAgain`** ([Percolator/Core/Audit/Exit.lean:136](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Core/Audit/Exit.lean#L136) → [Percolator/Core/Audit/Exit.lean:172](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Core/Audit/Exit.lean#L172))
  - **A market without contracts opens again.** While units are left with no contract behind them, no trade can open a position there. At most two calls per holder, in one slot, signed by nobody, clear these units, and positions can be opened again; or a loss on the way empties the bankruptcy buffer and the market winds down. No holder's money falls by more than `lossNow` and, if they are broke, `loc…

  ```diff
  - c' p + lossNow c p
  + c' p + lossNow c p + lockAtRisk c p
  ```

- **`Percolator.Core.Audit.Exit.NobodyStuckEver`** ([Percolator/Core/Audit/Exit.lean:93](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Core/Audit/Exit.lean#L93) → [Percolator/Core/Audit/Exit.lean:124](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Core/Audit/Exit.lean#L124))
  - **Nobody's money gets stuck, and this much of it is theirs.** At most `2 + 3 * holders.length` calls release a dead market: at most one now, which starts the wind-down, and the rest in any slot `later`. `later` may be this slot if the wind-down started before it. They need no trader's help: a trader can hand their position over in between, which adds a portfolio; nobody can open one. (A market wi…

  ```diff
  - mkt : Pubkey) (holders : List Pubkey), DeadMarket dep c dex mkt →
  + mkt : Pubkey) (holders : List Pubkey) (later : UInt64), DeadMarket dep c dex mkt →
  - c dep.progId dex mkt holders → (∀ p ∈ holders, OthersAreYoung c mkt p) → ∃ calls c', calls ≤ 2 + 3 * holders.length ∧ Unsigned dep.progId c calls c' ∧ Released c' dep.progId
  + c dep.progId dex mkt holders → c.slot ≤ later → (c.slot < later ∨ WoundDownBefore c mkt) → (∀ p ∈ holders, OthersAreYoung { c with slot := later } mkt p) → ∃ first calls c₀ c', first ≤ 1 ∧ first + calls ≤ 2 + 3 * holders.length ∧ Unsigned dep.progId c first c₀ ∧ Unsigned dep.progId { c₀ with slot := later } calls c' ∧ Released c' dep.progId
  - holders → PaidOut c c' mkt holders)
  + holders → PaidOut c c' mkt holders (lockAtRisk c))
  ```

- **`Percolator.Core.Audit.Exit.OwnExitEver`** ([Percolator/Core/Audit/Exit.lean:103](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Core/Audit/Exit.lean#L103) → [Percolator/Core/Audit/Exit.lean:139](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Core/Audit/Exit.lean#L139))
  - **My own way out** does not depend on anybody else: at most 3 calls close my position in the dead market and free its lock (wind down, then refresh, or Op 12 if I am broke, then close). My money falls by no more than `lossNow` and `lockAtRisk`, the second only if I am broke. My gain there stays booked for me, to be claimed once the market is resolved. WARNING: if I am broke, the middle call is Op…

  ```diff
  - c' p + lossNow c p ∧ (NoGainCut c mkt [p] →
  + c' p + lossNow c p + lockAtRisk c p ∧ (NoGainCut c mkt [p] →
  ```

- **`Percolator.Core.Audit.Headline.InsuranceFallsOnlyByItsKey`** → `Percolator.Core.Audit.Headline.CrossMarginBufferFallsOnlyByItsKey` ([Percolator/Core/Audit/Headline.lean:295](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Core/Audit/Headline.lean#L295) → [Percolator/Core/Audit/Headline.lean:331](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Core/Audit/Headline.lean#L331))
  - **4e.** That holds in every call. So over every history without the key's signature, as long as the market is not resolved, lying and lent cross-margin buffer together do not fall (`Proofs.CrossMarginTotal.crossMarginBufferStays_ever`). A history with a resolving in it compares nothing: what was still lent is written off there. A market can only be closed with nothing in it.

  ```diff
  - MarketOf c dep.progId dex k → InsuranceStays sg (marketAt c k) (marketAt c'
  + MarketOf c dep.progId dex k → CrossMarginBufferStays sg (marketAt c k) (marketAt c'
  ```

- **`Percolator.Core.Audit.Never.OnlyMeTakesOutAndNamesAMatcher`** ([Percolator/Core/Audit/Never.lean:94](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Core/Audit/Never.lean#L94) → [Percolator/Core/Audit/Never.lean:108](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Core/Audit/Never.lean#L108))
  - **3. Only I take my money out, and only I name who may trade for me.** Without my signature my portfolio stays, with its owner and its matcher, and no token leaves the vault for what it records. The one exception: a portfolio that a bankruptcy emptied may be closed by anybody, who keeps its rent (`CloseEmptied`). A matcher that I named trades for me without my signature. That is no withdrawal. So…

  ```diff
  - (portfolioAt c p).owner ∉ sg) → PortfolioOf c' dep.progId dex p ∧ OnlySums (portfolioAt c p) (portfolioAt c' p) ∧ (tokens c' (vaultOf c dex)
  + (portfolioAt c p).owner ∉ sg) → (Emptied c p ∧ (c'.acctOrEmpty p).data.size = 0) ∨ PortfolioOf c' dep.progId dex p ∧ OnlySums (portfolioAt c p) { portfolioAt c' p with bankrupt := (portfolioAt c p).bankrupt } ∧ (tokens c' (vaultOf c dex)
  ```

- **`Percolator.Core.Audit.PortfolioText.BooksOnlyTheResults`** ([Percolator/Core/Audit/Portfolio.lean:122](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Core/Audit/Portfolio.lean#L122) → [Percolator/Core/Audit/Portfolio.lean:147](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Core/Audit/Portfolio.lean#L147))
  - 3. My money changes by exactly what the prices did already, plus the losses that I could not pay. Only Op 12 takes more: what was left of the lock of a spent position. That is empty, or less than one price step of the position (sentence 11). Rounding is against me, by less than 0.000001 for each position.

  ```diff
  - sum (·.posPnl.toNat) ls worth r.h' r.mine' = worth r.h r.mine + (r.mine.map
  + sum (·.posPnl.toNat) ls worth r.h' r.mine' + sum r.forfeit r.mine = worth r.h r.mine + (r.mine.map
  ```

- **`Percolator.Core.Audit.PortfolioText.HeaderStays`** ([Percolator/Core/Audit/Portfolio.lean:145](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Core/Audit/Portfolio.lean#L145) → [Percolator/Core/Audit/Portfolio.lean:170](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Core/Audit/Portfolio.lean#L170))
  - 6. The rest of my portfolio stays: owner, dex and matcher. It is still a portfolio of this DEX, and the markets are still its markets. Op 12 marks it as bankrupt (`CloseEmptied`); the refresh leaves the mark.

  ```diff
  - r.isClose → r.Happened → OnlySums r.h r.h' ∧ PortfolioOf r.after r.pid r.dex.key r.portfolio.key
  + r.isClose → r.Happened → OnlySums r.h { r.h' with bankrupt := r.h.bankrupt } ∧ ((∃ l ∈ r.mine, r.Goes l) → r.h'.bankrupt = 1) ∧ ((∀ l ∈ r.mine, ¬ r.Goes l) → r.h'.bankrupt = r.h.bankrupt) ∧ PortfolioOf r.after r.pid r.dex.key r.portfolio.key
  ```

- **`Percolator.Core.Audit.PortfolioText.HealthyKeepsItsLock`** ([Percolator/Core/Audit/Portfolio.lean:201](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Core/Audit/Portfolio.lean#L201) → [Percolator/Core/Audit/Portfolio.lean:235](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Core/Audit/Portfolio.lean#L235))
  - 12. However large the losses of closed positions are, a healthy position keeps its lock, less its own loss and what its margin no longer needs. (Sentence 9: its units and its market stay too.)

  ```diff
  - l → ¬ r.Done l → ∃ l' ∈ r.mine', l'.marketId =
  + l → ¬ r.Done l → ¬ r.Spent l → ∃ l' ∈ r.mine', l'.marketId =
  ```

- **`Percolator.Core.Audit.PortfolioText.MarketMoney`** ([Percolator/Core/Audit/Portfolio.lean:158](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Core/Audit/Portfolio.lean#L158) → [Percolator/Core/Audit/Portfolio.lean:186](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Core/Audit/Portfolio.lean#L186))
  - 8. In each market, exactly this happens, in this order. (a) What I pay for my loss, and what the bankruptcy buffer pays for the part that I could not pay, first gives back lent cross-margin buffer. The rest goes to the pool. (b) If my gain is paid, the pool pays it. The cross-margin buffer is lent only for what the pool lacks. Nothing else moves.

  ```diff
  - l; let m' := marketAt r.after l.market; let fromBuffer := min (r.missing l) m.buffer.toNat let paidIn := r.loss l - r.missing l + fromBuffer let givenBack := min paidIn m.insFronted.toNat let pool := m.realizedPool.toNat + (paidIn
  + l; let m' := marketAt r.after l.market let fromBankruptcyBuffer := min (r.missing l) m.bankruptcyBuffer.toNat let paidIn := r.loss l - r.missing l + fromBankruptcyBuffer let givenBack := min paidIn m.crossMarginLent.toNat let pool := m.realizedPool.toNat + (paidIn
  - = pool - r.paid l ∧ m'.insurance.toNat + lent = m.insurance.toNat + givenBack ∧ m'.insFronted.toNat + givenBack = m.insFronted.toNat + lent ∧ m'.buffer.toNat + fromBuffer = m.buffer.toNat ∧ m'.totalPosPnl.toNat + l.posPnl.toNat = m.totalPosPnl.toNat
  + = pool - r.paid l ∧ m'.crossMarginBuffer.toNat + lent = m.crossMarginBuffer.toNat + givenBack ∧ m'.crossMarginLent.toNat + givenBack = m.crossMarginLent.toNat + lent ∧ (¬ r.Spent l → m'.bankruptcyBuffer.toNat + fromBankruptcyBuffer = m.bankruptcyBuffer.toNat) ∧ (r.Spent l → m'.bankruptcyBuffer.toNat = m.bankruptcyBuffer.toNat + r.kept l) ∧ m'.totalPosPnl.toNat + l.posPnl.toNat = m.totalPosPnl.toNat
  ```

- **`Percolator.Core.Audit.PortfolioText.OthersInTheMarket`** ([Percolator/Core/Audit/Portfolio.lean:215](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Core/Audit/Portfolio.lean#L215) → [Percolator/Core/Audit/Portfolio.lean:252](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Core/Audit/Portfolio.lean#L252))
  - 13. What the others in the market of a closed position notice. The bankruptcy buffer pays first (sentence 8). The rest is missing when the market pays its winners. The other side keeps its units, but in an active market its contracts fall by as many as were closed. **A bankruptcy ends a market only if its bankruptcy buffer is empty afterwards.** Then the market winds down, and only my side falls.…

  ```diff
  - r.Happened → ∀ l ∈ r.mine, r.Broke l → let m := r.m
  + r.Happened → ∀ l ∈ r.mine, r.Goes l → let m := r.m
  - if long then m'.rawBasisShort else m'.rawBasisLong OnlyMoneyAndSides m m' ∧ m'.activeLegs.toNat +
  + if long then m'.rawBasisShort else m'.rawBasisLong let left := (if long then m.oiLong else m.oiShort).toNat - contracts l m let kept := if left * UNITS_PER_CONTRACT < max own.toNat other.toNat then 0 else left OnlyMoneyAndSides m m' ∧ m'.activeLegs.toNat +
  - m.status ∨ m'.status = STATUS_WINDDOWN) ∧ (m'.status = STATUS_WINDDOWN ↔ m.status = STATUS_WINDDOWN ∨ m'.buffer = 0 ∨ (if long then m.oiLong else m.oiShort) ≠ 0 ∧ CutTooFar (m.oiLong.toNat - contracts l m) own.toNat other.toNat) ∧ m'.rawBasisLong.toNat = m.rawBasisLong.toNat - (if
  + m.status ∨ m'.status = STATUS_WINDDOWN) ∧ m'.windDownSlot = (if m.status = STATUS_ACTIVE ∧ m'.status = STATUS_WINDDOWN then r.c.slot else m.windDownSlot) ∧ (m'.status = STATUS_WINDDOWN ↔ m.status = STATUS_WINDDOWN ∨ m'.bankruptcyBuffer = 0) ∧ m'.rawBasisLong.toNat = m.rawBasisLong.toNat - (if
  - long then 0 else l.rawBasis.toNat) ∧ (long ∨ m'.status = STATUS_ACTIVE → m'.oiLong.toNat = m.oiLong.toNat - contracts l m) ∧ (¬ long ∨ m'.status = STATUS_ACTIVE → m'.oiShort.toNat = m.oiShort.toNat - contracts l m) ∧ (long → m'.status = STATUS_WINDDOWN → m'.oiShort = m.oiShort) ∧ (¬ long → m'.status = STATUS_WINDDOWN → m'.oiLong = m.oiLong)
  + long then 0 else l.rawBasis.toNat) ∧ (m'.status = STATUS_ACTIVE → m'.oiLong.toNat = kept ∧ m'.oiShort.toNat = kept) ∧ (m'.status = STATUS_WINDDOWN → if long then m'.oiLong.toNat = left ∧ m'.oiShort = m.oiShort else m'.oiShort.toNat = left ∧ m'.oiLong = m.oiLong)
  ```

- **`Percolator.Core.Audit.PortfolioText.PositionsStay`** ([Percolator/Core/Audit/Portfolio.lean:173](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Core/Audit/Portfolio.lean#L173) → [Percolator/Core/Audit/Portfolio.lean:205](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Core/Audit/Portfolio.lean#L205))
  - 9. A position that is not broke and not spent stays, in both calls: its market, its side and its units. Only its money, its margins and its settled index change. In its market only money moves, so prices, rules, contracts and status stay. Only a flat position whose gain is paid now disappears. No position is new.

  ```diff
  - (∀ l ∈ r.mine, ¬ r.Broke l → OnlyMoneyMoved (r.m l) (marketAt
  + (∀ l ∈ r.mine, ¬ r.Broke l → ¬ r.Spent l → OnlyMoneyMoved (r.m l) (marketAt
  - r.Broke l ∧ ¬ r.Done l
  + r.Broke l ∧ ¬ r.Done l ∧ ¬ r.Spent l
  ```

- **`Percolator.Core.Audit.PotPayout.Promises`** ([Percolator/Core/Audit/PotPayout.lean:116](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Core/Audit/PotPayout.lean#L116) → [Percolator/Core/Audit/PotPayout.lean:147](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Core/Audit/PotPayout.lean#L147))

  ```diff
  - ∧ OnlyThisPotPays ∧ NothingElseChanges ∧ TokensArrive
  + ∧ OnlyThisPotPays ∧ NothingElseChanges ∧ TokensArrive ∧ NothingAskedWithoutPositions
  ```

- **`Percolator.Core.Audit.Withdraw.YourFreeMoneyPays`** ([Percolator/Core/Audit/WithdrawCollateral.lean:101](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Core/Audit/WithdrawCollateral.lean#L101) → [Percolator/Core/Audit/WithdrawCollateral.lean:105](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Core/Audit/WithdrawCollateral.lean#L105))
  - 4. Your free money goes down by exactly the amount. Nothing else in the portfolio changes, and no position does. It is still a portfolio of this program.

  ```diff
  - d.pfl.before with capital := d.pfl.before.capital - d.amount } ∧ d.pfl.OnlyDataChanges ∧ (∀ j
  + d.pfl.before with capital := d.pfl.before.capital - d.amount, bankrupt := 0 } ∧ d.pfl.OnlyDataChanges ∧ (∀ j
  ```

- **`Percolator.Governance.Audit.DecidePromises`** ([Percolator/Governance/Audit/Decide.lean:83](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Governance/Audit/Decide.lean#L83) → [Percolator/Governance/Audit/Decide.lean:95](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Governance/Audit/Decide.lean#L95))

  ```diff
  - ∧ Finalize.Effect ∧ Veto.WhoCan ∧ Veto.Effect
  + ∧ Finalize.Effect ∧ Veto.WhoCan ∧ Veto.Effect ∧ Veto.LargerShareIsEnough
  ```

- **`Percolator.Governance.Audit.HistoryPromisesNV`** ([Percolator/Governance/Audit/History.lean:178](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Governance/Audit/History.lean#L178) → [Percolator/Governance/Audit/History.lean:188](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Governance/Audit/History.lean#L188))
  - There is such a history: a realm opens, a voter locks coins in an escrow and votes with it on a proposal, and later that proposal passes.

  ```diff
  - : Finalize), dep.progId ≠ splTokenProgId ∧ OnlyItSignsForTheVaults dep ∧ Later dep lock vote ∧
  + : Finalize), dep.progId ≠ splTokenProgId ∧ OnChainAlone dep pass.c ∧ Later dep lock vote ∧
  ```

- **`Percolator.Governance.Audit.TheVaultHoldsEveryStake`** ([Percolator/Governance/Audit/History.lean:73](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Governance/Audit/History.lean#L73) → [Percolator/Governance/Audit/History.lean:81](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Governance/Audit/History.lean#L81))
  - 3. At any time the vault of a realm holds at least the coins of all its escrows together, and only this program can take coins out of it. The vault is never frozen: `InitGovRealm` refuses a mint with a freeze authority (`NobodyCanFreeze`). So every owner can take out what their escrow holds, whatever the others do (`UnlockCoins.Works`).

  ```diff
  - (c : Chain) (realm : Pubkey), OnChain dep c → OnlyItSignsForTheVaults dep → IsRealm c dep.progId realm →
  + (c : Chain) (realm : Pubkey), OnChainAlone dep c → IsRealm c dep.progId realm →
  ```

- **`Percolator.Governance.Audit.Vote.Effect`** ([Percolator/Governance/Audit/Vote.lean:55](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Governance/Audit/Vote.lean#L55) → [Percolator/Governance/Audit/Vote.lean:61](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Governance/Audit/Vote.lean#L61))
  - 3. The yes votes grow by exactly the coins in the escrow. The escrow is locked for one whole voting period from the slot of the vote, and longer if it already was. The record is new and says who voted on what. The voter pays its rent and nothing more. Nothing else changes, in particular not the coins in the escrow, and the only program that is called is the System program.

  ```diff
  - stake with unlockSlot := max stake.unlockSlot p.votingEndSlot } ∧ d.escrow.OnlyDataChanges ∧ New d.c.rent
  + stake with unlockSlot := max stake.unlockSlot (d.c.slot + d.realm.before.votingPeriodSlots) } ∧ d.escrow.OnlyDataChanges ∧ New d.c.rent
  ```

- **`Percolator.Governance.Audit.VotedCoinsStay`** ([Percolator/Governance/Audit/History.lean:94](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Governance/Audit/History.lean#L94) → [Percolator/Governance/Audit/History.lean:102](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Governance/Audit/History.lean#L102))
  - 5. A vote locks the coins for one whole voting period from the slot of the vote, which is at least until voting ends. So a coin that voted cannot vote again through another voter. Until the lock is over, the escrow that voted is there, has the same owner and realm and at least the coins that voted, and stays locked.

  ```diff
  - → Leads dep d.committed c → c.slot < d.proposal.before.votingEndSlot → let voted := d.escrow.before let
  + → Leads dep d.committed c → let lockedUntil := d.c.slot + d.realm.before.votingPeriodSlots d.proposal.before.votingEndSlot ≤ lockedUntil ∧ (c.slot < lockedUntil → let voted := d.escrow.before let
  - voted.realm ∧ voted.amount ≤ now.amount ∧ d.proposal.before.votingEndSlot ≤ now.unlockSlot
  + voted.realm ∧ voted.amount ≤ now.amount ∧ lockedUntil ≤ now.unlockSlot)
  ```

- **`Percolator.Incentives.AddTarget.Effect`** ([Percolator/Incentives/Audit/AddTarget.lean:41](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Incentives/Audit/AddTarget.lean#L41) → [Percolator/Incentives/Audit/AddTarget.lean:45](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Incentives/Audit/AddTarget.lean#L45))

  ```diff
  - t.pendingWeight = p.newValue ∧ t.pendingActivateEpoch.toNat = epochAt c d.c.slot + c.activationDelayEpochs.toNat ∧ t.pendingPropId = p.proposalId ∧ t.payer
  + t.pendingWeight = p.newValue ∧ t.pendingActivateEpoch.toNat = startAfter c (epochAt c d.c.slot) ∧ t.pendingPropId = p.proposalId ∧ t.payer
  ```

- **`Percolator.Incentives.ApplyRate.Rate`** ([Percolator/Incentives/Audit/ApplyRate.lean:52](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Incentives/Audit/ApplyRate.lean#L52) → [Percolator/Incentives/Audit/ApplyRate.lean:52](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Incentives/Audit/ApplyRate.lean#L52))
  - A new rate takes force after `activationDelayEpochs ≥ 1` whole epochs, never in a running epoch. The record may then give another rate for the previous epoch than was in force in it. Nothing reads that: a pool takes the rate of its own epoch when it opens.

  ```diff
  - c'.pendingMintBps = d.prop.before.newValue ∧ c'.pendingMintActivateEpoch.toNat = now + c.activationDelayEpochs.toNat ∧ c' = { c with
  + c'.pendingMintBps = d.prop.before.newValue ∧ c'.pendingMintActivateEpoch.toNat = startAfter c now ∧ c' = { c with
  ```

- **`Percolator.Incentives.ApplyWeight.Weight`** ([Percolator/Incentives/Audit/ApplyWeight.lean:60](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Incentives/Audit/ApplyWeight.lean#L60) → [Percolator/Incentives/Audit/ApplyWeight.lean:69](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Incentives/Audit/ApplyWeight.lean#L69))
  - A new weight takes force after `activationDelayEpochs ≥ 1` whole epochs, and the reserve follows it. The record may then give another weight for the previous epoch than was in force in it. Nothing reads that: a pool takes the weight of its own epoch when it opens.

  ```diff
  - t'.pendingWeight = d.prop.before.newValue ∧ t'.pendingActivateEpoch.toNat = now + c.activationDelayEpochs.toNat ∧ t' = { t with
  + t'.pendingWeight = d.prop.before.newValue ∧ t'.pendingActivateEpoch.toNat = startAfter c now ∧ t' = { t with
  ```

- **`Percolator.Incentives.ClaimsWithinPool`** ([Percolator/Incentives/Audit/History.lean:113](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Incentives/Audit/History.lean#L113) → [Percolator/Incentives/Audit/History.lean:115](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Incentives/Audit/History.lean#L115))
  - All claims of one pool together mint at most what its total says. With `PoolsKept` and `EpochWithinSchedule`: all payouts of an epoch together stay within its schedule.

  ```diff
  - entry → dep.progId ≠ systemProgId → (∀ k, (c₀.acctOrEmpty k).owner ≠ dep.progId) → InRow dep c₀ ds c'
  + entry → dep.progId ≠ systemProgId → StartsNew dep.progId c₀ → InRow dep c₀ ds c'
  ```

- **`Percolator.Incentives.ClaimsWithinSchedule`** ([Percolator/Incentives/Audit/History.lean:105](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Incentives/Audit/History.lean#L105) → [Percolator/Incentives/Audit/History.lean:107](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Incentives/Audit/History.lean#L107))
  - All claims of one epoch, over all targets of a distributor, together mint at most what the schedule gives that epoch.

  ```diff
  - entry → dep.progId ≠ systemProgId → (∀ k, (c₀.acctOrEmpty k).owner ≠ dep.progId) → InRow dep c₀ ds c'
  + entry → dep.progId ≠ systemProgId → StartsNew dep.progId c₀ → InRow dep c₀ ds c'
  ```

- **`Percolator.IncentivesChecksInside`** ([Percolator/Audit/ChecksInside.lean:40](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Audit/ChecksInside.lean#L40) → [Percolator/Audit/ChecksInside.lean:40](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Audit/ChecksInside.lean#L40))

  ```diff
  - : Prop := ChecksInside IncentivesModule.dispatch
  + : Prop := ChecksInside Incentives.entry
  ```

- **`Percolator.Insurance.Audit.Deposit.WellFormed`** → `Percolator.BufferPools.Audit.Deposit.WellFormed` ([Percolator/Insurance/Audit/InsuranceDeposit.lean:62](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Insurance/Audit/InsuranceDeposit.lean#L62) → [Percolator/BufferPools/Audit/BufferPoolsDeposit.lean:64](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/BufferPools/Audit/BufferPoolsDeposit.lean#L64))
  - The call is well formed: ten different accounts, writable where needed, and the owner signed. They belong together, and Core is another program. The token program is `poolTokenProg`: SPL Token only, no Token-2022.

  ```diff
  - d.pid) ∧ (d.pool.writable ∧ d.receipt.writable ∧ d.dex.writable ∧ d.mkt.writable ∧ d.src.writable ∧ d.vault.writable) ∧
  + d.pid) ∧ (d.pool.writable ∧ d.receipt.writable ∧ d.mkt.writable ∧ d.src.writable ∧ d.vault.writable) ∧
  ```

- **`Percolator.Insurance.Audit.Request.IsQueued`** → `Percolator.BufferPools.Audit.Request.IsQueued` ([Percolator/Insurance/Audit/InsuranceRequest.lean:64](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Insurance/Audit/InsuranceRequest.lean#L64) → [Percolator/BufferPools/Audit/BufferPoolsRequest.lean:65](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/BufferPools/Audit/BufferPoolsRequest.lean#L65))
  - 2. The receipt holds the request, the slot in which it was asked, from which the waiting time counts, and as a limit what the shares are worth now. The withdrawal pays at most the limit: gains after the request go to the others, while losses until the withdrawal are still yours. Everything else in the receipt stays, also the shares. WARNING: "the others" are whoever holds shares when you withdraw…

  ```diff
  - { d.receipt.before with pendingWithdrawShares := d.amount withdrawUnlockSlot := new.withdrawUnlockSlot, exitCapPayout := new.exitCapPayout } ∧ new.withdrawUnlockSlot.toNat = d.c.slot.toNat + d.pool.before.withdrawDelaySlots.toNat ∧ new.exitCapPayout.toNat = d.worth
  + { d.receipt.before with pendingWithdrawShares := d.amount withdrawRequestSlot := d.c.slot, exitCapPayout := new.exitCapPayout } ∧ new.exitCapPayout.toNat = d.worth
  ```

- **`Percolator.Insurance.Audit.ShareValue.EverybodyLeavesThePool`** → `Percolator.BufferPools.Audit.ShareValue.EverybodyLeavesThePool` ([Percolator/Insurance/Audit/ShareValue.lean:298](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Insurance/Audit/ShareValue.lean#L298) → [Percolator/BufferPools/Audit/ShareValue.lean:313](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/BufferPools/Audit/ShareValue.lean#L313))
  - 10. Everybody can leave a pool one after the other, and the last one is still paid. `TokenInOrder` asks that the vault is not frozen now: while it is frozen nobody is paid, and the shares stay. A cross-margin buffer pool: its market is resolved or owes no gains. Core keeps the cross-margin buffer that gains need. A bankruptcy buffer pool: its market's open positions ask nothing of the bankruptcy…

  ```diff
  - : Prop := ∀ (kind : InsuranceModule.PoolKind) (ins core : Deployment) (c : Chain)
  + : Prop := ∀ (kind : BufferPoolsModule.PoolKind) (poolsDep core : Deployment) (c : Chain)
  - : Pubkey) (all : Leavers), Pooled ins core c pool → Paired core
  + : Pubkey) (all : Leavers), Pooled poolsDep core c pool → Paired core
  - (poolAt c pool).market).executable = false → ins.progId ≠ splTokenProgId → OnlyItSigns core (Never.vaultOf
  + (poolAt c pool).market).executable = false → poolsDep.progId ≠ splTokenProgId → OnlyItSigns core (Never.vaultOf
  - b ∈ all, MayLeave kind c ins.progId pool b.1) → ∃ c', Leave kind ins.progId core.progId pool c all c' ∧
  + b ∈ all, MayLeave kind c poolsDep.progId pool b.1) → (kind = .crossMarginBuffer → (marketOf c pool).status = STATUS_RESOLVED ∨ (marketOf c pool).totalPosPnl = 0) → (kind = .bankruptcyBuffer → Positions.bankruptcyBufferAsks (marketOf c pool) = 0) → ∃ c', Leave kind poolsDep.progId core.progId pool c all c' ∧
  ```

- **`Percolator.Insurance.Audit.ShareValue.Promises`** → `Percolator.BufferPools.Audit.ShareValue.Promises` ([Percolator/Insurance/Audit/ShareValue.lean:311](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Insurance/Audit/ShareValue.lean#L311) → [Percolator/BufferPools/Audit/ShareValue.lean:328](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/BufferPools/Audit/ShareValue.lean#L328))

  ```diff
  - : Prop := InsuranceNeverFalls ∧ ResolvingLosesTheLoan ∧ ResolvedNeverFalls ∧ BufferFallsOnlyByLosses ∧ BufferNeverFallsOtherwise ∧ TheKeyStays ∧ CashStaysAboveTheLimit ∧ NobodyGetsLessByWaiting
  + : Prop := CrossMarginBufferNeverFalls ∧ ResolvingLosesTheLoan ∧ ResolvedNeverFalls ∧ BankruptcyBufferFallsOnlyByLosses ∧ BankruptcyBufferNeverFallsOtherwise ∧ TheKeyStays ∧ CashStaysAboveTheLimit ∧ NobodyGetsLessByWaiting
  ```

- **`Percolator.Insurance.Audit.Withdraw.Due`** → `Percolator.BufferPools.Audit.Withdraw.Due` ([Percolator/Insurance/Audit/InsuranceWithdraw.lean:129](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Insurance/Audit/InsuranceWithdraw.lean#L129) → [Percolator/BufferPools/Audit/BufferPoolsWithdraw.lean:138](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/BufferPools/Audit/BufferPoolsWithdraw.lean#L138))
  - At least one share, at most what the receipt holds. The waiting time after the last deposit is over. In a pool with a waiting time for withdrawals: at most what was requested, and that time is over too.

  ```diff
  - (d.waits → d.shares ≤ d.requested ∧ d.receipt.before.withdrawUnlockSlot ≤ d.c.slot)
  + (d.waits → d.shares ≤ d.requested ∧ d.receipt.before.withdrawRequestSlot.toNat + d.pool.before.withdrawDelaySlots.toNat ≤ d.c.slot.toNat)
  ```

- **`Percolator.Matchers.Audit.LimitBookPromises`** ([Percolator/Matchers/Audit/MatchersAll.lean:22](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Matchers/Audit/MatchersAll.lean#L22) → [Percolator/Matchers/Audit/MatchersAll.lean:24](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Matchers/Audit/MatchersAll.lean#L24))
  - Every sentence of the Limit order book.

  ```diff
  - : Prop := OnlySixCalls ∧ AccountCounts ∧ OnlyIf ∧ Effects
  + : Prop := OnlySixCalls ∧ EmptyRefused ∧ AccountCounts ∧ OnlyIf ∧ Effects
  ```

- **`Percolator.Matchers.Audit.PropAmmPromises`** ([Percolator/Matchers/Audit/MatchersAll.lean:14](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Matchers/Audit/MatchersAll.lean#L14) → [Percolator/Matchers/Audit/MatchersAll.lean:14](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Matchers/Audit/MatchersAll.lean#L14))
  - Every sentence of the PropAMM.

  ```diff
  - : Prop := OnlyFourCalls ∧ InitExactlyWhenAllowed ∧ InitEffect ∧ SomeInitSucceeds
  + : Prop := OnlyFourCalls ∧ EmptyRefused ∧ InitExactlyWhenAllowed ∧ InitEffect ∧ SomeInitSucceeds
  - NoteEffect ∧ SomeTradeAfterANote ∧ OlderIsNeverCheaper ∧ OwnerStays ∧ OnlyNotesWritePrices ∧ NotedTimesOnlyMoveForward
  + NoteEffect ∧ SomeTradeAfterANote ∧ OlderIsNeverCheaper ∧ TakerPaysAtMostTheWidestDistance ∧ OwnerStays ∧ OnlyNotesWritePrices ∧ NotedTimesOnlyMoveForward
  ```

- **`Percolator.Oracles.Audit.AdapterCrank.SomeCallSucceeds`** ([Percolator/Oracles/Audit/AdapterCrank.lean:189](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Oracles/Audit/AdapterCrank.lean#L189) → [Percolator/Oracles/Audit/AdapterCrank.lean:181](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Oracles/Audit/AdapterCrank.lean#L181))
  - 7. There are examples that work: with a custom feed and with a Pyth feed. And one with the real Core that meets all that 4 asks. In all of them the adapter's address is the one that Init asks for (`CanonicalBump`). It meets `SignsAsItself` (`of_canonical` in `Proofs/AdapterCrankPromises.lean`).

  ```diff
  - (AdapterInit.seeds d.adapter.key) d.pid d.authority.key d.adapter.before.pdaBump (∀ k ∈ [(FEED_CUSTOM, false), (FEED_PYTH_V2, false), (FEED_CUSTOM, true)], ∃ d : Crank, d.ok ∧ ownAddress d ∧ d.adapter.before.feedType = k.1 ∧ d.facts.limits.hybrid = k.2 ∧ (Young (d.facts.pyth false) d.facts.now d.facts.limits.maxAge (d.facts.side false).time ↔ k.2 = false)) ∧ ∃ d : Crank, d.Allowed
  + (AdapterInit.seeds d.adapter.key) d.pid d.authority.key d.adapter.before.pdaBump (∀ feed ∈ [FEED_CUSTOM, FEED_PYTH_V2], ∃ d : Crank, d.ok ∧ ownAddress d ∧ d.adapter.before.feedType = feed) ∧ ∃ d : Crank, d.Allowed
  ```

- **`Percolator.Oracles.Audit.AdapterRecord.NotesTheFeed`** ([Percolator/Oracles/Audit/AdapterRecord.lean:83](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Oracles/Audit/AdapterRecord.lean#L83) → [Percolator/Oracles/Audit/AdapterRecord.lean:83](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Oracles/Audit/AdapterRecord.lean#L83))
  - 2. The side notes what its feed says now, as 4 describes. The base side also moves the average, as 5 and 6 say. Nothing else in the adapter changes.

  ```diff
  - d.quote let now := d.c.slot let before : Average := ⟨old.average, old.movedAt⟩ let after := if d.quote then before else average s r before old.ewmaAlphaBps old.ewmaMaxDevBps now d.adapter.after = { withSide old d.quote
  + d.quote let now := d.c.slot let after := if d.quote then old.average else average s r old.average old.ewmaAlphaBps old.ewmaMaxDevBps d.adapter.after = { withSide old d.quote
  - s r now) with average := after.value, movedAt := after.movedAt }
  + s r now) with average := after }
  ```

- **`Percolator.Oracles.Audit.AdapterRecord.TheNewAverage`** ([Percolator/Oracles/Audit/AdapterRecord.lean:128](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Oracles/Audit/AdapterRecord.lean#L128) → [Percolator/Oracles/Audit/AdapterRecord.lean:126](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Oracles/Audit/AdapterRecord.lean#L126))
  - 6. By how much the average moves: first the price is limited (`capped`), then the average moves towards it (`blended`). Any other publication leaves the average as it is.

  ```diff
  - : Side) (r : Reading) (a : Average) (alpha dev now : UInt64), let new := average s r a alpha dev now (moves s r = false →
  + : Side) (r : Reading) (a alpha dev : UInt64), let new := average s r a alpha dev (moves s r = false →
  - (moves s r = true → a.value ≤ MAX_PRICE → r.price ≤ MAX_PRICE → dev ≤ BPS_DEN → new.value.toNat = blended a.value.toNat (capped a.value.toNat r.price.toNat dev.toNat) alpha.toNat ∧ new.movedAt = now)
  + (moves s r = true → a ≤ MAX_PRICE → r.price ≤ MAX_PRICE → dev ≤ BPS_DEN → new.toNat = blended a.toNat (capped a.toNat r.price.toNat dev.toNat) alpha.toNat)
  ```

- **`Percolator.Oracles.Audit.EwmaCrank.Facts.Takes`** ([Percolator/Oracles/Audit/EwmaCrank.lean:109](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Oracles/Audit/EwmaCrank.lean#L109) → [Percolator/Oracles/Audit/EwmaCrank.lean:116](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Oracles/Audit/EwmaCrank.lean#L116))
  - The market can take a price. There is one crank in a slot. A market without a price (mark 0) must be empty, and its first price is at least $0.01. While the feed is down there must be open positions and a last good price, the drift must be `Recent`, and the mark must move: a crank that repeats the mark does not keep an old price looking new. And at $0.01 with a last good price of $0.01, only a go…

  ```diff
  - ∧ x.Recent ∧ x.drift ≠ m.mark.toNat)
  + ∧ x.Recent ∧ x.drift ≠ m.mark.toNat) ∧ (m.mark = BPS_DEN ∧ x.cfg.lastLive ≤ BPS_DEN → x.Good ∧ BPS_DEN ≤ x.feed.price)
  ```

- **`Percolator.Oracles.Audit.EwmaCrank.Promises`** ([Percolator/Oracles/Audit/EwmaCrank.lean:279](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Oracles/Audit/EwmaCrank.lean#L279) → [Percolator/Oracles/Audit/EwmaCrank.lean:296](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Oracles/Audit/EwmaCrank.lean#L296))

  ```diff
  - ∧ NothingElse ∧ SomeCallSucceeds ∧ FlatFeedStays
  + ∧ NothingElse ∧ SomeCallSucceeds ∧ FlatFeedStays ∧ UnderAPenny
  ```

- **`Percolator.Oracles.Audit.PriceFromTheFeed.ThePriceIsTheFeeds`** ([Percolator/Oracles/Audit/PriceFromTheFeed.lean:46](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Oracles/Audit/PriceFromTheFeed.lean#L46) → [Percolator/Oracles/Audit/PriceFromTheFeed.lean:52](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Oracles/Audit/PriceFromTheFeed.lean#L52))
  - In any step, the market's price (mark, its slot, and the two indexes that it moves) stays, or the adapter was cranked and the new mark is what it decided, at the current slot, from a publication that was looked at in this slot and is at most `maxFeedAge` old.

  ```diff
  - = u ∧ m'.lastOracleSlot = c.slot
  + = u ∧ m'.lastOracleSlot = c.slot ∧ (d.facts.side false).lookedAt = c.slot ∧ Young (d.facts.pyth false) d.facts.now d.facts.limits.maxAge (d.facts.side false).time
  ```

- **`Percolator.PropAmm.Audit.OnlyFourCalls`** ([Percolator/Matchers/Audit/PropAmm.lean:150](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Matchers/Audit/PropAmm.lean#L150) → [Percolator/Matchers/Audit/PropAmm.lean:150](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Matchers/Audit/PropAmm.lean#L150))
  - There are four calls.

  ```diff
  - 4 ≤ op.toNat → ¬ d.ok accounts UpdateAcc := context, owner
  + 4 ≤ op.toNat → ¬ d.ok
  ```

- **`Percolator.Reward.Audit.History.EscrowNeverHanded`** ([Percolator/Reward/Audit/History.lean:63](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Reward/Audit/History.lean#L63) → [Percolator/Reward/Audit/History.lean:71](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Reward/Audit/History.lean#L71))
  - 2. The Core never gets the escrow: in no position of the call of a `Collect` is one of the accounts the reward's escrow.

  ```diff
  - ∀ (dep : Deployment) (d : StartEpoch.Call), Began dep d.c → d.pid =
  + ∀ (dep : Deployment) (d : Collect.Call), Began dep d.c → d.pid =
  ```

- **`Percolator.Reward.Audit.History.NeverStuck`** ([Percolator/Reward/Audit/History.lean:145](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Reward/Audit/History.lean#L145) → [Percolator/Reward/Audit/History.lean:164](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Reward/Audit/History.lean#L164))
  - 7. An epoch that is over can be settled, by anybody: `SettleEpoch` of the running epoch with the reward's escrow and authority, and as burn account `burnAccount`, succeeds, granted what the token program needs. That the escrow is not frozen is proved, not assumed: only the rest of `TokensReady` is asked, that the amount fits the balances.

  ```diff
  - ⟨⟨[d.config.before.pdaBump]⟩⟩] d.pid d.authority.key = true → (¬ d.sol → d.epoch.before.totalBids ≠ 0 → d.burnTo.old.lamports ≠ 0) → d.Grants → d.TokensReady → d.ok
  + ⟨⟨[d.config.before.pdaBump]⟩⟩] d.pid d.authority.key = true → d.Grants → ((¬ d.sol → d.escrow.old.splState = 1) → d.TokensReady) → d.ok
  ```

- **`Percolator.Reward.Audit.History.RewardFixed`** ([Percolator/Reward/Audit/History.lean:53](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Reward/Audit/History.lean#L53) → [Percolator/Reward/Audit/History.lean:61](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Reward/Audit/History.lean#L61))
  - 1. A reward stays, and of its record only the current epoch, the rate, the open epoch's quote and the claims not yet paid ever change. So the lowest rate never changes.

  ```diff
  - cfg).activeEpochId, activeQuote := (rewardAt c' cfg).activeQuote, rollover := (rewardAt c' cfg).rollover, pendingClaims := (rewardAt c' cfg).pendingClaims }
  + cfg).activeEpochId, activeQuote := (rewardAt c' cfg).activeQuote, pendingClaims := (rewardAt c' cfg).pendingClaims }
  ```

- **`Percolator.Reward.Audit.History.VaultCoversDebts`** ([Percolator/Reward/Audit/History.lean:126](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Reward/Audit/History.lean#L126) → [Percolator/Reward/Audit/History.lean:145](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Reward/Audit/History.lean#L145))
  - 5. The pot that is shown and all that is owed are really in the quote vault.

  ```diff
  - (rewardAt c cfg).pendingClaims.toNat + (rewardAt c cfg).rollover.toNat + (rewardAt c cfg).activeQuote.toNat ≤ vaultHolds c cfg
  + (rewardAt c cfg).pendingClaims.toNat + (rewardAt c cfg).activeQuote.toNat ≤ vaultHolds c cfg
  ```

- **`Percolator.Reward.Audit.SettleEpoch.NothingElseChanges`** ([Percolator/Reward/Audit/SettleEpoch.lean:169](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Reward/Audit/SettleEpoch.lean#L169) → [Percolator/Reward/Audit/SettleEpoch.lean:168](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Reward/Audit/SettleEpoch.lean#L168))
  - 8. Of the config only the rate, the open pot and what is owed change. No account changes other than the config, the epoch and, when tokens were bid, the escrow and the burn account.

  ```diff
  - rate := d.config.after.rate, activeQuote := 0, rollover := d.config.after.rollover, pendingClaims := d.config.after.pendingClaims } ∧ d.config.OnlyDataChanges
  + rate := d.config.after.rate, activeQuote := 0, pendingClaims := d.config.after.pendingClaims } ∧ d.config.OnlyDataChanges
  ```

- **`Percolator.Reward.Audit.SettleEpoch.PotIsShared`** ([Percolator/Reward/Audit/SettleEpoch.lean:132](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Reward/Audit/SettleEpoch.lean#L132) → [Percolator/Reward/Audit/SettleEpoch.lean:131](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Reward/Audit/SettleEpoch.lean#L131))
  - 3. The bidders are owed their part of the pot, and no more than the pot.

  ```diff
  - d.config.after.pendingClaims.toNat = d.config.before.pendingClaims.toNat + d.paid ∧ d.config.after.rollover.toNat + d.paid = d.config.before.rollover.toNat + d.epoch.before.pot.toNat
  + d.config.after.pendingClaims.toNat = d.config.before.pendingClaims.toNat + d.paid ∧ d.paid ≤ d.epoch.before.pot.toNat
  ```

- **`Percolator.Reward.Audit.StartEpoch.NothingElseChanges`** ([Percolator/Reward/Audit/StartEpoch.lean:142](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Reward/Audit/StartEpoch.lean#L142) → [Percolator/Reward/Audit/StartEpoch.lean:122](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Reward/Audit/StartEpoch.lean#L122))
  - 5. In the config only the current epoch, its number and pot change. No account changes other than the config and the new epoch, and no other program is called, so no tokens move.

  ```diff
  - := d.config.before.activeEpochId + 1, activeQuote := d.config.after.activeQuote, rollover := d.config.after.rollover } ∧ d.config.OnlyDataChanges ∧ IsRecord d.config.new
  + := d.config.before.activeEpochId + 1, activeQuote := d.config.after.activeQuote } ∧ d.config.OnlyDataChanges ∧ IsRecord d.config.new
  - Rec.Reward.size Rec.Reward.marker ∧ d.epoch.OnlyDataChanges ∧ d.OnlyChanges ([d.config.key, d.epoch.key] ++ if d.claim = 0 then [] else [d.dex.key, d.market.key, d.dexVault.key, d.quoteVault.key])
  + Rec.Reward.size Rec.Reward.marker ∧ d.epoch.OnlyDataChanges ∧ d.OnlyChanges [d.config.key, d.epoch.key] ∧ d.calls = []
  ```

- **`Percolator.Reward.Audit.StartEpoch.PotIsConserved`** → `Percolator.Reward.Audit.StartEpoch.SellsOnlyWhatIsThere` ([Percolator/Reward/Audit/StartEpoch.lean:127](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Reward/Audit/StartEpoch.lean#L127) → [Percolator/Reward/Audit/StartEpoch.lean:107](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Reward/Audit/StartEpoch.lean#L107))
  - 3. The new pot is the one above: what the vault holds and nobody is owed, or the largest part of it whose reserve bid stays within `MAX_VIRT_BIDS`. So pot and debts together are in the vault.

  ```diff
  - d.ok → d.config.after.activeQuote.toNat = d.pot ∧ d.config.after.rollover.toNat + d.pot = d.total
  + d.ok → d.config.after.activeQuote.toNat = d.pot ∧ d.config.before.pendingClaims.toNat + d.config.after.activeQuote.toNat ≤ d.quoteVault.old.splAmount.toNat
  ```

- **`Percolator.Reward.Audit.StartEpoch.Promises`** ([Percolator/Reward/Audit/StartEpoch.lean:152](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Reward/Audit/StartEpoch.lean#L152) → [Percolator/Reward/Audit/StartEpoch.lean:130](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Reward/Audit/StartEpoch.lean#L130))

  ```diff
  - Prop := OnlyIf ∧ Works ∧ ClaimsWhatAccrued ∧ PotIsConserved ∧ OpensTheNextEpoch ∧ NothingElseChanges
  + Prop := OnlyIf ∧ Works ∧ SellsOnlyWhatIsThere ∧ OpensTheNextEpoch ∧ NothingElseChanges
  ```

- **`Percolator.Reward.Audit.StartEpoch.Works`** ([Percolator/Reward/Audit/StartEpoch.lean:114](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Reward/Audit/StartEpoch.lean#L114) → [Percolator/Reward/Audit/StartEpoch.lean:101](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Reward/Audit/StartEpoch.lean#L101))
  - 2. An allowed `StartEpoch` succeeds.

  ```diff
  - ∀ d : Call, d.Allowed → d.Grants → d.CoreAccepts → d.ok
  + ∀ d : Call, d.Allowed → d.ok
  ```


## Same statement, other meaning (65)

The promise reads the same, apart from renamed identifiers. A definition it is written in does not.

- **`Percolator.Audit.Keepers.OnePriceInASlot`** ([Percolator/Audit/Keepers.lean:98](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Audit/Keepers.lean#L98) → [Percolator/Audit/Keepers.lean:101](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Audit/Keepers.lean#L101))
  - After a price, another one for the market in the same slot is refused.
  - `Percolator.Core.Audit.Positions.Limits` redefined
- **`Percolator.Audit.Keepers.Promises`** ([Percolator/Audit/Keepers.lean:101](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Audit/Keepers.lean#L101) → [Percolator/Audit/Keepers.lean:104](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Audit/Keepers.lean#L104))
  - `Percolator.Audit.Keepers.NobodyIsNamed` redefined
  - `Percolator.Audit.Keepers.OnlyTheirAccounts` redefined
  - `Percolator.Core.Audit.Cranks.WindDown.Effect` redefined
  - `Percolator.Core.Audit.Positions.Limits` redefined
  - `Percolator.Reward.Audit.SettleEpoch.NothingElseChanges` redefined
  - `Percolator.Reward.Audit.StartEpoch.NothingElseChanges` redefined
  - `Percolator.Reward.Audit.StartEpoch.Works` redefined
- **`Percolator.Core.Audit.ClearPosition.ClosesOnePosition`** ([Percolator/Core/Audit/ClearPosition.lean:69](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Core/Audit/ClearPosition.lean#L69) → [Percolator/Core/Audit/ClearPosition.lean:69](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Core/Audit/ClearPosition.lean#L69))
  - **What a call that succeeded did**: sentences 1 to 3 about one position. 4. The two accounts are still a market and a portfolio of this DEX, only their data changes, no other account changes, no tokens move, and the DEX is still sane. That its vault holds what it owes is said in `Headline` (0).
  - `Percolator.Core.Audit.Positions.Limits` redefined
- **`Percolator.Core.Audit.ClearPosition.ItWorks`** ([Percolator/Core/Audit/ClearPosition.lean:84](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Core/Audit/ClearPosition.lean#L84) → [Percolator/Core/Audit/ClearPosition.lean:84](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Core/Audit/ClearPosition.lean#L84))
  - 6. It works for every position that sentence 1 allows, for anybody, whoever signs or does not. So nobody can keep a market from being resolved by staying in it. It needs that the DEX's vault holds the money that the DEX owes, which every instruction keeps true.
  - `Percolator.Core.Audit.Positions.Limits` redefined
- **`Percolator.Core.Audit.Cranks.Price.DownAndUpCancel`** ([Percolator/Core/Audit/Cranks.lean:124](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Core/Audit/Cranks.lean#L124) → [Percolator/Core/Audit/Cranks.lean:124](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Core/Audit/Cranks.lean#L124))
  - A move and the same move back give both indexes back, if no contract and no unit was opened, closed or taken over in between. What is left over is then what it was (cut to less than the units, as above). So rounding in the price updates does not add up, however often the price goes down and up. This is about the index: a position that is settled in between is rounded on its own, and funding is pa…
  - `Percolator.Core.Audit.Positions.Limits` redefined
- **`Percolator.Core.Audit.Cranks.Price.Effect`** ([Percolator/Core/Audit/Cranks.lean:111](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Core/Audit/Cranks.lean#L111) → [Percolator/Core/Audit/Cranks.lean:111](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Core/Audit/Cranks.lean#L111))
  - The premium stays as it is: only trades write it.
  - `Percolator.Core.Audit.Positions.Limits` redefined
- **`Percolator.Core.Audit.Cranks.Price.UpdatesAddUp`** ([Percolator/Core/Audit/Cranks.lean:142](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Core/Audit/Cranks.lean#L142) → [Percolator/Core/Audit/Cranks.lean:142](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Core/Audit/Cranks.lean#L142))
  - **Who sends price updates, and how often, does not change what is owed.** One update `f`, or first `d`, which leaves the price, and then `e`: what is charged and what stays owed add up to the same. This holds however far the price moves in the last one: what does not fit beside a move stays owed. No trade in between, and the wait is at most 80 hours, in time and in what is owed.
  - `Percolator.Core.Audit.Positions.Limits` redefined
- **`Percolator.Core.Audit.Cranks.Price.Works`** ([Percolator/Core/Audit/Cranks.lean:109](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Core/Audit/Cranks.lean#L109) → [Percolator/Core/Audit/Cranks.lean:109](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Core/Audit/Cranks.lean#L109))
  - `Percolator.Core.Audit.Positions.Limits` redefined
- **`Percolator.Core.Audit.CreateMarket.Promises`** ([Percolator/Core/Audit/CreateMarket.lean:143](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Core/Audit/CreateMarket.lean#L143) → [Percolator/Core/Audit/CreateMarket.lean:142](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Core/Audit/CreateMarket.lean#L142))
  - `Percolator.Core.Audit.CreateMarket.ExactlyAsAsked` redefined
- **`Percolator.Core.Audit.Headline.AllUpToDateOwesNoGain`** ([Percolator/Core/Audit/Headline.lean:352](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Core/Audit/Headline.lean#L352) → [Percolator/Core/Audit/Headline.lean:388](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Core/Audit/Headline.lean#L388))
  - **4g. Once every portfolio is up to date, no active market owes a gain.** A portfolio is up to date when a refresh now would change nothing (`UpToDate`). So when EVERY portfolio of the DEX is, the losers' too, everybody's losses are booked, and every gain of an active market has been paid: nobody's profit waits there. ASSUMED: a chain that the program can reach (`Reached`), and, as in 4b, no mark…
  - `Percolator.Core.Audit.Headline.ReachedWithLossesInFull` redefined
- **`Percolator.Core.Audit.Headline.BufferPaysOnlyPriceRisk`** → `Percolator.Core.Audit.Headline.BankruptcyBufferPaysOnlyPriceRisk` ([Percolator/Core/Audit/Headline.lean:213](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Core/Audit/Headline.lean#L213) → [Percolator/Core/Audit/Headline.lean:247](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Core/Audit/Headline.lean#L247))
  - **4a.** A bankruptcy buffer falls only by its key, or by no more than the positions in the call have lost beyond their own money, each portfolio counted once. Free money and other positions can only make that smaller. The same bound holds in the call that resolves a market, if the bankruptcy buffer has a key. Once a market is resolved, such a bankruptcy buffer falls only by its key. A bankruptcy…
  - `Percolator.Core.Audit.Positions.Limits` redefined
- **`Percolator.Core.Audit.Headline.CoveredByGains`** ([Percolator/Core/Audit/Headline.lean:411](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Core/Audit/Headline.lean#L411) → [Percolator/Core/Audit/Headline.lean:517](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Core/Audit/Headline.lean#L517))
  - **1b.** A call without me succeeds, and my paid money with the results that count covers all my maintenance margins. Then each position of mine that holds contracts in an active market is still there afterwards, or what paid for it before the call was less than three fifths of its margin. Proved: `coveredByGains` in `Proofs/CoveredByGains.lean`; example: `premises` in `Proofs/CoveredByGains.lean`…
  - `Percolator.Core.Audit.Positions.Limits` redefined
- **`Percolator.Core.Audit.Headline.EveryGainBecomesCash`** ([Percolator/Core/Audit/Headline.lean:330](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Core/Audit/Headline.lean#L330) → [Percolator/Core/Audit/Headline.lean:366](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Core/Audit/Headline.lean#L366))
  - **1d. Every gain becomes cash.** All positions are in active markets, and every trader's own paid money covers that trader's losses. Then at most two refreshes per trader, in one slot, which nobody has to sign, pay every gain in full. After them each trader's cash is all that the trader is worth, over all markets together: gains in one market have paid losses and margins in the others. The positi…
  - `Percolator.Core.Audit.Headline.ReachedWithLossesInFull` redefined
- **`Percolator.Core.Audit.Headline.KeepsSane`** ([Percolator/Core/Audit/Headline.lean:140](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Core/Audit/Headline.lean#L140) → [Percolator/Core/Audit/Headline.lean:173](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Core/Audit/Headline.lean#L173))
  - 0b. One call at a time, on any chain: no operation spoils a sane DEX, not even with records of a DEX that is not sane. Op 13 needs more: it takes the market that the position names, and does not look which DEX that market is of. So for Op 13 every DEX must be sane before, as sentence 0 says they are.
  - `Percolator.Core.Audit.Positions.Limits` redefined
- **`Percolator.Core.Audit.Headline.LentInsuranceComesBack`** → `Percolator.Core.Audit.Headline.LentCrossMarginBufferComesBack` ([Percolator/Core/Audit/Headline.lean:224](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Core/Audit/Headline.lean#L224) → [Percolator/Core/Audit/Headline.lean:258](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Core/Audit/Headline.lean#L258))
  - **4b.** Lent cross-margin buffer is back once every position of an active market is settled. Except in a market where one position once lost more than 18 trillion dollars (2^64 - 1 units) between two settlings; what is above that is dropped, see `resultOf`.
  - `Percolator.Core.Audit.Headline.ReachedWithLossesInFull` redefined
- **`Percolator.Core.Audit.Headline.LockStaysWithUnits`** ([Percolator/Core/Audit/Headline.lean:232](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Core/Audit/Headline.lean#L232) → [Percolator/Core/Audit/Headline.lean:266](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Core/Audit/Headline.lean#L266))
  - **4c.** A lock shrinks only by its position's own loss, or together with its units (a takeover's fee comes out of the units taken).
  - `Percolator.Core.Audit.Positions.Limits` redefined
- **`Percolator.Core.Audit.Headline.NobodyTakesWhatIsCovered`** ([Percolator/Core/Audit/Headline.lean:173](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Core/Audit/Headline.lean#L173) → [Percolator/Core/Audit/Headline.lean:206](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Core/Audit/Headline.lean#L206))
  - **1a.** I am covered at the current prices and no gain waits: a call without me keeps every live position.
  - `Percolator.Core.Audit.Positions.Limits` redefined
- **`Percolator.Core.Audit.Headline.PaysOnlyItsOwn`** ([Percolator/Core/Audit/Headline.lean:196](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Core/Audit/Headline.lean#L196) → [Percolator/Core/Audit/Headline.lean:229](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Core/Audit/Headline.lean#L229))
  - **2b.** A market's money (pool, cross-margin buffer, fees, bankruptcy buffer) falls only to pay somebody with a position in it, or at the request of its cross-margin buffer, bankruptcy buffer or reward key.
  - `Percolator.Core.Audit.Positions.Limits` redefined
- **`Percolator.Core.Audit.Headline.StaysSane`** ([Percolator/Core/Audit/Headline.lean:132](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Core/Audit/Headline.lean#L132) → [Percolator/Core/Audit/Headline.lean:165](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Core/Audit/Headline.lean#L165))
  - 0. In every history, whatever anybody does, every DEX is sane. Where no outsider can sign for its vault, the vault also stays usable and holds what the DEX owes.
  - `Percolator.Core.Audit.Headline.VaultUsable` redefined
  - `Percolator.Core.Audit.Positions.Limits` redefined
- **`Percolator.Core.Audit.Headline.Untouched`** ([Percolator/Core/Audit/Headline.lean:189](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Core/Audit/Headline.lean#L189) → [Percolator/Core/Audit/Headline.lean:222](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Core/Audit/Headline.lean#L222))
  - **2a.** A call without me that names no market of mine leaves my positions and takes no money.
  - `Percolator.Core.Audit.Positions.Limits` redefined
- **`Percolator.Core.Audit.InitDex.Promises`** ([Percolator/Core/Audit/InitDex.lean:106](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Core/Audit/InitDex.lean#L106) → [Percolator/Core/Audit/InitDex.lean:106](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Core/Audit/InitDex.lean#L106))
  - `Percolator.Core.Audit.Positions.Limits` redefined
- **`Percolator.Core.Audit.InitDex.StartsBacked`** ([Percolator/Core/Audit/InitDex.lean:96](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Core/Audit/InitDex.lean#L96) → [Percolator/Core/Audit/InitDex.lean:96](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Core/Audit/InitDex.lean#L96))
  - 5. A dex that no market or portfolio names yet is sane, and its vault covers it: it owes nothing.
  - `Percolator.Core.Audit.Positions.Limits` redefined
- **`Percolator.Core.Audit.Never.AMarketStaysUntilItHasEnded`** ([Percolator/Core/Audit/Never.lean:82](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Core/Audit/Never.lean#L82) → [Percolator/Core/Audit/Never.lean:82](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Core/Audit/Never.lean#L82))
  - **2d. A market stays, with its rules and keys, until it has ended.** Its status only moves forward: active, winding down, resolved, and never further. So no operation changes a key or a rule, and a market goes only when nothing is left.
  - `Percolator.Core.Audit.Never.OnlyMarketCounters` redefined
- **`Percolator.Core.Audit.Never.RulesNeverChange`** ([Percolator/Core/Audit/Never.lean:56](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Core/Audit/Never.lean#L56) → [Percolator/Core/Audit/Never.lean:56](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Core/Audit/Never.lean#L56))
  - **2a. A market's rules never change**, from its creation until it is closed.
  - `Percolator.Core.Audit.Never.OnlyMarketCounters` redefined
- **`Percolator.Core.Audit.PortfolioText.OneOfThemWorks`** ([Percolator/Core/Audit/Portfolio.lean:249](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Core/Audit/Portfolio.lean#L249) → [Percolator/Core/Audit/Portfolio.lean:287](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Core/Audit/Portfolio.lean#L287))
  - 15. For every portfolio one of the two calls works, for anybody and without a signature: the refresh if nothing is broke, Op 12 if something is and every broke position meets sentence 14. Old prices, markets that wind down, claims in resolved markets and several broke positions do not block. Both calls need all my markets writable in one transaction. What it needs from the accounts is all listed…
  - `Percolator.Core.Audit.Positions.Limits` redefined
- **`Percolator.Core.Audit.Program.OnlyListed`** ([Percolator/Core/Audit/Program.lean:24](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Core/Audit/Program.lean#L24) → [Percolator/Core/Audit/Program.lean:24](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Core/Audit/Program.lean#L24))
  - A call that succeeds has instruction data, and its first byte is in the list. So an empty instruction and any other first byte are refused, whatever the accounts and the signers are.
  - `Percolator.Core.Audit.Program.opcodes` redefined
- **`Percolator.Core.Audit.TakeoverText.Promises`** ([Percolator/Core/Audit/Takeover.lean:190](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Core/Audit/Takeover.lean#L190) → [Percolator/Core/Audit/Takeover.lean:190](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Core/Audit/Takeover.lean#L190))
  - `Percolator.Core.Audit.Positions.Limits` redefined
- **`Percolator.Core.Audit.TakeoverText.PromisesNV`** ([Percolator/Core/Audit/Takeover.lean:195](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Core/Audit/Takeover.lean#L195) → [Percolator/Core/Audit/Takeover.lean:195](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Core/Audit/Takeover.lean#L195))
  - **The sentences are about something.** Successful calls, and one refused state, with real numbers. None of them is on a side that was cut, so the rounding of one contract does not occur in them.
  - `Percolator.Core.Audit.Positions.Limits` redefined
- **`Percolator.Core.Audit.TakeoverText.Works`** ([Percolator/Core/Audit/Takeover.lean:102](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Core/Audit/Takeover.lean#L102) → [Percolator/Core/Audit/Takeover.lean:102](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Core/Audit/Takeover.lean#L102))
  - 2. **Nobody is blocked.** A position that can be taken over is taken over by anybody who has the money, whatever its size and whatever its owner does. The number of positions in the market has 64 bits: it never gets near 2^63, because each one needs an account that somebody pays for.
  - `Percolator.Core.Audit.Positions.Limits` redefined
- **`Percolator.Core.Audit.TradeOp11.Promises`** ([Percolator/Core/Audit/TradeOp11.lean:93](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Core/Audit/TradeOp11.lean#L93) → [Percolator/Core/Audit/TradeOp11.lean:93](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Core/Audit/TradeOp11.lean#L93))
  - `Percolator.Core.Audit.Positions.Limits` redefined
- **`Percolator.Core.Audit.TradeOp11.ReducingAtTheMarkWorks`** ([Percolator/Core/Audit/TradeOp11.lean:80](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Core/Audit/TradeOp11.lean#L80) → [Percolator/Core/Audit/TradeOp11.lean:80](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Core/Audit/TradeOp11.lean#L80))
  - 16. **Two owners who only reduce at the mark always can.** Both hold the quantity and are ready. Then the call succeeds, however old the price is and however short they stay. Nothing is needed from anybody else. It covers markets that a liquidation has cut.
  - `Percolator.Core.Audit.Positions.Limits` redefined
- **`Percolator.Core.Audit.TradeOp11.TradingWorks`** ([Percolator/Core/Audit/TradeOp11.lean:89](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Core/Audit/TradeOp11.lean#L89) → [Percolator/Core/Audit/TradeOp11.lean:89](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Core/Audit/TradeOp11.lean#L89))
  - 17. **Every other trade works too**, with the same credit (`CanTrade`). In a market that a liquidation has cut, rounding can make a position slightly larger, so a small cushion on the margin is asked there (`cushion`). While one side has units and no contract left, nothing can be opened: `ClearPosition` ends that, and anybody may call it (`Portfolio`, 13). Who is not `Fresh` refreshes first, in t…
  - `Percolator.Core.Audit.Positions.Limits` redefined
- **`Percolator.Core.Audit.TradeOp23.AnsweredTradesWork`** ([Percolator/Core/Audit/TradeOp23.lean:179](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Core/Audit/TradeOp23.lean#L179) → [Percolator/Core/Audit/TradeOp23.lean:182](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Core/Audit/TradeOp23.lean#L182))
  - 18. **A call succeeds if the matcher answers well** and both can afford the answer (`CanTrade`), as in 17: also in a market that a liquidation has cut, with the same `cushion` and the same exception.
  - `Percolator.Core.Audit.Positions.Limits` redefined
- **`Percolator.Core.Audit.TradeOp23.Promises`** ([Percolator/Core/Audit/TradeOp23.lean:183](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Core/Audit/TradeOp23.lean#L183) → [Percolator/Core/Audit/TradeOp23.lean:186](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Core/Audit/TradeOp23.lean#L186))
  - `Percolator.Core.Audit.Positions.Limits` redefined
- **`Percolator.Core.Audit.TradeOp23.PromisesNV`** ([Percolator/Core/Audit/TradeOp23.lean:188](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Core/Audit/TradeOp23.lean#L188) → [Percolator/Core/Audit/TradeOp23.lean:191](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Core/Audit/TradeOp23.lean#L191))
  - The sentences are about something: a call that closes in one market and opens in another; one with "only reduce"; one that needs the credit; and one that meets everything that 18 asks for.
  - `Percolator.Core.Audit.Positions.Limits` redefined
- **`Percolator.Core.Audit.TradeText.CreditIsThere`** ([Percolator/Core/Audit/Trade.lean:247](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Core/Audit/Trade.lean#L247) → [Percolator/Core/Audit/Trade.lean:249](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Core/Audit/Trade.lean#L249))
  - 19. **At any one moment the credit is there**: the credits of all portfolios in one market add up to at most what the market can pay. (Over time it is not reserved, see `credit`.)
  - `Percolator.Core.Audit.Positions.Limits` redefined
- **`Percolator.Core.Audit.Withdraw.Promises`** ([Percolator/Core/Audit/WithdrawCollateral.lean:134](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Core/Audit/WithdrawCollateral.lean#L134) → [Percolator/Core/Audit/WithdrawCollateral.lean:139](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Core/Audit/WithdrawCollateral.lean#L139))
  - `Percolator.Core.Audit.Withdraw.YourFreeMoneyPays` redefined
- **`Percolator.Governance.Audit.AllPromises`** ([Percolator/Governance/Audit/Governance.lean:18](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Governance/Audit/Governance.lean#L18) → [Percolator/Governance/Audit/Governance.lean:18](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Governance/Audit/Governance.lean#L18))
  - `Percolator.Governance.Audit.DecidePromises` redefined
  - `Percolator.Governance.Audit.HistoryPromisesNV` redefined
  - `Percolator.Governance.Audit.OnlyItSignsForTheVaults` redefined
  - `Percolator.Governance.Audit.TheVaultHoldsEveryStake` redefined
  - `Percolator.Governance.Audit.Vote.Effect` redefined
  - `Percolator.Governance.Audit.VotedCoinsStay` redefined
- **`Percolator.Governance.Audit.HistoryPromises`** ([Percolator/Governance/Audit/History.lean:171](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Governance/Audit/History.lean#L171) → [Percolator/Governance/Audit/History.lean:181](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Governance/Audit/History.lean#L181))
  - `Percolator.Governance.Audit.OnlyItSignsForTheVaults` redefined
  - `Percolator.Governance.Audit.TheVaultHoldsEveryStake` redefined
  - `Percolator.Governance.Audit.VotedCoinsStay` redefined
- **`Percolator.Governance.Audit.VotePromises`** ([Percolator/Governance/Audit/Vote.lean:93](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Governance/Audit/Vote.lean#L93) → [Percolator/Governance/Audit/Vote.lean:100](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Governance/Audit/Vote.lean#L100))
  - `Percolator.Governance.Audit.Vote.Effect` redefined
- **`Percolator.Insurance.Audit.Deposit.CoreAccepts`** → `Percolator.BufferPools.Audit.Deposit.CoreAccepts` ([Percolator/Insurance/Audit/InsuranceDeposit.lean:100](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Insurance/Audit/InsuranceDeposit.lean#L100) → [Percolator/BufferPools/Audit/BufferPoolsDeposit.lean:102](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/BufferPools/Audit/BufferPoolsDeposit.lean#L102))
  - Core accepts this payment. The accounts that Core may write to are not programs.
  - `Percolator.Insurance.Audit.Shown` redefined
- **`Percolator.Insurance.Audit.InsurancePromises`** → `Percolator.BufferPools.Audit.BufferPoolsPromises` ([Percolator/Insurance/Audit/InsuranceAll.lean:36](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Insurance/Audit/InsuranceAll.lean#L36) → [Percolator/BufferPools/Audit/BufferPoolsAll.lean:36](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/BufferPools/Audit/BufferPoolsAll.lean#L36))
  - `Percolator.Core.Audit.Exit.TokenInOrder` redefined
  - `Percolator.Insurance.Audit.Request.IsQueued` redefined
  - `Percolator.Insurance.Audit.ShareValue.EverybodyLeavesThePool` redefined
  - `Percolator.Insurance.Audit.ShareValue.MayLeave` redefined
  - `Percolator.Insurance.Audit.ShareValue.Promises` redefined
- **`Percolator.Insurance.Audit.Request.Promises`** → `Percolator.BufferPools.Audit.Request.Promises` ([Percolator/Insurance/Audit/InsuranceRequest.lean:83](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Insurance/Audit/InsuranceRequest.lean#L83) → [Percolator/BufferPools/Audit/BufferPoolsRequest.lean:84](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/BufferPools/Audit/BufferPoolsRequest.lean#L84))
  - `Percolator.Insurance.Audit.Request.IsQueued` redefined
- **`Percolator.Insurance.Audit.Withdraw.CoreAccepts`** → `Percolator.BufferPools.Audit.Withdraw.CoreAccepts` ([Percolator/Insurance/Audit/InsuranceWithdraw.lean:147](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Insurance/Audit/InsuranceWithdraw.lean#L147) → [Percolator/BufferPools/Audit/BufferPoolsWithdraw.lean:157](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/BufferPools/Audit/BufferPoolsWithdraw.lean#L157))
  - Core accepts this payment, whatever program it is. The accounts that Core may write to are not programs.
  - `Percolator.Insurance.Audit.Shown` redefined
- **`Percolator.Matchers.Audit.MatchersAllPromises`** ([Percolator/Matchers/Audit/MatchersAll.lean:27](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Matchers/Audit/MatchersAll.lean#L27) → [Percolator/Matchers/Audit/MatchersAll.lean:29](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Matchers/Audit/MatchersAll.lean#L29))
  - Master security bundle across both companion matchers.
  - `Percolator.Matchers.Audit.LimitBookPromises` redefined
  - `Percolator.Matchers.Audit.PropAmmPromises` redefined
- **`Percolator.Oracles.Audit.AdapterCrank.AlwaysWhenThereIsOne`** ([Percolator/Oracles/Audit/AdapterCrank.lean:112](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Oracles/Audit/AdapterCrank.lean#L112) → [Percolator/Oracles/Audit/AdapterCrank.lean:107](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Oracles/Audit/AdapterCrank.lean#L107))
  - 2. And whenever there is a price and the market can take it, it gets it.
  - `Percolator.Oracles.Audit.AdapterCrank.Facts` redefined
- **`Percolator.Oracles.Audit.AdapterCrank.Promises`** ([Percolator/Oracles/Audit/AdapterCrank.lean:198](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Oracles/Audit/AdapterCrank.lean#L198) → [Percolator/Oracles/Audit/AdapterCrank.lean:188](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Oracles/Audit/AdapterCrank.lean#L188))
  - `Percolator.Oracles.Audit.AdapterCrank.Facts` redefined
  - `Percolator.Oracles.Audit.AdapterCrank.SomeCallSucceeds` redefined
  - `Percolator.Oracles.Audit.AdapterRead.Young` gone
- **`Percolator.Oracles.Audit.AdapterCrank.ThePrice`** ([Percolator/Oracles/Audit/AdapterCrank.lean:109](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Oracles/Audit/AdapterCrank.lean#L109) → [Percolator/Oracles/Audit/AdapterCrank.lean:104](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Oracles/Audit/AdapterCrank.lean#L104))
  - 1. The market gets nothing but the price now, moved as above. So a market's first mark is exactly the price of the feed (or its average), and before the feed's first publication there is no price (`firstPrice` and `notBeforeFirstPublication` in `Proofs/AdapterCrank.lean`).
  - `Percolator.Oracles.Audit.AdapterCrank.Facts` redefined
- **`Percolator.Oracles.Audit.AdapterHistory.Promises`** ([Percolator/Oracles/Audit/AdapterHistory.lean:77](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Oracles/Audit/AdapterHistory.lean#L77) → [Percolator/Oracles/Audit/AdapterHistory.lean:77](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Oracles/Audit/AdapterHistory.lean#L77))
  - `Percolator.Oracles.Audit.AdapterHistory.settings` redefined
- **`Percolator.Oracles.Audit.AdapterHistory.SettingsStay`** ([Percolator/Oracles/Audit/AdapterHistory.lean:39](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Oracles/Audit/AdapterHistory.lean#L39) → [Percolator/Oracles/Audit/AdapterHistory.lean:39](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Oracles/Audit/AdapterHistory.lean#L39))
  - 2. An adapter is never closed, and its settings never change: the market and its program, the feeds, their owners and formats, all limits, and the bump of the address that signs.
  - `Percolator.Oracles.Audit.AdapterHistory.settings` redefined
- **`Percolator.Oracles.Audit.AdapterRecord.Promises`** ([Percolator/Oracles/Audit/AdapterRecord.lean:152](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Oracles/Audit/AdapterRecord.lean#L152) → [Percolator/Oracles/Audit/AdapterRecord.lean:149](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Oracles/Audit/AdapterRecord.lean#L149))
  - `Percolator.Oracles.Audit.AdapterRecord.NotesTheFeed` redefined
  - `Percolator.Oracles.Audit.AdapterRecord.TheNewAverage` redefined
- **`Percolator.Oracles.Audit.EwmaOracle.Promises`** ([Percolator/Oracles/Audit/EwmaOracle.lean:50](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Oracles/Audit/EwmaOracle.lean#L50) → [Percolator/Oracles/Audit/EwmaOracle.lean:50](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Oracles/Audit/EwmaOracle.lean#L50))
  - `Percolator.Oracles.Audit.EwmaCrank.Promises` redefined
- **`Percolator.Reward.Audit.EveryBidderPaid.EveryBidderIsPaid`** ([Percolator/Reward/Audit/EveryBidderPaid.lean:145](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Reward/Audit/EveryBidderPaid.lean#L145) → [Percolator/Reward/Audit/EveryBidderPaid.lean:147](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Reward/Audit/EveryBidderPaid.lean#L147))
  - **Once an epoch is over, everybody who bid is paid, and nobody can hold it up.** The running epoch of a reward is over, and nobody has settled it. Then one call that nobody signs settles it, whoever sends it. After it any open receipts of this reward, those of the running epoch and those of earlier ones, can all be claimed, in any order, in the same slot. What each is owed is known before the set…
  - `Percolator.Reward.Audit.EveryBidderPaid.BidsInOrder` redefined
  - `Percolator.Reward.Audit.EveryBidderPaid.QuoteInOrder` redefined
  - `Percolator.Reward.Audit.History.Backed` redefined
  - `Percolator.Reward.Audit.History.CoreRuns` gone
  - `Percolator.Reward.Audit.History.MoneyStep` redefined
  - `Percolator.Reward.Audit.History.OwnAuthority` redefined
  - `Percolator.Reward.Audit.InitReward.wrappedSol` redefined
- **`Percolator.Reward.Audit.EveryBidderPaid.EveryShareIsPaid`** ([Percolator/Reward/Audit/EveryBidderPaid.lean:134](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Reward/Audit/EveryBidderPaid.lean#L134) → [Percolator/Reward/Audit/EveryBidderPaid.lean:136](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Reward/Audit/EveryBidderPaid.lean#L136))
  - **Everybody whose epoch is settled can be paid at the same time.** Whatever anybody did before: take any open receipts of settled epochs of one reward, of one or of many epochs, in any order. If each bidder signs their claim, every one of them succeeds, also the last, and `AllPaid` says who gets what: each receipt its share, no more, no less. A share can be 0 (a small bid): then the claim still c…
  - `Percolator.Reward.Audit.EveryBidderPaid.QuoteInOrder` redefined
  - `Percolator.Reward.Audit.History.Backed` redefined
  - `Percolator.Reward.Audit.History.CoreRuns` gone
  - `Percolator.Reward.Audit.History.MoneyStep` redefined
  - `Percolator.Reward.Audit.History.OwnAuthority` redefined
- **`Percolator.Reward.Audit.History.ClaimNeverStuck`** ([Percolator/Reward/Audit/History.lean:159](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Reward/Audit/History.lean#L159) → [Percolator/Reward/Audit/History.lean:178](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Reward/Audit/History.lean#L178))
  - 8. A bidder can always collect: `ClaimQuote` of an open receipt of a settled epoch, signed by its bidder, with the reward's quote vault and mint, succeeds. `TokensReady` asks what the token program does of the three accounts. That the vault holds the payment is proved, not assumed: only the rest of `TokensReady` is asked, once it does.
  - `Percolator.Reward.Audit.History.Backed` redefined
  - `Percolator.Reward.Audit.History.CoreRuns` gone
  - `Percolator.Reward.Audit.History.MoneyStep` redefined
  - `Percolator.Reward.Audit.History.OwnAuthority` redefined
- **`Percolator.Reward.Audit.History.EscrowHoldsBids`** ([Percolator/Reward/Audit/History.lean:133](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Reward/Audit/History.lean#L133) → [Percolator/Reward/Audit/History.lean:152](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Reward/Audit/History.lean#L152))
  - 6. While an epoch is not settled, the escrow holds all the tokens bid in it. For wrapped SOL the escrow also holds, in SOL, more than was bid. And the escrow is an SPL Token account of the target mint.
  - `Percolator.Reward.Audit.History.Backed` redefined
  - `Percolator.Reward.Audit.History.CoreRuns` gone
  - `Percolator.Reward.Audit.History.MoneyStep` redefined
  - `Percolator.Reward.Audit.History.OwnAuthority` redefined
  - `Percolator.Reward.Audit.InitReward.wrappedSol` redefined
- **`Percolator.Reward.Audit.History.Promises`** ([Percolator/Reward/Audit/History.lean:201](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Reward/Audit/History.lean#L201) → [Percolator/Reward/Audit/History.lean:220](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Reward/Audit/History.lean#L220))
  - `Percolator.Reward.Audit.History.Backed` redefined
  - `Percolator.Reward.Audit.History.CoreRuns` gone
  - `Percolator.Reward.Audit.History.EscrowNeverHanded` redefined
  - `Percolator.Reward.Audit.History.MoneyStep` redefined
  - `Percolator.Reward.Audit.History.NeverStuck` redefined
  - `Percolator.Reward.Audit.History.OwnAuthority` redefined
  - `Percolator.Reward.Audit.History.RewardFixed` redefined
  - `Percolator.Reward.Audit.History.VaultCoversDebts` redefined
  - `Percolator.Reward.Audit.InitReward.wrappedSol` redefined
- **`Percolator.Reward.Audit.History.SolBidsLeave`** ([Percolator/Reward/Audit/History.lean:191](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Reward/Audit/History.lean#L191) → [Percolator/Reward/Audit/History.lean:210](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Reward/Audit/History.lean#L210))
  - 12. Bids in wrapped SOL are gone as SOL too: after the settlement the escrow is still there, with exactly the bids less, and they went by a call to the incinerator. Of the incinerator's own balance nothing is said: the sentence stops at the call.
  - `Percolator.Reward.Audit.History.Backed` redefined
  - `Percolator.Reward.Audit.History.CoreRuns` gone
  - `Percolator.Reward.Audit.History.MoneyStep` redefined
  - `Percolator.Reward.Audit.History.OwnAuthority` redefined
- **`Percolator.Reward.Audit.InitReward.ConfigRecords`** ([Percolator/Reward/Audit/InitReward.lean:144](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Reward/Audit/InitReward.lean#L144) → [Percolator/Reward/Audit/InitReward.lean:150](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Reward/Audit/InitReward.lean#L150))
  - 2. The config holds exactly this record: what was checked, the four numbers, the canonical bump of the reward authority, and zero everywhere else.
  - `Percolator.Reward.Audit.InitReward.record` redefined
- **`Percolator.Reward.Audit.InitReward.OnlyIf`** ([Percolator/Reward/Audit/InitReward.lean:127](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Reward/Audit/InitReward.lean#L127) → [Percolator/Reward/Audit/InitReward.lean:134](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Reward/Audit/InitReward.lean#L134))
  - 1. Nothing else succeeds.
  - `Percolator.Reward.Audit.InitReward.Allowed` redefined
  - `Percolator.Reward.Audit.InitReward.wrappedSol` redefined
- **`Percolator.Reward.Audit.InitReward.Promises`** ([Percolator/Reward/Audit/InitReward.lean:173](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Reward/Audit/InitReward.lean#L173) → [Percolator/Reward/Audit/InitReward.lean:179](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Reward/Audit/InitReward.lean#L179))
  - `Percolator.Reward.Audit.InitReward.Allowed` redefined
  - `Percolator.Reward.Audit.InitReward.record` redefined
  - `Percolator.Reward.Audit.InitReward.wrappedSol` redefined
- **`Percolator.Reward.Audit.InitReward.PromisesNV`** ([Percolator/Reward/Audit/InitReward.lean:175](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Reward/Audit/InitReward.lean#L175) → [Percolator/Reward/Audit/InitReward.lean:181](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Reward/Audit/InitReward.lean#L181))
  - `Percolator.Reward.Audit.InitReward.Allowed` redefined
  - `Percolator.Reward.Audit.InitReward.wrappedSol` redefined
- **`Percolator.Reward.Audit.InitReward.SetUpWorks`** ([Percolator/Reward/Audit/InitReward.lean:166](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Reward/Audit/InitReward.lean#L166) → [Percolator/Reward/Audit/InitReward.lean:172](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Reward/Audit/InitReward.lean#L172))
  - 5. A setup that is ready is never refused.
  - `Percolator.Reward.Audit.InitReward.Allowed` redefined
  - `Percolator.Reward.Audit.InitReward.wrappedSol` redefined
- **`Percolator.Reward.Audit.Program.OnlyListed`** ([Percolator/Reward/Audit/Program.lean:19](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Reward/Audit/Program.lean#L19) → [Percolator/Reward/Audit/Program.lean:20](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Reward/Audit/Program.lean#L20))
  - A call that succeeds has instruction data, and its first byte is in the list. So an empty instruction and any other first byte are refused, whatever the accounts and the signers are.
  - `Percolator.Reward.Audit.Program.opcodes` redefined
- **`Percolator.Reward.Audit.SettleEpoch.Promises`** ([Percolator/Reward/Audit/SettleEpoch.lean:177](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Reward/Audit/SettleEpoch.lean#L177) → [Percolator/Reward/Audit/SettleEpoch.lean:176](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Reward/Audit/SettleEpoch.lean#L176))
  - `Percolator.Reward.Audit.SettleEpoch.NothingElseChanges` redefined
  - `Percolator.Reward.Audit.SettleEpoch.PotIsShared` redefined

## New promise (38)

Only in the new revision.

- **`Percolator.Core.Audit.CloseEmptiedText.Effect`** ([Percolator/Core/Audit/CloseThin.lean:91](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Core/Audit/CloseThin.lean#L91))
- **`Percolator.Core.Audit.CloseEmptiedText.OnlyIf`** ([Percolator/Core/Audit/CloseThin.lean:89](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Core/Audit/CloseThin.lean#L89))
- **`Percolator.Core.Audit.CloseEmptiedText.Works`** ([Percolator/Core/Audit/CloseThin.lean:90](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Core/Audit/CloseThin.lean#L90))
- **`Percolator.Core.Audit.CloseThinText.NoFreeRide`** ([Percolator/Core/Audit/CloseThin.lean:55](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Core/Audit/CloseThin.lean#L55))
  - **No free ride.** Below its required margin, anybody can take a position over. Once less than one price step is left at stake, anybody can close it. A takeover is `Takeover.Works` (sentence 2, "Nobody is blocked"; who can be taken over is `CanBeTaken`). Below its required margin means: the lock of the position is not full, and either all my money and unpaid gains are less than all my margins toge…
- **`Percolator.Core.Audit.Exit.AlwaysCanClose`** ([Percolator/Core/Audit/Exit.lean:261](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Core/Audit/Exit.lean#L261))
  - **You can always close your account.** If you have no positions, you can close it, and you get what is left in it and the rent. Two instructions of yours do it: take out all (`Withdraw.ALL`), then close (Op 19), the second right after the first. Sign both in one transaction, so that nothing comes between them. Neither says how much is there, so whoever pays into your portfolio before that does no…
- **`Percolator.Core.Audit.Headline.AQuickKeeperSavesTheBankruptcyBuffer`** ([Percolator/Core/Audit/Headline.lean:453](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Core/Audit/Headline.lean#L453))
  - **4i. The first updates after a keeper's visit cost the bankruptcy buffer nothing.** A keeper refreshed everybody and took over every position whose lock was not full, so all locks are full. `quick` is what happens next: at most `free` price updates, as many as a margin pays for, and no side of the market is cut before any of its steps. `late` is all that happens after that, whatever it is. Then…
- **`Percolator.Core.Audit.Headline.FundingUnderTheCap`** ([Percolator/Core/Audit/Headline.lean:503](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Core/Audit/Headline.lean#L503))
  - **4j. Funding has a ceiling.** Over any history, with whatever trades and however many or few price updates: what funding takes from a contract is at most the highest price of that time, times what was owed at the start plus the largest premium (`Funding.top`: the smaller of the funding cap and `maxMoveBps`) for every slot that passed. `Cranks.Price.perUnit` turns premium-slots times a price into…
- **`Percolator.Core.Audit.Never.AMarketDoesNotEndInAMoment`** ([Percolator/Core/Audit/Never.lean:90](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Core/Audit/Never.lean#L90))
  - **2e. A market does not end in a moment.** From a chain where it is active to one where it is resolved, at least one slot passes: the wind-down and the resolving are never in the same slot.
- **`Percolator.Core.Audit.NoRugText.BankruptcyBufferStays`** ([Percolator/Core/Audit/NoRug.lean:116](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Core/Audit/NoRug.lean#L116))
  - **No rug, 4.** `floor`: the least that the positions ask on the way.
- **`Percolator.Core.Audit.NoRugText.GainsStayBacked`** ([Percolator/Core/Audit/NoRug.lean:79](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Core/Audit/NoRug.lean#L79))
  - **No rug, 3.** Over any history in which the market is not resolved: the money behind the gains of these traders falls by no more than what they were paid and what their losses took from those gains.
- **`Percolator.Core.Audit.NoRugText.LockStays`** ([Percolator/Core/Audit/NoRug.lean:99](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Core/Audit/NoRug.lean#L99))
  - **No rug, 1.** `floor`: the lowest margin that the position has on the way.
- **`Percolator.Core.Audit.NoRugText.NoRug`** ([Percolator/Core/Audit/NoRug.lean:123](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Core/Audit/NoRug.lean#L123))
  - **NO RUG.**
- **`Percolator.Core.Audit.PortfolioText.ClosesExactlyWhatGoes`** ([Percolator/Core/Audit/Portfolio.lean:228](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Core/Audit/Portfolio.lean#L228))
  - 11. Op 12 closes exactly the broke positions and the spent ones, all of them in one call. It is refused if money is left free. Of a closed position nothing is left, and I have no free money left either. With nothing free and nothing broke or thin it succeeds and does what a refresh does. So a position becomes bad debt only if its unpaid gain, its own locked money and my free money cannot pay its…
- **`Percolator.Core.Audit.PotPayout.NothingAskedWithoutPositions`** ([Percolator/Core/Audit/PotPayout.lean:143](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Core/Audit/PotPayout.lean#L143))
  - 6. In every market that the program made: once no position is open, the positions ask nothing of the bankruptcy buffer.
- **`Percolator.Governance.Audit.Veto.LargerShareIsEnough`** ([Percolator/Governance/Audit/Decide.lean:91](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Governance/Audit/Decide.lean#L91))
  - 5. Whoever has more than half of all coins, and a larger share of them than the target had, has enough votes for a veto, however many coins were burned before the veto was opened.
- **`Percolator.Incentives.Claim.AccountCounts`** ([Percolator/Incentives/Audit/Claim.lean:57](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Incentives/Audit/Claim.lean#L57))
  - A claim with fewer or more than the eight accounts is refused.
- **`Percolator.Incentives.Submit.KeepsEarned`** ([Percolator/Incentives/Audit/Submit.lean:51](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Incentives/Audit/Submit.lean#L51))
  - Asking costs nothing already earned: a submission adds at least what one in the slot of asking would have added.
- **`Percolator.Incentives.Submit.NothingAfterAsking`** ([Percolator/Incentives/Audit/Submit.lean:55](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Incentives/Audit/Submit.lean#L55))
  - Asked shares earn nothing after that slot: with every share asked for, a submission adds what the shares earned up to it, however late the submission comes.
- **`Percolator.Incentives.TimeToVeto`** ([Percolator/Incentives/Audit/History.lean:238](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Incentives/Audit/History.lean#L238))
  - There is always at least one whole epoch to send a veto: every slot from the apply to `activationDelayEpochs ≥ 1` epochs' worth of slots later comes before the start, also when the apply is in the last slot of an epoch. In all of those slots the three veto sentences below apply.
- **`Percolator.Incentives.TwoVotingPeriodsBeforeAChange`** ([Percolator/Incentives/Audit/History.lean:318](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Incentives/Audit/History.lean#L318))
  - A change of a rate, of a weight or a new target starts at least two voting periods after it was applied: every slot from the apply to two voting periods later comes before the start. `d₁` is the successful `Init` that started the distributor, and `d` comes after it.
- **`Percolator.Incentives.VetoStopsAdd`** ([Percolator/Incentives/Audit/History.lean:291](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Incentives/Audit/History.lean#L291))
  - A veto in time stops a new target, whatever ran in between: nothing changes the target while its first weight waits. The one exception is that it was already closed by `VetoAdd`. The rent goes to the one who paid for it.
- **`Percolator.Incentives.VetoStopsRate`** ([Percolator/Incentives/Audit/History.lean:266](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Incentives/Audit/History.lean#L266))
  - A veto in time stops a new rate. `VetoRate` succeeds, unless the config no longer names the proposal: then an earlier `VetoRate` took it out, or a later proposal replaced it, and there is nothing left to stop.
- **`Percolator.Incentives.VetoStopsWeight`** ([Percolator/Incentives/Audit/History.lean:279](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Incentives/Audit/History.lean#L279))
  - The same for a new weight of a target.
- **`Percolator.Incentives.VetoedNeverApplied`** ([Percolator/Incentives/Audit/History.lean:247](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Incentives/Audit/History.lean#L247))
  - A proposal that was vetoed is never applied from then on: no rate, weight or new target of it.
- **`Percolator.LimitBook.Audit.EmptyRefused`** ([Percolator/Matchers/Audit/LimitBook.lean:242](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Matchers/Audit/LimitBook.lean#L242))
  - A call that succeeds has instruction data: an empty instruction is refused, whatever the accounts and the signers are.
- **`Percolator.LimitBook.Audit.Trade.TradeGoesThrough`** ([Percolator/Matchers/Audit/LimitBookTrade.lean:61](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Matchers/Audit/LimitBookTrade.lean#L61))
  - **The trade goes through.** `Allowed` is what Core asks of every call of Op 23; `CanTrade`: both can afford the fills.
- **`Percolator.LimitBook.Audit.Trade.TradeGoesThroughNV`** ([Percolator/Matchers/Audit/LimitBookTrade.lean:68](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Matchers/Audit/LimitBookTrade.lean#L68))
  - The sentence is about something: one trade that meets everything it asks.
- **`Percolator.Oracles.Audit.EwmaCrank.UnderAPenny`** ([Percolator/Oracles/Audit/EwmaCrank.lean:292](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Oracles/Audit/EwmaCrank.lean#L292))
  - 11. **A market under $0.01 goes old.** From a mark and a last good price of $0.01, a crank is taken only with a good feed of $0.01 or more. And the crank that brings the mark to $0.01 with a good feed under it leaves the last good price there. A refused crank changes nothing, so after the market's age limit anybody can start the wind-down (Core Op 14), and the market ends at $0.01.
- **`Percolator.PropAmm.Audit.EmptyRefused`** ([Percolator/Matchers/Audit/PropAmm.lean:154](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Matchers/Audit/PropAmm.lean#L154))
  - A call that succeeds has instruction data: an empty instruction is refused, whatever the accounts and the signers are.
- **`Percolator.PropAmm.Audit.TakerPaysAtMostTheWidestDistance`** ([Percolator/Matchers/Audit/PropAmm.lean:333](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Matchers/Audit/PropAmm.lean#L333))
  - **The taker pays at most that distance** beyond the worse of mark and real price. So a price is off the real price by at most the gap between the two and the distance, and off the mark by at most the request's band (`QuoteGood`).
- **`Percolator.PropAmm.Audit.Trade.TradeGoesThrough`** ([Percolator/Matchers/Audit/PropAmmTrade.lean:40](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Matchers/Audit/PropAmmTrade.lean#L40))
  - **The trade goes through.** `Allowed` is what Core asks of every call of Op 23; `CanTrade`: both can afford the fills.
- **`Percolator.PropAmm.Audit.Trade.TradeGoesThroughNV`** ([Percolator/Matchers/Audit/PropAmmTrade.lean:47](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Matchers/Audit/PropAmmTrade.lean#L47))
  - The sentence is about something: one trade that meets everything it asks.
- **`Percolator.PropAmm.Audit.WithCore.NeverWorseThanTheRealPrice`** ([Percolator/Matchers/Audit/PropAmmWithCore.lean:53](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Matchers/Audit/PropAmmWithCore.lean#L53))
  - **2.** The real price or better, by at least the age part: the noted price as it stood in your context before the trade, young enough then, and on top of it `staleCentiBps` for each second or slot of its age, as a share of the mark.
- **`Percolator.PropAmm.Audit.WithCore.TakerPaysAtMostTheWidestDistance`** ([Percolator/Matchers/Audit/PropAmmWithCore.lean:69](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Matchers/Audit/PropAmmWithCore.lean#L69))
  - **4.** The taker pays at most the widest distance beyond the worse of the mark and the price noted in the context before the trade.
- **`Percolator.Reward.Audit.Collect.NothingElseChanges`** ([Percolator/Reward/Audit/Collect.lean:98](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Reward/Audit/Collect.lean#L98))
  - 4. The instruction writes nothing of its own: no account changes other than, when something is claimed, the accounts that the call may write. What it does to them is Percolator's promise.
- **`Percolator.Reward.Audit.Collect.OnlyIf`** ([Percolator/Reward/Audit/Collect.lean:80](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Reward/Audit/Collect.lean#L80))
  - 1. Nothing else succeeds, also not with fewer or more than nine accounts.
- **`Percolator.Reward.Audit.Collect.Promises`** ([Percolator/Reward/Audit/Collect.lean:101](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Reward/Audit/Collect.lean#L101))
- **`Percolator.Reward.Audit.Collect.Works`** ([Percolator/Reward/Audit/Collect.lean:84](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Reward/Audit/Collect.lean#L84))
  - 2. An allowed `Collect` succeeds, if the instruction grants what the claim writes and the core program accepts the claim.

## Only the English changed (31)

The formal statement is the same; the comment above it is not.

- **`Percolator.Core.Audit.Headline.OneStepPerUpdate`** ([Percolator/Core/Audit/Headline.lean:384](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Core/Audit/Headline.lean#L384) → [Percolator/Core/Audit/Headline.lean:420](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Core/Audit/Headline.lean#L420))
  - **4h. Each price update costs the bankruptcy buffer at most one step.** Start where no position of the market owes more than its unpaid gain and locked money: for example right after every position was refreshed, or in a new market. From there, whatever anybody does or leaves undone, the bankruptcy buffer pays at most, per price update, `maxMoveBps` of what the larger side is worth at the mark, p…
- **`Percolator.Core.Audit.Never.LendsOnlyUpToTheLimit`** ([Percolator/Core/Audit/Never.lean:144](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Core/Audit/Never.lean#L144) → [Percolator/Core/Audit/Never.lean:161](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Core/Audit/Never.lean#L161))
  - **7. A market lends no more of its cross-margin buffer than its limit.** Whenever what it has lent grows, it is afterwards at most `maxFrontBps` of what lies there and what is lent. Also in a market without a cross-margin buffer key.
- **`Percolator.Core.Audit.PortfolioText.GainsPaidOrKept`** ([Percolator/Core/Audit/Portfolio.lean:140](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Core/Audit/Portfolio.lean#L140) → [Percolator/Core/Audit/Portfolio.lean:165](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Core/Audit/Portfolio.lean#L165))
  - 5. A gain is paid at once and in full if the market is active and can pay everything that it owes. If it is active and cannot, I am paid what its pool holds beyond what it owes everybody else, and the rest stays booked for me (`paid`). The cross-margin buffer is lent only to pay in full. WARNING: so who is refreshed first can be paid where a later winner is not. Anybody may refresh any winner. `H…
- **`Percolator.Core.Audit.PotPayout.Works`** ([Percolator/Core/Audit/PotPayout.lean:94](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Core/Audit/PotPayout.lean#L94) → [Percolator/Core/Audit/PotPayout.lean:119](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Core/Audit/PotPayout.lean#L119))
  - 2. The key holder is paid whenever the amount is in the pot and, for cross-margin buffer, no gain needs it, and, for the bankruptcy buffer, the open positions do not ask for it. `LocalTxSetup` adds to `Allowed` only Solana's limits on the size of the accounts and of the instruction data.
- **`Percolator.Incentives.ProposalUsedOnce`** ([Percolator/Incentives/Audit/History.lean:205](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Incentives/Audit/History.lean#L205) → [Percolator/Incentives/Audit/History.lean:208](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Incentives/Audit/History.lean#L208))
  - A distributor puts a proposal into force at most once, ever: not twice by one op or by two, also after the mark or the target is closed, over any history of both programs and any others. The number is enough to name a proposal: the config names one realm, and Governance gives a number only once in a realm (`OneProposalPerNumber` in Percolator/Governance/Audit/History.lean). A target that was adde…
- **`Percolator.Insurance.Audit.Deposit.AsksCoreForPayment`** → `Percolator.BufferPools.Audit.Deposit.AsksCoreForPayment` ([Percolator/Insurance/Audit/InsuranceDeposit.lean:113](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Insurance/Audit/InsuranceDeposit.lean#L113) → [Percolator/BufferPools/Audit/BufferPoolsDeposit.lean:115](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/BufferPools/Audit/BufferPoolsDeposit.lean#L115))
  - 2. The only call is one to Core, which accepted it: move exactly `amount` from the source to a different vault account, for this market. Opcode 8 pays into the cross-margin buffer and 24 into the bankruptcy buffer. Only the owner signs. That the money then arrives is not said here: this holds for any program in Core's place, also one that moves nothing. With the real Core it arrives (7).
- **`Percolator.Insurance.Audit.Deposit.MarketTakesMoney`** → `Percolator.BufferPools.Audit.Deposit.MarketTakesMoney` ([Percolator/Insurance/Audit/InsuranceDeposit.lean:74](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Insurance/Audit/InsuranceDeposit.lean#L74) → [Percolator/BufferPools/Audit/BufferPoolsDeposit.lean:76](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/BufferPools/Audit/BufferPoolsDeposit.lean#L76))
  - The pool's market is there and active: not closed, and not replaced by a new one at the same address. For an cross-margin buffer pool, no cross-margin buffer cash is lent out.
- **`Percolator.Insurance.Audit.Deposit.OpensAgain`** → `Percolator.BufferPools.Audit.Deposit.OpensAgain` ([Percolator/Insurance/Audit/InsuranceDeposit.lean:164](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Insurance/Audit/InsuranceDeposit.lean#L164) → [Percolator/BufferPools/Audit/BufferPoolsDeposit.lean:166](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/BufferPools/Audit/BufferPoolsDeposit.lean#L166))
  - 9. A pool that losses have closed opens again. There is a bankruptcy buffer pool that refuses a deposit although all else is in order, in which a holder forfeits their worthless shares, and which then takes it. (`shut` and `again` are the same deposit before and after.)
- **`Percolator.Insurance.Audit.Deposit.SomeCallSucceeds`** → `Percolator.BufferPools.Audit.Deposit.SomeCallSucceeds` ([Percolator/Insurance/Audit/InsuranceDeposit.lean:157](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Insurance/Audit/InsuranceDeposit.lean#L157) → [Percolator/BufferPools/Audit/BufferPoolsDeposit.lean:159](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/BufferPools/Audit/BufferPoolsDeposit.lean#L159))
  - 8. There are examples that work: into a cross-margin buffer pool that has shares, with a receipt in use, and a first deposit into a bankruptcy buffer pool with an unused receipt. And for both kinds one with the real Core.
- **`Percolator.Insurance.Audit.Deposit.TheMoneyArrives`** → `Percolator.BufferPools.Audit.Deposit.TheMoneyArrives` ([Percolator/Insurance/Audit/InsuranceDeposit.lean:149](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Insurance/Audit/InsuranceDeposit.lean#L149) → [Percolator/BufferPools/Audit/BufferPoolsDeposit.lean:151](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/BufferPools/Audit/BufferPoolsDeposit.lean#L151))
  - 7. If Core is the real one, the money arrives: exactly `amount` leaves your token account for the vault of the dex, the market's cross-margin buffer or bankruptcy buffer, by the kind of the pool, is that much larger, and the rest of the market is the same, also what is lent out. `committed` is the chain right after the instruction.
- **`Percolator.Insurance.Audit.Forfeit.SomeCallSucceeds`** → `Percolator.BufferPools.Audit.Forfeit.SomeCallSucceeds` ([Percolator/Insurance/Audit/InsuranceForfeit.lean:65](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Insurance/Audit/InsuranceForfeit.lean#L65) → [Percolator/BufferPools/Audit/BufferPoolsForfeit.lean:66](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/BufferPools/Audit/BufferPoolsForfeit.lean#L66))
  - 5. There are examples that work: with a market that is gone, and with a market that has no cross-margin buffer left.
- **`Percolator.Insurance.Audit.Request.SomeCallSucceeds`** → `Percolator.BufferPools.Audit.Request.SomeCallSucceeds` ([Percolator/Insurance/Audit/InsuranceRequest.lean:79](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Insurance/Audit/InsuranceRequest.lean#L79) → [Percolator/BufferPools/Audit/BufferPoolsRequest.lean:80](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/BufferPools/Audit/BufferPoolsRequest.lean#L80))
  - 4. There are examples that work, for a cross-margin buffer pool with money lent out and for a bankruptcy buffer pool.
- **`Percolator.Insurance.Audit.ShareValue.BufferFallsOnlyByLosses`** → `Percolator.BufferPools.Audit.ShareValue.BankruptcyBufferFallsOnlyByLosses` ([Percolator/Insurance/Audit/ShareValue.lean:195](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Insurance/Audit/ShareValue.lean#L195) → [Percolator/BufferPools/Audit/ShareValue.lean:203](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/BufferPools/Audit/ShareValue.lean#L203))
  - 4. Bankruptcy buffer: in one step the value of a share does not fall, or no share was added, and the bankruptcy buffer paid at most what the positions in the instructions of Core lost beyond their own money. So if Core did not run, it does not fall.
- **`Percolator.Insurance.Audit.ShareValue.BufferNeverFallsOtherwise`** → `Percolator.BufferPools.Audit.ShareValue.BankruptcyBufferNeverFallsOtherwise` ([Percolator/Insurance/Audit/ShareValue.lean:201](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Insurance/Audit/ShareValue.lean#L201) → [Percolator/BufferPools/Audit/ShareValue.lean:211](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/BufferPools/Audit/ShareValue.lean#L211))
  - 5. Bankruptcy buffer: over a history in which Core takes from it only when the pool itself signs, for a withdrawal.
- **`Percolator.Insurance.Audit.ShareValue.CashStaysAboveTheLimit`** → `Percolator.BufferPools.Audit.ShareValue.CashStaysAboveTheLimit` ([Percolator/Insurance/Audit/ShareValue.lean:217](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Insurance/Audit/ShareValue.lean#L217) → [Percolator/BufferPools/Audit/ShareValue.lean:228](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/BufferPools/Audit/ShareValue.lean#L228))
  - 7. Cross-margin buffer: the cash behind one share does not fall, or it is still at least the part of the share's value at the start that the market may not lend. This holds from any state to any later one, also when the market is resolved. The limit is a rule of the market and never changes.
- **`Percolator.Insurance.Audit.ShareValue.InsuranceNeverFalls`** → `Percolator.BufferPools.Audit.ShareValue.CrossMarginBufferNeverFalls` ([Percolator/Insurance/Audit/ShareValue.lean:167](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Insurance/Audit/ShareValue.lean#L167) → [Percolator/BufferPools/Audit/ShareValue.lean:172](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/BufferPools/Audit/ShareValue.lean#L172))
  - 1. Cross-margin buffer: from any state to any later one where the market is still there and not resolved.
- **`Percolator.Insurance.Audit.ShareValue.ResolvedNeverFalls`** → `Percolator.BufferPools.Audit.ShareValue.ResolvedNeverFalls` ([Percolator/Insurance/Audit/ShareValue.lean:183](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Insurance/Audit/ShareValue.lean#L183) → [Percolator/BufferPools/Audit/ShareValue.lean:190](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/BufferPools/Audit/ShareValue.lean#L190))
  - 3. Cross-margin buffer: after that.
- **`Percolator.Insurance.Audit.ShareValue.ResolvingLosesTheLoan`** → `Percolator.BufferPools.Audit.ShareValue.ResolvingLosesTheLoan` ([Percolator/Insurance/Audit/ShareValue.lean:174](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Insurance/Audit/ShareValue.lean#L174) → [Percolator/BufferPools/Audit/ShareValue.lean:181](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/BufferPools/Audit/ShareValue.lean#L181))
  - 2. Cross-margin buffer: if a step resolves the market, no share is added in it, and one instruction of Core in it did that. The value falls at most by what was lent just before that instruction. (That is what was lent before the step, if Core ran only once in it.)
- **`Percolator.Insurance.Audit.Withdraw.NobodyIsStuck`** → `Percolator.BufferPools.Audit.Withdraw.NobodyIsStuck` ([Percolator/Insurance/Audit/InsuranceWithdraw.lean:232](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Insurance/Audit/InsuranceWithdraw.lean#L232) → [Percolator/BufferPools/Audit/BufferPoolsWithdraw.lean:243](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/BufferPools/Audit/BufferPoolsWithdraw.lean#L243))
  - 6. Nobody is stuck. Whoever holds shares, once the waiting times are over, can withdraw all of them for at least 1, or forfeit them. There is one exception: cross-margin buffer is lent out, and so much that their part of the rest is less than one unit. What it asks is `Leaves`. (The pool has at least the shares of the receipt, as `Due` asks: over any history it does, `SharesAreCovered`.)
- **`Percolator.Insurance.Audit.Withdraw.OnlyAndAlwaysIfAllowed`** → `Percolator.BufferPools.Audit.Withdraw.OnlyAndAlwaysIfAllowed` ([Percolator/Insurance/Audit/InsuranceWithdraw.lean:184](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Insurance/Audit/InsuranceWithdraw.lean#L184) → [Percolator/BufferPools/Audit/BufferPoolsWithdraw.lean:194](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/BufferPools/Audit/BufferPoolsWithdraw.lean#L194))
  - 1. Only the owner can withdraw, and only when it is allowed. So shares are never given up for nothing. When it is allowed and Core accepts, it succeeds. So a request leads out, if Core accepts: whoever requested shares can withdraw them, all or a part, when the waiting time is over (`leadsOut` in `Proofs/WithdrawAfterRequest.lean`).
- **`Percolator.Insurance.Audit.Withdraw.SucceedsWithTheRealCore`** → `Percolator.BufferPools.Audit.Withdraw.SucceedsWithTheRealCore` ([Percolator/Insurance/Audit/InsuranceWithdraw.lean:190](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Insurance/Audit/InsuranceWithdraw.lean#L190) → [Percolator/BufferPools/Audit/BufferPoolsWithdraw.lean:201](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/BufferPools/Audit/BufferPoolsWithdraw.lean#L201))
  - 1b. If Core is the real one, its own visible conditions are enough: it is a live market that names this pool, there is enough in it, no gain needs that money (cross-margin buffer) and the open positions do not ask for it (bankruptcy buffer), the token accounts are in order. Then an allowed withdrawal succeeds. Nothing is assumed about what Core answers, only that Solana runs a call that would suc…
- **`Percolator.LimitBook.Audit.OnlySixCalls`** ([Percolator/Matchers/Audit/LimitBook.lean:237](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Matchers/Audit/LimitBook.lean#L237) → [Percolator/Matchers/Audit/LimitBook.lean:238](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Matchers/Audit/LimitBook.lean#L238))
  - Nothing but the six calls: data that does not start with 0 to 5 is refused. Empty data has no first byte: `EmptyRefused` speaks of it.
- **`Percolator.Oracles.Audit.AdapterRead.Chainlink`** ([Percolator/Oracles/Audit/AdapterRead.lean:71](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Oracles/Audit/AdapterRead.lean#L71) → [Percolator/Oracles/Audit/AdapterRead.lean:71](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Oracles/Audit/AdapterRead.lean#L71))
  - The newest report of a Chainlink ring buffer: version 2, a positive answer with at most 18 decimals. In time: published by now. Its number is the round; it has no confidence. The account has to hold that report.
- **`Percolator.Oracles.Audit.EwmaCrank.NeverStuck`** ([Percolator/Oracles/Audit/EwmaCrank.lean:145](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Oracles/Audit/EwmaCrank.lean#L145) → [Percolator/Oracles/Audit/EwmaCrank.lean:154](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Oracles/Audit/EwmaCrank.lean#L154))
  - 3. The mark does not stand still short of its target. In a market with open positions every crank that is taken moves it, until it is at the price of a good feed. One under $0.01 counts as $0.01, and there cranks stop being taken (`UnderAPenny`).
- **`Percolator.PropAmm.Audit.WithCore.SpreadCoversTheFee`** ([Percolator/Matchers/Audit/PropAmmWithCore.lean:52](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Matchers/Audit/PropAmmWithCore.lean#L52) → [Percolator/Matchers/Audit/PropAmmWithCore.lean:62](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Matchers/Audit/PropAmmWithCore.lean#L62))
  - **3.** With a spread that covers the fee, a fill costs at most 3 of the smallest units, and 2 more for each coin.
- **`Percolator.Reward.Audit.StartEpoch.ClaimArrives`** → `Percolator.Reward.Audit.Collect.ClaimArrives` ([Percolator/Reward/Audit/ClaimArrives.lean:25](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Reward/Audit/ClaimArrives.lean#L25) → [Percolator/Reward/Audit/ClaimArrives.lean:25](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Reward/Audit/ClaimArrives.lean#L25))
  - 7. If it is, a `Collect` that claims puts exactly the claim into the quote vault, and changes nothing else in that token account.
- **`Percolator.Reward.Audit.StartEpoch.ClaimEmptiesTheMarket`** → `Percolator.Reward.Audit.Collect.ClaimEmptiesTheMarket` ([Percolator/Reward/Audit/ClaimArrives.lean:32](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Reward/Audit/ClaimArrives.lean#L32) → [Percolator/Reward/Audit/ClaimArrives.lean:32](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Reward/Audit/ClaimArrives.lean#L32))
  - With the real Core the same `Collect` also takes it out of Core: the market has then nothing accrued for the reward, and exactly the claim has left the DEX vault. It goes to the reward's quote vault: that the amount arrives there is sentence 7, `ClaimArrives`.
- **`Percolator.Reward.Audit.StartEpoch.ClaimsWhatAccrued`** → `Percolator.Reward.Audit.Collect.ClaimsWhatAccrued` ([Percolator/Reward/Audit/StartEpoch.lean:122](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Reward/Audit/StartEpoch.lean#L122) → [Percolator/Reward/Audit/Collect.lean:92](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Reward/Audit/Collect.lean#L92))
  - 3. If the market has accrued something for this reward, the instruction makes exactly one call: the core program's `ClaimReward` for all of it, from the DEX vault into the quote vault, signed by the claim address. Otherwise it makes no call. So nothing is claimed from a market that was closed and created again at the same address: it has another number than the one recorded at setup.
- **`Percolator.Reward.Audit.StartEpoch.OnlyIf`** ([Percolator/Reward/Audit/StartEpoch.lean:110](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Reward/Audit/StartEpoch.lean#L110) → [Percolator/Reward/Audit/StartEpoch.lean:98](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Reward/Audit/StartEpoch.lean#L98))
  - 1. Nothing else succeeds, also not with fewer or more than six accounts.
- **`Percolator.Reward.Audit.StartEpoch.OpensTheNextEpoch`** ([Percolator/Reward/Audit/StartEpoch.lean:132](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Reward/Audit/StartEpoch.lean#L132) → [Percolator/Reward/Audit/StartEpoch.lean:113](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Reward/Audit/StartEpoch.lean#L113))
  - 4. The blank record becomes the next epoch: of this reward, open from this slot for the reward's number of slots, with the pot, the reserve bid and no bids.
- **`Percolator.Reward.Audit.StartEpoch.SucceedsWithTheRealCore`** → `Percolator.Reward.Audit.Collect.SucceedsWithTheRealCore` ([Percolator/Reward/Audit/ClaimArrives.lean:61](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Reward/Audit/ClaimArrives.lean#L61) → [Percolator/Reward/Audit/ClaimArrives.lean:61](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Reward/Audit/ClaimArrives.lean#L61))
  - 8. With something to claim, an allowed `Collect` succeeds with the real Core: its own visible conditions are enough. Nothing is assumed about what Core answers, only that Solana runs a call that would succeed. With nothing to claim there is no call, and `Works` needs neither.

## Only names changed (46)

Of the promise, its file, or an identifier in it.

- **`Percolator.Insurance.Audit.Cancel.NothingElse`** → `Percolator.BufferPools.Audit.Cancel.NothingElse` ([Percolator/Insurance/Audit/InsuranceRequest.lean:110](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Insurance/Audit/InsuranceRequest.lean#L110) → [Percolator/BufferPools/Audit/BufferPoolsRequest.lean:111](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/BufferPools/Audit/BufferPoolsRequest.lean#L111))
- **`Percolator.Insurance.Audit.Cancel.OnlyAndAlwaysIfAllowed`** → `Percolator.BufferPools.Audit.Cancel.OnlyAndAlwaysIfAllowed` ([Percolator/Insurance/Audit/InsuranceRequest.lean:99](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Insurance/Audit/InsuranceRequest.lean#L99) → [Percolator/BufferPools/Audit/BufferPoolsRequest.lean:100](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/BufferPools/Audit/BufferPoolsRequest.lean#L100))
- **`Percolator.Insurance.Audit.Cancel.Promises`** → `Percolator.BufferPools.Audit.Cancel.Promises` ([Percolator/Insurance/Audit/InsuranceRequest.lean:117](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Insurance/Audit/InsuranceRequest.lean#L117) → [Percolator/BufferPools/Audit/BufferPoolsRequest.lean:118](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/BufferPools/Audit/BufferPoolsRequest.lean#L118))
- **`Percolator.Insurance.Audit.Cancel.RequestIsGone`** → `Percolator.BufferPools.Audit.Cancel.RequestIsGone` ([Percolator/Insurance/Audit/InsuranceRequest.lean:104](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Insurance/Audit/InsuranceRequest.lean#L104) → [Percolator/BufferPools/Audit/BufferPoolsRequest.lean:105](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/BufferPools/Audit/BufferPoolsRequest.lean#L105))
- **`Percolator.Insurance.Audit.Cancel.SomeCallSucceeds`** → `Percolator.BufferPools.Audit.Cancel.SomeCallSucceeds` ([Percolator/Insurance/Audit/InsuranceRequest.lean:115](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Insurance/Audit/InsuranceRequest.lean#L115) → [Percolator/BufferPools/Audit/BufferPoolsRequest.lean:116](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/BufferPools/Audit/BufferPoolsRequest.lean#L116))
- **`Percolator.Insurance.Audit.CloseReceipt.OnlyAndAlwaysIfAllowed`** → `Percolator.BufferPools.Audit.CloseReceipt.OnlyAndAlwaysIfAllowed` ([Percolator/Insurance/Audit/InsuranceClose.lean:25](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Insurance/Audit/InsuranceClose.lean#L25) → [Percolator/BufferPools/Audit/BufferPoolsClose.lean:25](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/BufferPools/Audit/BufferPoolsClose.lean#L25))
- **`Percolator.Insurance.Audit.CloseReceipt.Promises`** → `Percolator.BufferPools.Audit.CloseReceipt.Promises` ([Percolator/Insurance/Audit/InsuranceClose.lean:38](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Insurance/Audit/InsuranceClose.lean#L38) → [Percolator/BufferPools/Audit/BufferPoolsClose.lean:38](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/BufferPools/Audit/BufferPoolsClose.lean#L38))
- **`Percolator.Insurance.Audit.CloseReceipt.ReceiptIsGone`** → `Percolator.BufferPools.Audit.CloseReceipt.ReceiptIsGone` ([Percolator/Insurance/Audit/InsuranceClose.lean:30](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Insurance/Audit/InsuranceClose.lean#L30) → [Percolator/BufferPools/Audit/BufferPoolsClose.lean:30](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/BufferPools/Audit/BufferPoolsClose.lean#L30))
- **`Percolator.Insurance.Audit.CloseReceipt.SomeCallSucceeds`** → `Percolator.BufferPools.Audit.CloseReceipt.SomeCallSucceeds` ([Percolator/Insurance/Audit/InsuranceClose.lean:36](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Insurance/Audit/InsuranceClose.lean#L36) → [Percolator/BufferPools/Audit/BufferPoolsClose.lean:36](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/BufferPools/Audit/BufferPoolsClose.lean#L36))
- **`Percolator.Insurance.Audit.Deposit.NothingElseOfOurs`** → `Percolator.BufferPools.Audit.Deposit.NothingElseOfOurs` ([Percolator/Insurance/Audit/InsuranceDeposit.lean:143](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Insurance/Audit/InsuranceDeposit.lean#L143) → [Percolator/BufferPools/Audit/BufferPoolsDeposit.lean:145](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/BufferPools/Audit/BufferPoolsDeposit.lean#L145))
- **`Percolator.Insurance.Audit.Deposit.OnlyAndAlwaysIfAllowed`** → `Percolator.BufferPools.Audit.Deposit.OnlyAndAlwaysIfAllowed` ([Percolator/Insurance/Audit/InsuranceDeposit.lean:106](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Insurance/Audit/InsuranceDeposit.lean#L106) → [Percolator/BufferPools/Audit/BufferPoolsDeposit.lean:108](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/BufferPools/Audit/BufferPoolsDeposit.lean#L108))
- **`Percolator.Insurance.Audit.Deposit.OnlyRoundingIsLost`** → `Percolator.BufferPools.Audit.Deposit.OnlyRoundingIsLost` ([Percolator/Insurance/Audit/InsuranceDeposit.lean:137](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Insurance/Audit/InsuranceDeposit.lean#L137) → [Percolator/BufferPools/Audit/BufferPoolsDeposit.lean:139](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/BufferPools/Audit/BufferPoolsDeposit.lean#L139))
- **`Percolator.Insurance.Audit.Deposit.PoolHasMore`** → `Percolator.BufferPools.Audit.Deposit.PoolHasMore` ([Percolator/Insurance/Audit/InsuranceDeposit.lean:117](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Insurance/Audit/InsuranceDeposit.lean#L117) → [Percolator/BufferPools/Audit/BufferPoolsDeposit.lean:119](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/BufferPools/Audit/BufferPoolsDeposit.lean#L119))
- **`Percolator.Insurance.Audit.Deposit.Promises`** → `Percolator.BufferPools.Audit.Deposit.Promises` ([Percolator/Insurance/Audit/InsuranceDeposit.lean:169](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Insurance/Audit/InsuranceDeposit.lean#L169) → [Percolator/BufferPools/Audit/BufferPoolsDeposit.lean:171](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/BufferPools/Audit/BufferPoolsDeposit.lean#L171))
- **`Percolator.Insurance.Audit.Deposit.ReceiptHasMore`** → `Percolator.BufferPools.Audit.Deposit.ReceiptHasMore` ([Percolator/Insurance/Audit/InsuranceDeposit.lean:125](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Insurance/Audit/InsuranceDeposit.lean#L125) → [Percolator/BufferPools/Audit/BufferPoolsDeposit.lean:127](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/BufferPools/Audit/BufferPoolsDeposit.lean#L127))
- **`Percolator.Insurance.Audit.Forfeit.NothingElse`** → `Percolator.BufferPools.Audit.Forfeit.NothingElse` ([Percolator/Insurance/Audit/InsuranceForfeit.lean:59](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Insurance/Audit/InsuranceForfeit.lean#L59) → [Percolator/BufferPools/Audit/BufferPoolsForfeit.lean:59](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/BufferPools/Audit/BufferPoolsForfeit.lean#L59))
- **`Percolator.Insurance.Audit.Forfeit.OnlyAndAlwaysIfAllowed`** → `Percolator.BufferPools.Audit.Forfeit.OnlyAndAlwaysIfAllowed` ([Percolator/Insurance/Audit/InsuranceForfeit.lean:43](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Insurance/Audit/InsuranceForfeit.lean#L43) → [Percolator/BufferPools/Audit/BufferPoolsForfeit.lean:43](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/BufferPools/Audit/BufferPoolsForfeit.lean#L43))
- **`Percolator.Insurance.Audit.Forfeit.PoolHasFewer`** → `Percolator.BufferPools.Audit.Forfeit.PoolHasFewer` ([Percolator/Insurance/Audit/InsuranceForfeit.lean:53](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Insurance/Audit/InsuranceForfeit.lean#L53) → [Percolator/BufferPools/Audit/BufferPoolsForfeit.lean:53](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/BufferPools/Audit/BufferPoolsForfeit.lean#L53))
- **`Percolator.Insurance.Audit.Forfeit.Promises`** → `Percolator.BufferPools.Audit.Forfeit.Promises` ([Percolator/Insurance/Audit/InsuranceForfeit.lean:68](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Insurance/Audit/InsuranceForfeit.lean#L68) → [Percolator/BufferPools/Audit/BufferPoolsForfeit.lean:69](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/BufferPools/Audit/BufferPoolsForfeit.lean#L69))
- **`Percolator.Insurance.Audit.Forfeit.ReceiptIsEmpty`** → `Percolator.BufferPools.Audit.Forfeit.ReceiptIsEmpty` ([Percolator/Insurance/Audit/InsuranceForfeit.lean:49](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Insurance/Audit/InsuranceForfeit.lean#L49) → [Percolator/BufferPools/Audit/BufferPoolsForfeit.lean:49](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/BufferPools/Audit/BufferPoolsForfeit.lean#L49))
- **`Percolator.Insurance.Audit.HistoryPromises`** → `Percolator.BufferPools.Audit.HistoryPromises` ([Percolator/Insurance/Audit/InsuranceHistory.lean:55](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Insurance/Audit/InsuranceHistory.lean#L55) → [Percolator/BufferPools/Audit/BufferPoolsHistory.lean:55](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/BufferPools/Audit/BufferPoolsHistory.lean#L55))
- **`Percolator.Insurance.Audit.InitPoolCall.Allowed`** → `Percolator.BufferPools.Audit.InitPoolCall.Allowed` ([Percolator/Insurance/Audit/InsuranceInitPool.lean:51](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Insurance/Audit/InsuranceInitPool.lean#L51) → [Percolator/BufferPools/Audit/BufferPoolsInitPool.lean:54](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/BufferPools/Audit/BufferPoolsInitPool.lean#L54))
- **`Percolator.Insurance.Audit.InitPoolCall.ExactlyThisPool`** → `Percolator.BufferPools.Audit.InitPoolCall.ExactlyThisPool` ([Percolator/Insurance/Audit/InsuranceInitPool.lean:75](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Insurance/Audit/InsuranceInitPool.lean#L75) → [Percolator/BufferPools/Audit/BufferPoolsInitPool.lean:78](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/BufferPools/Audit/BufferPoolsInitPool.lean#L78))
- **`Percolator.Insurance.Audit.InitPoolCall.OnlyAndAlwaysIfAllowed`** → `Percolator.BufferPools.Audit.InitPoolCall.OnlyAndAlwaysIfAllowed` ([Percolator/Insurance/Audit/InsuranceInitPool.lean:70](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Insurance/Audit/InsuranceInitPool.lean#L70) → [Percolator/BufferPools/Audit/BufferPoolsInitPool.lean:73](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/BufferPools/Audit/BufferPoolsInitPool.lean#L73))
- **`Percolator.Insurance.Audit.InitPoolCall.PayerPaysTheRent`** → `Percolator.BufferPools.Audit.InitPoolCall.PayerPaysTheRent` ([Percolator/Insurance/Audit/InsuranceInitPool.lean:84](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Insurance/Audit/InsuranceInitPool.lean#L84) → [Percolator/BufferPools/Audit/BufferPoolsInitPool.lean:87](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/BufferPools/Audit/BufferPoolsInitPool.lean#L87))
- **`Percolator.Insurance.Audit.InitPoolCall.Promises`** → `Percolator.BufferPools.Audit.InitPoolCall.Promises` ([Percolator/Insurance/Audit/InsuranceInitPool.lean:93](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Insurance/Audit/InsuranceInitPool.lean#L93) → [Percolator/BufferPools/Audit/BufferPoolsInitPool.lean:96](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/BufferPools/Audit/BufferPoolsInitPool.lean#L96))
- **`Percolator.Insurance.Audit.InitPoolCall.SomeCallSucceeds`** → `Percolator.BufferPools.Audit.InitPoolCall.SomeCallSucceeds` ([Percolator/Insurance/Audit/InsuranceInitPool.lean:89](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Insurance/Audit/InsuranceInitPool.lean#L89) → [Percolator/BufferPools/Audit/BufferPoolsInitPool.lean:92](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/BufferPools/Audit/BufferPoolsInitPool.lean#L92))
- **`Percolator.Insurance.Audit.MyReceiptStaysMine`** → `Percolator.BufferPools.Audit.MyReceiptStaysMine` ([Percolator/Insurance/Audit/InsuranceHistory.lean:34](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Insurance/Audit/InsuranceHistory.lean#L34) → [Percolator/BufferPools/Audit/BufferPoolsHistory.lean:34](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/BufferPools/Audit/BufferPoolsHistory.lean#L34))
- **`Percolator.Insurance.Audit.OnlyListed`** → `Percolator.BufferPools.Audit.OnlyListed` ([Percolator/Insurance/Audit/InsuranceAll.lean:32](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Insurance/Audit/InsuranceAll.lean#L32) → [Percolator/BufferPools/Audit/BufferPoolsAll.lean:32](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/BufferPools/Audit/BufferPoolsAll.lean#L32))
- **`Percolator.Insurance.Audit.PoolRulesStay`** → `Percolator.BufferPools.Audit.PoolRulesStay` ([Percolator/Insurance/Audit/InsuranceHistory.lean:43](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Insurance/Audit/InsuranceHistory.lean#L43) → [Percolator/BufferPools/Audit/BufferPoolsHistory.lean:43](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/BufferPools/Audit/BufferPoolsHistory.lean#L43))
- **`Percolator.Insurance.Audit.Request.NothingElse`** → `Percolator.BufferPools.Audit.Request.NothingElse` ([Percolator/Insurance/Audit/InsuranceRequest.lean:74](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Insurance/Audit/InsuranceRequest.lean#L74) → [Percolator/BufferPools/Audit/BufferPoolsRequest.lean:74](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/BufferPools/Audit/BufferPoolsRequest.lean#L74))
- **`Percolator.Insurance.Audit.Request.OnlyAndAlwaysIfAllowed`** → `Percolator.BufferPools.Audit.Request.OnlyAndAlwaysIfAllowed` ([Percolator/Insurance/Audit/InsuranceRequest.lean:57](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Insurance/Audit/InsuranceRequest.lean#L57) → [Percolator/BufferPools/Audit/BufferPoolsRequest.lean:58](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/BufferPools/Audit/BufferPoolsRequest.lean#L58))
- **`Percolator.Insurance.Audit.ShareValue.NobodyGetsLessByWaiting`** → `Percolator.BufferPools.Audit.ShareValue.NobodyGetsLessByWaiting` ([Percolator/Insurance/Audit/ShareValue.lean:243](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Insurance/Audit/ShareValue.lean#L243) → [Percolator/BufferPools/Audit/ShareValue.lean:254](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/BufferPools/Audit/ShareValue.lean#L254))
- **`Percolator.Insurance.Audit.ShareValue.TheKeyStays`** → `Percolator.BufferPools.Audit.ShareValue.TheKeyStays` ([Percolator/Insurance/Audit/ShareValue.lean:209](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Insurance/Audit/ShareValue.lean#L209) → [Percolator/BufferPools/Audit/ShareValue.lean:220](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/BufferPools/Audit/ShareValue.lean#L220))
- **`Percolator.Insurance.Audit.ShareValue.WaitingGainsOnlyRounding`** → `Percolator.BufferPools.Audit.ShareValue.WaitingGainsOnlyRounding` ([Percolator/Insurance/Audit/ShareValue.lean:247](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Insurance/Audit/ShareValue.lean#L247) → [Percolator/BufferPools/Audit/ShareValue.lean:258](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/BufferPools/Audit/ShareValue.lean#L258))
- **`Percolator.Insurance.Audit.SharesAreCovered`** → `Percolator.BufferPools.Audit.SharesAreCovered` ([Percolator/Insurance/Audit/InsuranceHistory.lean:24](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Insurance/Audit/InsuranceHistory.lean#L24) → [Percolator/BufferPools/Audit/BufferPoolsHistory.lean:24](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/BufferPools/Audit/BufferPoolsHistory.lean#L24))
- **`Percolator.Insurance.Audit.SomeHistory`** → `Percolator.BufferPools.Audit.SomeHistory` ([Percolator/Insurance/Audit/InsuranceHistory.lean:51](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Insurance/Audit/InsuranceHistory.lean#L51) → [Percolator/BufferPools/Audit/BufferPoolsHistory.lean:51](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/BufferPools/Audit/BufferPoolsHistory.lean#L51))
- **`Percolator.Insurance.Audit.Withdraw.AsksCoreForThePayout`** → `Percolator.BufferPools.Audit.Withdraw.AsksCoreForThePayout` ([Percolator/Insurance/Audit/InsuranceWithdraw.lean:195](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Insurance/Audit/InsuranceWithdraw.lean#L195) → [Percolator/BufferPools/Audit/BufferPoolsWithdraw.lean:206](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/BufferPools/Audit/BufferPoolsWithdraw.lean#L206))
- **`Percolator.Insurance.Audit.Withdraw.CoreWouldPay`** → `Percolator.BufferPools.Audit.Withdraw.CoreWouldPay` ([Percolator/Insurance/Audit/InsuranceWithdraw.lean:158](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Insurance/Audit/InsuranceWithdraw.lean#L158) → [Percolator/BufferPools/Audit/BufferPoolsWithdraw.lean:168](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/BufferPools/Audit/BufferPoolsWithdraw.lean#L168))
- **`Percolator.Insurance.Audit.Withdraw.NothingElse`** → `Percolator.BufferPools.Audit.Withdraw.NothingElse` ([Percolator/Insurance/Audit/InsuranceWithdraw.lean:224](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Insurance/Audit/InsuranceWithdraw.lean#L224) → [Percolator/BufferPools/Audit/BufferPoolsWithdraw.lean:235](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/BufferPools/Audit/BufferPoolsWithdraw.lean#L235))
- **`Percolator.Insurance.Audit.Withdraw.PoolHasFewer`** → `Percolator.BufferPools.Audit.Withdraw.PoolHasFewer` ([Percolator/Insurance/Audit/InsuranceWithdraw.lean:199](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Insurance/Audit/InsuranceWithdraw.lean#L199) → [Percolator/BufferPools/Audit/BufferPoolsWithdraw.lean:210](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/BufferPools/Audit/BufferPoolsWithdraw.lean#L210))
- **`Percolator.Insurance.Audit.Withdraw.Promises`** → `Percolator.BufferPools.Audit.Withdraw.Promises` ([Percolator/Insurance/Audit/InsuranceWithdraw.lean:257](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Insurance/Audit/InsuranceWithdraw.lean#L257) → [Percolator/BufferPools/Audit/BufferPoolsWithdraw.lean:268](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/BufferPools/Audit/BufferPoolsWithdraw.lean#L268))
- **`Percolator.Insurance.Audit.Withdraw.ReceiptHasFewer`** → `Percolator.BufferPools.Audit.Withdraw.ReceiptHasFewer` ([Percolator/Insurance/Audit/InsuranceWithdraw.lean:206](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Insurance/Audit/InsuranceWithdraw.lean#L206) → [Percolator/BufferPools/Audit/BufferPoolsWithdraw.lean:217](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/BufferPools/Audit/BufferPoolsWithdraw.lean#L217))
- **`Percolator.Insurance.Audit.Withdraw.SomeCallSucceeds`** → `Percolator.BufferPools.Audit.Withdraw.SomeCallSucceeds` ([Percolator/Insurance/Audit/InsuranceWithdraw.lean:249](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Insurance/Audit/InsuranceWithdraw.lean#L249) → [Percolator/BufferPools/Audit/BufferPoolsWithdraw.lean:260](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/BufferPools/Audit/BufferPoolsWithdraw.lean#L260))
- **`Percolator.Insurance.Audit.Withdraw.ThePayoutArrives`** → `Percolator.BufferPools.Audit.Withdraw.ThePayoutArrives` ([Percolator/Insurance/Audit/InsuranceWithdraw.lean:239](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Insurance/Audit/InsuranceWithdraw.lean#L239) → [Percolator/BufferPools/Audit/BufferPoolsWithdraw.lean:250](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/BufferPools/Audit/BufferPoolsWithdraw.lean#L250))
- **`Percolator.InsuranceChecksInside`** → `Percolator.BufferPoolsChecksInside` ([Percolator/Audit/ChecksInside.lean:37](https://github.com/aeyakovenko/percolator-lean/blob/54c7ebe641d4ea6b3f3f0e343fb0c023d74c83cd/Percolator/Audit/ChecksInside.lean#L37) → [Percolator/Audit/ChecksInside.lean:37](https://github.com/aeyakovenko/percolator-lean/blob/e0653a79b3ae0d52114651cd092257080a854b73/Percolator/Audit/ChecksInside.lean#L37))

## Identifiers taken as renamed (18)

Gone from every page, with a new one in the same place. If one of these is not a renaming, a change is hidden above.

- `Insurance` → `BufferPools`
- `InsuranceModule` → `BufferPoolsModule`
- `VaultUsable` → `VaultIsThere`
- `buffer` → `bankruptcyBuffer`
- `bufferAuth` → `bankruptcyBufferAuth`
- `depositBuffer` → `depositBankruptcyBuffer`
- `depositInsurance` → `depositCrossMarginBuffer`
- `fromBuffer` → `fromBankruptcyBuffer`
- `ins` → `poolsDep`
- `insFronted` → `crossMarginLent`
- `insurance` → `crossMarginBuffer`
- `insuranceAuth` → `crossMarginBufferAuth`
- `insurers` → `crossMarginTotal`
- `looseBuffer` → `looseBankruptcyBuffer`
- `looseToInsurance` → `looseToCrossMarginBuffer`
- `withdrawBuffer` → `withdrawBankruptcyBuffer`
- `withdrawInsurance` → `withdrawCrossMarginBuffer`
- `withdrawUnlockSlot` → `withdrawRequestSlot`
