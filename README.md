# Business Development Assignment 4B — ED Nurse Onboarding Dashboard

## Project Overview
This project documents a simulated Business Development sales cycle for a fictional product — an Emergency Department Nurse Onboarding Dashboard sold to hospitals — used to complete Assignment 4B. It combines three fictional stakeholder meetings, live web research to support the recommendations made in those meetings, and a Claude Skill that automatically synthesizes each meeting with relevant market findings into a follow-up memo with owners and timelines.

## Folder Contents
| File | Description |
|---|---|
| `meeting1.md` | Meeting notes — Emergency Department Manager |
| `meeting2.md` | Meeting notes — Hospital HR Director |
| `meeting3.md` | Meeting notes — Clinical Education Director |
| `stage1-grasp.md` | GRASP breakdown for the meeting notes + research stage |
| `stage2-grasp.md` | GRASP breakdown for the Claude Skill design stage |
| `followup_skill.md` | The Claude Skill definition (`meeting-followup-memo`) |
| `batch_script.py` | Python script that applies the Skill to all three meetings |
| `example_output_memo.md` | Sample memo produced by the Skill (Meeting 2) |
| `validation_note.md` | Testing notes: a weak-input edge case and a search-refinement case |
| `README.md` | This file |

## How to Run the Batch Script
1. Install dependencies:
   ```bash
   pip install anthropic python-dotenv
