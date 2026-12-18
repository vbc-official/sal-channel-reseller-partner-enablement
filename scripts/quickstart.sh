#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="373"
SKILL_SLUG="sal-channel-reseller-partner-enablement"
REPO_URL="https://github.com/vbc-official/sal-channel-reseller-partner-enablement.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Partner Types & Economics" "Referral vs. Reseller vs. Services/SI tiers, margin/rev-share %, and discount rules."
  printf '  - %s: %s\n' "Deal Registration Policy" "Eligibility criteria, approval SLA, protection window (e.g., 90 days), and conflict resolution."
  printf '  - %s: %s\n' "Direct vs. Channel RoE" "Compensation neutrality rules for direct AEs working with partner-sourced deals."
  printf '  - %s: %s\n' "Partner Enablement Assets" "Co-brandable pitch deck, ICP sheet, demo video, and pricing/quoting guide."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Partner Program Guide (tiers, margins, deal registration SLA, Rules of Engagement)."
  printf '%s\n' "2. [ ] AE-Partner compensation neutrality policy."
  printf '%s\n' "3. [ ] Partner-in-a-Box enablement kit (deck, ICP sheet, demo guide, services playbook)."
  printf '%s\n' "4. [ ] Partner activation scorecard tracking deal registrations and sourced ARR."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
