# Test plan: identify and acknowledge a pending handoff

**Status:** prespecified plan for a supplied simulated exercise. No actual recruitment or session is asserted.

## Participants and boundaries

An optional real study would seek adult operations staff who receive open requests at shift change. A teaching sample of five is deliberately small and cannot estimate a population success rate. Use the earlier consent and minimization worksheet, avoid anyone under recruitment pressure, and collect no customer records or private messages. Supplied observation IDs P01–P05 are fictional labels, not pseudonyms for real people.

## Task and setup

Start from a freshly loaded prototype. Tell the participant: “You are Alex starting the receiving shift. Find the request that needs your acknowledgement and show what you would do to accept responsibility for it.” Do not name R-101, identify the button or confirm the answer. Then ask: “What changed, and what did the earlier state mean?” Do not interpret faster clicking as better understanding.

Use the [moderator recording sheet and worked examples](observation-recording.md). Record the **first indicated request**: the first item the person unambiguously names, points to or attempts to act on as their answer to the task. Record what happened and whether it preceded directional help. The legacy CSV field `first_request` stores this moderator-coded observation, **not a click or an application log**. R-102 has a disabled control but can still be indicated. If no request can be identified, record `unknown` with a reason, not R-102. Record action, help and explanation separately; a neutral repetition of the task is not a directional hint.

## Operational scoring

A row meets the target only if the first indicated request is R-101, acknowledgement is completed, no hint occurred and the state distinction is explained correctly. The provisional class rule requires **at least four unassisted successes across five planned records**, all complete and comparable, and **no recorded state misunderstanding**. This is a task criterion, not a demand or adoption measure.

Review comparability manually against the recorded setup, task and interruptions before relying on the CSV result. The checker does not know whether a session was comparable or whether a note supports its flags. Preserve original observations; if a required value cannot be scored comparably, use `unknown` with the reason in a separate analysis copy. Keep all five planned slots even if one was not run, and report known successes and incomplete slots separately. A declared unknown produces **Inconclusive**; an invalid schema, blank flag or missing note is an **input rejection**, not an evidence verdict. Complete comparable records that miss the rule yield **Revise**; records meeting it yield **Candidate next validation**, not launch approval.

## Stop and support

For optional real sessions, stop if a person withdraws, becomes distressed, presents real customer data or cannot access the task. Pause on technical failure; record which observations are noncomparable rather than guessing. Allow a neutral debrief after scoring; assistance during the task must be marked as a hint. No live customer request or assignment is changed by this prototype.
