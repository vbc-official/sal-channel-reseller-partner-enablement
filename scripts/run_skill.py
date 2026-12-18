#!/usr/bin/env python3
"""Python runner and input validator for sal-channel-reseller-partner-enablement."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "373",
  "slug": "sal-channel-reseller-partner-enablement",
  "title": "Enabling Reseller and Agency Partners with Co-Selling Playbooks",
  "description": "Builds scalable reseller, agency, and referral partner programs with clear deal registration, margin tiers, co-selling rules of engagement, and ready-to-use sales enablement kits.",
  "category": "Sales, CRM & Customer Success",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Partner Types & Economics",
      "detail": "Referral vs. Reseller vs. Services/SI tiers, margin/rev-share %, and discount rules."
    },
    {
      "field": "Deal Registration Policy",
      "detail": "Eligibility criteria, approval SLA, protection window (e.g., 90 days), and conflict resolution."
    },
    {
      "field": "Direct vs. Channel RoE",
      "detail": "Compensation neutrality rules for direct AEs working with partner-sourced deals."
    },
    {
      "field": "Partner Enablement Assets",
      "detail": "Co-brandable pitch deck, ICP sheet, demo video, and pricing/quoting guide."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Define Partner Tiers, Margins, and Deal Registration",
      "actions": [
        "Establish clear partner tiers (e.g., Registered, Silver, Gold) tied to sourced ARR and certified reps.",
        "Publish a simple deal registration workflow with a 48-hour approval SLA and 90-day exclusivity protection."
      ]
    },
    {
      "stepTitle": "Eliminate Direct Sales Channel Conflict",
      "actions": [
        "Make direct AEs compensation-neutral (full quota credit) on partner-sourced or partner-assisted deals.",
        "Define exact tie-breaker rules when both a direct rep and a partner claim an account."
      ]
    },
    {
      "stepTitle": "Deliver a Concise Partner-in-a-Box Kit",
      "actions": [
        "Provide a 10-slide co-brandable pitch deck, 3-minute demo script, ICP checklist, and mutual services opportunity map.",
        "Highlight how the partner makes money beyond license margin (implementation, retainers, advisory)."
      ]
    },
    {
      "stepTitle": "Run Joint Account Mapping and First-3-Deals Co-Selling",
      "actions": [
        "Conduct an account-mapping session to identify 5-10 warm mutual targets.",
        "Pair your direct AE/SE with the partner on their first 3 deals to model discovery and closing live."
      ]
    },
    {
      "stepTitle": "Track Partner Activation and Pipeline Health",
      "actions": [
        "Measure Time-to-First-Deal-Reg, active-partner ratio, and partner-sourced win rate.",
        "Conduct quarterly business reviews with top 20% partners and sunset inactive tier benefits."
      ]
    }
  ],
  "rules": [
    "Deal Registration SLA: Review and approve/decline within <= 48 business hours; protect approved deals for 90 days.",
    "AE Comp Neutrality Rule: Direct AEs receive 100% quota retirement on partner-sourced deals to encourage co-selling.",
    "Partner Activation Metric: % of onboarded partners submitting >= 1 qualified deal registration within 60 days."
  ],
  "pitfalls": [
    "Penalizing direct AEs' commission on partner deals, causing direct reps to block or steal partner opportunities.",
    "Signing 50 partners for press releases and providing zero co-selling support, leaving 90% dormant.",
    "Making deal registration and quoting so slow that partners pitch a competitor instead."
  ],
  "checklist": [
    "Partner Program Guide (tiers, margins, deal registration SLA, Rules of Engagement).",
    "AE-Partner compensation neutrality policy.",
    "Partner-in-a-Box enablement kit (deck, ICP sheet, demo guide, services playbook).",
    "Partner activation scorecard tracking deal registrations and sourced ARR."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
