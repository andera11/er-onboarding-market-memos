---
name: meeting-followup-memo
description: Generates a follow-up memo for a single business development meeting by filtering a pool of market/search findings down to what is actually relevant to that meeting's stakeholder and concerns, then synthesizing the meeting discussion and the relevant findings into unified next steps with owners and timelines. Use after a sales or BD meeting once supporting research has already been gathered.
---

# Meeting Follow-Up Memo Skill

## Purpose
Turn a raw meeting note and a pool of market research into one synthesized memo — not a meeting summary followed by a separate research dump. The memo should read as though the research was already factored into the recommendation, because it was.

## Inputs
1. **Meeting note** — must contain participants, date, discussion points, concerns/objections, and tentative next steps.
2. **Market findings pool** — a set of research snippets, each tagged with its topic (e.g., competitor, retention data, regulatory requirement) and source citation.

## Steps

### 1. Parse the meeting note
Extract: stakeholder role, date, discussion points, concerns/objections, and any tentative next steps already mentioned.

### 2. Filter the findings pool for relevance
Do not attach every available finding to every memo. Match findings to the meeting using the stakeholder's actual concerns:
- A finding is **relevant** if it directly answers a question the stakeholder asked, addresses an objection they raised, or provides evidence for a next step already implied in the notes.
- A finding is **irrelevant** if it's topically adjacent but doesn't map to anything this specific stakeholder said. Exclude it, even if it was useful in a different meeting.
- If no finding in the pool is relevant to a given meeting, state that explicitly in the memo rather than forcing a weak connection.

### 3. Synthesize, don't summarize twice
For each relevant finding, write one integrated sentence that ties the data point to the specific concern it addresses (e.g., "Since you asked whether better onboarding affects retention, the 2026 NSI report found X — which supports adding this to the ROI conversation with finance"). Never present the meeting recap and the research as two disconnected sections.

### 4. Draft recommended next actions
Each action must be a direct response to something raised in the meeting, informed by a relevant finding where one exists.

### 5. Assign ownership
Default assumptions unless the meeting note says otherwise:
- Actions involving external materials (ROI docs, comparisons, demos) → Sales Representative
- Actions involving internal hospital coordination (scheduling IT, compliance review) → the client-side stakeholder from that meeting
- If ownership can't be reasonably inferred, mark it `Owner: TBD — confirm with [stakeholder]` instead of guessing.

### 6. Add timelines
Use relative, meeting-day-anchored timelines (e.g., "within 5 business days") unless the note specifies a date. Do not invent a hard deadline the meeting never mentioned.

### 7. Handle weak or vague input
If the meeting note lacks enough detail to complete a section (e.g., no clear next step, no identifiable concern), the memo must include a `Needs Clarification` note for that section instead of fabricating content to fill the gap.

## Output Format
