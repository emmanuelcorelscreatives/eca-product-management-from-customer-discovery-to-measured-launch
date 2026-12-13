# Lesson 46: test an assumption register against a decision

Rank remaining assumptions by their ability to reverse the proposed decision. Use isolated changes to the decision inputs to distinguish a changed recommendation from an additional blocker or containment obligation.

## Setup and inputs

Use the existing [baseline decision card](decision-baseline.json), [reviewer-change card](decision-challenge.json), [decision rule](decide.py), and [options/register](options-and-assumptions.md). They contain invented classroom conditions, not verified evidence. No account, interview, network, spreadsheet service or installed package is required. Python 3.10+ and the standard library are optional; the paper route below is equivalent.

The decision under review is **only the next reversible validation step**, never operational release. An open breach requires Revise/containment; absent a breach, no safe validation route requires Stop; otherwise an unconfirmed recipient path or fallback requires Revise; otherwise unavailable comparable evidence requires Revise; otherwise Proceed. This is the existing rule's precedence, not a universal product policy. Do not equate “Revise” with permission to continue affected operations.

## Exercise — 25 minutes

1. Spend 5 minutes recording the baseline recommendation and its five explicit boolean conditions. Mark every condition synthetic/unverified; distinguish an assumption from an observed fact.
2. Spend 8 minutes making five separate paper copies of the baseline. In each copy flip **one** boolean and leave the other four unchanged. Do not progressively accumulate flips or overwrite baseline/negative cards.
3. Spend 7 minutes completing the register below, applying the rule **before** running the checker. State what decision changes, a proposed role/check, and why that check is not yet evidence.
4. Spend 5 minutes repeating on the reviewer-change card. Explain why a recommendation that stays the same does not prove an assumption unimportant.

| Assumption / field | Present support | Counterfactual condition | Expected recommendation / reason | Actually checked output | Proposed next check / role |
|---|---|---|---|---|---|
| Safe validation route exists | Synthetic baseline | — | — | Leave blank until checked | — |
| Recipient path confirmed | Synthetic baseline | — | — | Leave blank until checked | — |
| Manual fallback confirmed | Synthetic baseline | — | — | Leave blank until checked | — |
| No open ownership breach | Synthetic baseline | — | — | Leave blank until checked | — |
| Comparable evidence available | Synthetic baseline | — | — | Leave blank until checked | — |

From this directory, optionally run:

```sh
python3 assumption-sensitivity.py decision-baseline.json
python3 assumption-sensitivity.py decision-challenge.json
```

From repository root, run `python3 -B -m unittest discover -s tests -v`. These commands only read local fictional cards and print results. Copy results into a separate review note with the card filename, expected/observed distinction and unresolved limitations.

## Worked baseline solution

Baseline: **Proceed**, operational use **false**. Each row below changes only the named condition.

| Field changed | From → to | Expected result | Proposed check / role (not performed) |
|---|---|---|---|
| `safe_validation_available` | true → false | **Stop**: no safe validation route | Research/appropriate safety reviewer assesses whether a separate safe route is possible; do not contact participants for this exercise |
| `authoritative_recipient_path_confirmed` | true → false | **Revise**: ownership dependency unresolved | Delivery lead independently verifies recipient eligibility and authorization under permission |
| `manual_fallback_confirmed` | true → false | **Revise**: recovery dependency unresolved | Operations lead verifies coverage and recovery before any operational test |
| `open_ownership_breach` | false → true | **Revise**: pause/contain affected use and reconcile | Authorized operations/safety roles resolve actual affected requests and review correction; no live containment in this exercise |
| `comparable_evidence_available` | true → false | **Revise**: evidence inconclusive | Analyst/research role examines comparison population, task and missing observations under permission |

All five counterfactuals change the recommendation. Group them as **decision-sensitive**, rather than pretending the booleans assign probabilities or a total priority score. The safe-route counterfactual reaches Stop. The breach case demands immediate containment even though the recommendation label is only Revise. Do not rank it below a Stop solely by a label. Identity, fallback and evidence checks can all block progression; their ordering depends on the exact next decision and actual evidence, not ease of measuring.

## Reviewer-change solution and masking

The reviewer-change card already has `authoritative_recipient_path_confirmed=false`. Baseline on this card is **Revise**.

| Single changed field | Expected recommendation | Interpretation |
|---|---|---|
| Safe validation true → false | Stop | A further restriction removes a safe route |
| Recipient path false → true | Proceed | Hypothetical restoration removes this card's only blocker; typing true is not actual verification |
| Manual fallback true → false | Revise | Same label but an additional recovery blocker exists |
| Open breach false → true | Revise | Same label but now immediate containment takes precedence |
| Comparable evidence true → false | Revise | Same label but another evidence gap exists |

Read the emitted **reason**, not only `recommendation_changes`. Single-change sensitivity cannot establish independence or discover all joint effects. Example: from the original baseline set both recipient and fallback false; repairing recipient alone must still yield Revise until fallback is verified. From that same baseline set safe route false **and** breach true: Revise/containment takes precedence over Stop. Preserve both limitations in the register.

## Acceptance checks

Your note retains the original inputs, five isolated comparisons, a reason for each, and a proposed role/check without claiming it was performed. It records the Stop, dependency, evidence and containment cases separately; acknowledges masked/joint effects; and keeps `operational_use_authorized=false` in every case. A passed arithmetic or rule test supplies neither customer evidence nor operational authorization.
