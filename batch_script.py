"""
Batch-applies the meeting-followup-memo Claude Skill (see followup_skill.md)
to meeting1.md, meeting2.md, and meeting3.md, producing one follow-up memo
per meeting.

Setup:
    pip install anthropic python-dotenv
    export ANTHROPIC_API_KEY=your_key_here   # or put it in a .env file

Run:
    python batch_script.py
"""

import os
from pathlib import Path

from anthropic import Anthropic
from dotenv import load_dotenv

load_dotenv()

MODEL = "claude-sonnet-5"
MEETING_FILES = ["meeting1.md", "meeting2.md", "meeting3.md"]
OUTPUT_DIR = Path("output")

# Market research pool gathered during Stage 1 live web search.
# Each entry is tagged so the Skill can filter by relevance per meeting.
MARKET_FINDINGS = [
    {
        "topic": "competitor",
        "summary": (
            "HealthStream's Competency Suite includes an AI feature ('jane AI') "
            "that personalizes competency development by identifying skill gaps "
            "and auto-assigning targeted training."
        ),
        "source": "https://www.healthstream.com/competency-suite",
    },
    {
        "topic": "retention_cost",
        "summary": (
            "2026 NSI National Health Care Retention & RN Staffing Report: national "
            "RN turnover reached 17.6% in 2025 (up 1.2 points YoY); average cost to "
            "replace one bedside RN is $60,090; average hospital loses over $5M/year "
            "to RN turnover; 80.8% of hospitals have a retention strategy specific to "
            "newly hired nurses."
        ),
        "source": "https://www.nsinursingsolutions.com/documents/library/nsi_national_health_care_retention_report.pdf",
    },
    {
        "topic": "regulatory_compliance",
        "summary": (
            "Joint Commission competency assessment requires more than a self-assessment "
            "checklist — it must include observation, verification, or another qualified "
            "method, and must be conducted by someone qualified in that specific skill area."
        ),
        "source": "https://www.jointcommission.org/en-us/knowledge-library/support-center/standards-interpretation/standards-faqs/000001433",
    },
]

SKILL_INSTRUCTIONS = Path("followup_skill.md").read_text(encoding="utf-8")


def build_prompt(meeting_text: str) -> str:
    findings_block = "\n\n".join(
        f"[{f['topic']}] {f['summary']} (Source: {f['source']})"
        for f in MARKET_FINDINGS
    )
    return f"""{SKILL_INSTRUCTIONS}

---

## Meeting Note (input)
{meeting_text}

## Market Findings Pool (input)
{findings_block}

---

Apply the Skill above to this meeting. Follow the Output Format exactly.
Filter the findings pool down to only what is relevant to this specific
meeting's stakeholder and concerns — do not include irrelevant findings.
"""


def apply_skill_to_meeting(client: Anthropic, meeting_path: Path) -> str:
    meeting_text = meeting_path.read_text(encoding="utf-8")
    prompt = build_prompt(meeting_text)

    response = client.messages.create(
        model=MODEL,
        max_tokens=1200,
        messages=[{"role": "user", "content": prompt}],
    )
    return response.content[0].text


def main() -> None:
    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        raise SystemExit(
            "ANTHROPIC_API_KEY is not set. Add it to your environment or a .env file."
        )

    client = Anthropic(api_key=api_key)
    OUTPUT_DIR.mkdir(exist_ok=True)

    for filename in MEETING_FILES:
        meeting_path = Path(filename)
        if not meeting_path.exists():
            print(f"Skipping {filename}: file not found.")
            continue

        print(f"Processing {filename}...")
        memo = apply_skill_to_meeting(client, meeting_path)

        output_path = OUTPUT_DIR / f"{meeting_path.stem}_followup_memo.md"
        output_path.write_text(memo, encoding="utf-8")
        print(f"  -> wrote {output_path}")

    print("Done. All memos written to the output/ directory.")


if __name__ == "__main__":
    main()
