# Stage 2 GRASP — The Claude Skill

## Goal
Design a reusable Claude Skill (`meeting-followup-memo`) that takes one raw meeting note plus a pool of market research findings and produces a single follow-up memo that **connects** the two — rather than summarizing the meeting and listing research separately — while assigning clear ownership and timelines to next steps.

## Resources
- **Skill definition:** `followup_skill.md`
- **Test inputs:** `meeting1.md`, `meeting2.md`, `meeting3.md`
- **Market data pool:** the three live search findings from Stage 1 (HealthStream, NSI Retention Report, Joint Commission)
- **Validation artifacts:** `example_output_memo.md` (successful run) and `validation_note.md` (edge case and search-refinement testing)
- **Automation:** `batch_script.py`, which applies the skill across all three meeting files

## Autonomy Limits
- The Skill may automatically select which market findings are relevant to a given meeting based on stakeholder role and stated concerns, without asking per-meeting for permission.
- The Skill may **not** invent statistics, quotes, or competitor claims that don't appear in the supplied research; if no relevant finding exists for a discussion point, the memo must say so explicitly rather than fabricate a connection.
- The Skill may draft owner and timeline suggestions but must flag them as "suggested" when the source meeting note doesn't clearly imply who is responsible or by when.
- The Skill does not send, publish, or distribute the memo to any stakeholder — output is a draft for human review only.

## Sign-Off Point
A human reviewer (student/user, standing in for the sales rep) must read and approve each generated memo before it is treated as a final deliverable or shared internally. The batch script produces drafts only — it does not mark any memo as "approved."

## Proof
- `example_output_memo.md` demonstrates the Skill correctly filtering out irrelevant research (e.g., excluding HealthStream and Joint Commission findings from the HR retention memo since they don't address Marcus's stated concerns) and citing only the NSI data that answers his direct question.
- `validation_note.md` documents a weak-input edge case where the Skill flagged missing information instead of guessing, and a search-refinement case showing how broad queries were narrowed to produce usable results.
