# Short local design notes — lessons 32–35

Use paper or a local document. These are prompts for synthetic practice, not participant data. Do not open the scored CSVs for the test-design exercise or count your own functional click as a participant observation.

| Lesson | Write before comparing | Source or worked check |
|---|---|---|
| 32 · Hypothesis | Condition, receiving role, predicted action **and explanation**, proposed mechanism, competing explanation, contrary case, observed evidence not supplied | [Case and hypothesis](case-and-hypothesis.md): an explicit state might help; clicking without understanding is a competing explanation, not a measured mechanism. |
| 33 · Representation | Question, least fidelity that serves it, alternative, what cannot be inferred, check actually performed (or not run) | [Compare fidelity](prototype-choice.md); use the [offline HTML](prototype.html) if checking local behavior. A storyboard can review wording but cannot show interaction. |
| 34 · Plan | Setup/version, neutral prompt, first indication and hint order, how to record and stop, planned five slots and missing reasons | [Test plan](test-plan.md) and [moderator sheet](observation-recording.md). A known wrong indication and an unobserved indication are different. |
| 35 · Interpretation | Hypothetical observation, supported task claim, alternative explanation, untested demand or operational claim | [Conclusion template](conclusion-template.md). A person completing an assigned task does not establish voluntary choice, adoption or payment. |

## Open the prototype locally

Save the tracked `prototype.html` as an HTML file, then open it in a local browser; no login or server is needed. If you only read the source, label the result **source inspection**. If you use a browser, record what you actually saw; that is a **functional check**, not a study or accessibility acceptance. Expected initial state: R-101 pending for fictional Alex, R-102 already owned by fictional Jordan. R-101 changes local display on acknowledgement; reset restores the initial display.

The file hardcodes both identities and the incoming states. There is **no outgoing proposal flow, recipient selector, authentication, server ownership or selection logger**. R-102's control is disabled. `first_request` means the moderator's [first indicated request](observation-recording.md), not a captured click. Do not claim the demo reassigns a real request or that the fixture was exported from it.
