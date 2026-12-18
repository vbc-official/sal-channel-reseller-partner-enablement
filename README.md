# Enabling Reseller and Agency Partners with Co-Selling Playbooks (Trang bị bộ công cụ đồng bán hàng cho đối tác đại lý và Agency)

> **Category / Danh mục:** Sales, CRM & Customer Success | **Repository:** `vbc-official/sal-channel-reseller-partner-enablement` | **License:** MIT

- **EN:** Builds scalable reseller, agency, and referral partner programs with clear deal registration, margin tiers, co-selling rules of engagement, and ready-to-use sales enablement kits.
- **VI:** **Trang bị bộ công cụ đồng bán hàng cho đối tác đại lý và Agency** - Xây dựng chương trình đối tác phân phối, agency và giới thiệu dễ mở rộng với quy trình đăng ký thương vụ rõ ràng, bậc chiết khấu, quy tắc phối hợp bán hàng và tài liệu hỗ trợ sẵn dùng.

---

## 1. Overview & Core Capabilities / Tổng quan & Chức năng

This bilingual SEO skill equips AI agents and practitioners with a complete, repeatable execution workflow for **Enabling Reseller and Agency Partners with Co-Selling Playbooks** (**Trang bị bộ công cụ đồng bán hàng cho đối tác đại lý và Agency**):
1. **Input Schema Enforcement / Kiểm tra đầu vào:** Validates 4 required input fields before execution begins.
2. **Structured 5-Step Workflow / Quy trình 5 bước chuẩn:** Guides execution from discovery and standards checks through final deliverable generation.
3. **Guardrails & Quality Gate / Kiểm soát chất lượng:** Enforces domain rules, highlights common failure modes, and provides a 4-item verification checklist.

## 2. When to Use & Sample Prompts / Khi nào sử dụng & Câu lệnh mẫu

- Launching or professionalizing a B2B reseller, implementation agency, or referral partner channel.
- Eliminating channel conflict between direct AEs and partners competing for the same accounts.
- Activating signed partners who have completed agreements but have not yet sourced pipeline.

**Sample Prompts (EN / VI):**
- *"Use `sal-channel-reseller-partner-enablement` to execute Enabling Reseller and Agency Partners with Co-Selling Playbooks for my current project."*
- *"Áp dụng skill `sal-channel-reseller-partner-enablement` (Trang bị bộ công cụ đồng bán hàng cho đối tác đại lý và Agency) cho dự án hiện tại và xuất checklist nghiệm thu."*
- *"Generate the required input template and verification checklist for Enabling Reseller and Agency Partners with Co-Selling Playbooks."*

## 3. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn

- Partners sell what is easy to pitch, easy to price, and profitable to service; remove friction from deal registration and enablement.
- Crystal-clear Rules of Engagement (RoE) prevent direct-vs-partner channel conflict before it starts.
- Enablement must be hands-on and co-selling led; a 60-slide portal dump never activates a partner.

## 4. Required Inputs / Dữ liệu đầu vào

| Input Field | Requirement & Format |
| :--- | :--- |
| **Partner Types & Economics** | Referral vs. Reseller vs. Services/SI tiers, margin/rev-share %, and discount rules. |
| **Deal Registration Policy** | Eligibility criteria, approval SLA, protection window (e.g., 90 days), and conflict resolution. |
| **Direct vs. Channel RoE** | Compensation neutrality rules for direct AEs working with partner-sourced deals. |
| **Partner Enablement Assets** | Co-brandable pitch deck, ICP sheet, demo video, and pricing/quoting guide. |

**Sample JSON Payload (`input.json`):**
```json
{
  "Partner Types & Economics": "<Referral vs. Reseller vs. Services/SI tiers, mar>",
  "Deal Registration Policy": "<Eligibility criteria, approval SLA, protection w>",
  "Direct vs. Channel RoE": "<Compensation neutrality rules for direct AEs wor>",
  "Partner Enablement Assets": "<Co-brandable pitch deck, ICP sheet, demo video, >"
}
```

## 5. Step-by-Step Workflow / Quy trình thực hiện từng bước

### Step 1: Define Partner Tiers, Margins, and Deal Registration
  - Establish clear partner tiers (e.g., Registered, Silver, Gold) tied to sourced ARR and certified reps.
  - Publish a simple deal registration workflow with a 48-hour approval SLA and 90-day exclusivity protection.

### Step 2: Eliminate Direct Sales Channel Conflict
  - Make direct AEs compensation-neutral (full quota credit) on partner-sourced or partner-assisted deals.
  - Define exact tie-breaker rules when both a direct rep and a partner claim an account.

### Step 3: Deliver a Concise Partner-in-a-Box Kit
  - Provide a 10-slide co-brandable pitch deck, 3-minute demo script, ICP checklist, and mutual services opportunity map.
  - Highlight how the partner makes money beyond license margin (implementation, retainers, advisory).

### Step 4: Run Joint Account Mapping and First-3-Deals Co-Selling
  - Conduct an account-mapping session to identify 5-10 warm mutual targets.
  - Pair your direct AE/SE with the partner on their first 3 deals to model discovery and closing live.

### Step 5: Track Partner Activation and Pipeline Health
  - Measure Time-to-First-Deal-Reg, active-partner ratio, and partner-sourced win rate.
  - Conduct quarterly business reviews with top 20% partners and sunset inactive tier benefits.

## 6. Rules, Formulas & Guardrails / Quy tắc & Định mức kiểm soát

- Deal Registration SLA: Review and approve/decline within <= 48 business hours; protect approved deals for 90 days.
- AE Comp Neutrality Rule: Direct AEs receive 100% quota retirement on partner-sourced deals to encourage co-selling.
- Partner Activation Metric: % of onboarded partners submitting >= 1 qualified deal registration within 60 days.

## 7. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu

### Common Pitfalls to Avoid
- [!] Penalizing direct AEs' commission on partner deals, causing direct reps to block or steal partner opportunities.
- [!] Signing 50 partners for press releases and providing zero co-selling support, leaving 90% dormant.
- [!] Making deal registration and quoting so slow that partners pitch a competitor instead.

### Verification Checklist
- [ ] Partner Program Guide (tiers, margins, deal registration SLA, Rules of Engagement).
- [ ] AE-Partner compensation neutrality policy.
- [ ] Partner-in-a-Box enablement kit (deck, ICP sheet, demo guide, services playbook).
- [ ] Partner activation scorecard tracking deal registrations and sourced ARR.

## 8. Installation & Repository Layout / Hướng dẫn Cài đặt & Cấu trúc Kho

### Quick Install / Cài đặt nhanh
```bash
git clone https://github.com/vbc-official/sal-channel-reseller-partner-enablement.git
```

- **Antigravity Plugin:** Copy this repository into `%USERPROFILE%\.gemini\config\plugins\sal-channel-reseller-partner-enablement` (Windows) or `~/.gemini/config/plugins/sal-channel-reseller-partner-enablement` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** Copy `skills/sal-channel-reseller-partner-enablement/` into `.agents/skills/sal-channel-reseller-partner-enablement` or `.claude/skills/sal-channel-reseller-partner-enablement`.

### Repository Layout / Cấu trúc tệp
```text
sal-channel-reseller-partner-enablement/
├── SKILL.md                              # Bilingual EN/VI agent instruction specification
├── skills/sal-channel-reseller-partner-enablement/SKILL.md         # Plugin-compatible skill path
├── plugin.json                           # Antigravity plugin manifest
├── README.md                             # Bilingual EN/VI user & SEO guide
└── assets/icon.svg
```

## License / Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
