import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
