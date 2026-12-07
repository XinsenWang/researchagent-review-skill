<p align="center">
  <img src="showcase/hero_en.png" alt="ProfessorReview v4.1 Hero Banner" width="100%" />
</p>

<p align="center">
  <strong>English</strong> · <a href="README_zh.md">简体中文</a> · <a href="docs/index.html">Live Showcase Page</a> · <a href="demo/demo_real_professor_audit.html">Interactive UI Demo</a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Version-v12.3%20(Audit%20v4.1)-111827?style=for-the-badge" alt="Version" />
  <img src="https://img.shields.io/badge/Style-Real%20Professor%20·%20Zero%20Fluff-dc2626?style=for-the-badge" alt="Style" />
  <img src="https://img.shields.io/badge/UI-Standalone%203--Col%20HTML%20+%20Live%20JSON-2563eb?style=for-the-badge" alt="UI" />
  <img src="https://img.shields.io/badge/Works%20With-Claude%20·%20Codex%20·%20Antigravity-059669?style=for-the-badge" alt="Compatibility" />
</p>

---

## Why ProfessorReview?

Most AI peer-review prompts produce **polite, hollow clichés** (*"This paper has certain innovation, but methodological rigor and discussion depth could be further improved"*). Authors read them and still have **no idea what is actually broken or why an editor will reject the paper**.

**ProfessorReview (`researchagent-review` v12.3)** enforces a strict **Real-Professor Language Contract**: it audits manuscripts like a blunt, experienced journal associate editor holding a red pen — checking equations against tables with a calculator, catching mismatched sample sums, exposing unadjusted confounders, and giving **drop-in minimal fixes** in an interactive standalone HTML workbench.

<p align="center">
  <img src="showcase/comparison_ai_vs_prof.png" alt="Hollow AI Review vs Real Professor Review" width="100%" />
</p>

---

## Core Architecture

1. **Real-Professor 4-Part Plain-Spoken Diagnosis (Zero Fluff Blacklist)**
   - **🧑‍🏫 Professor's Blunt Take**: 1 plain sentence telling you in 3 seconds what is actually wrong.
   - **🔍 Where It Breaks**: Exact page, section, table, quote, and arithmetic/logic verification.
   - **⚡ Rejection Risk**: What a real reviewer or AE will do if you submit it as-is.
   - **🛠️ Easiest Fix**: Minimal copy-paste replacement text or exact structural/statistical patch.
2. **Highest-Priority Dual Gates**
   - **Gate 1 — RQ ↔ Conclusion 5-Column Audit**: Verifies whether every research question in the Introduction is actually answered in the Conclusion (no dodging, no self-contradiction).
   - **Gate 2 — Intro / Abstract / Ending Application Loop**: Ensures the target user, scenario, and actionable recommendation stay consistent and within measured evidence bounds.
3. **3-Perspective Lightweight Review Panel + 5 Practical Exemptions**
   - Tags every major issue with **`[Editor / Desk-Reject]`**, **`[Methodology / Devil's Advocate]`**, or **`[Empirical Hard-Error Check]`**.
   - **5 Zero-False-Positive Exemptions**: Never flags system-generated statements (`CRediT`, `Competing Interest`, `Data Availability`, `Generative AI`), never grades missing ethics approval numbers in main text as fatal A-level defects, respects no-space-before-citation conventions (`patients[1,2]`), appends an explicit AI-vision verification warning on figure-reading issues, and focuses reference checks on authenticity + relevance rather than older standard years.
4. **Standalone Interactive UI + Auto-Open + Live JSON Sync**
   - **3-Column Word-Mode Review Workbench** (`assets/audit_v4_word_mode_template.html`) with Professor Verdict Card, Dual-Gate tables, clickable page highlights, closure status tracking, dark/light frosted theme, and 1-click **Transfer to Rebuttal Studio**.
   - **Point-by-Point Rebuttal Studio** (`assets/rebuttal_studio_template.html`) with triage (`Must-Run Analysis / Existing Data / Scope Boundary`), AE executive summary, and red/green diffs.
   - **Live Sync Launcher** (`scripts/launch_review_ui.py`): Automatically opens the HTML in your default browser and saves every checkbox/edit in real time to `.sync.json`.

---

## Standalone UI Gallery

<table>
  <tr>
    <td width="50%">
      <strong>Professor Verdict & Dual-Gate Alignment</strong><br/>
      <img src="showcase/shot_core_verdict.png" alt="Professor Verdict and Dual Gate View" width="100%" />
    </td>
    <td width="50%">
      <strong>3-Column Word-Mode Annotations (4-Part Blunt Diagnosis)</strong><br/>
      <img src="showcase/shot_word_annotations.png" alt="Word Mode Annotations View" width="100%" />
    </td>
  </tr>
  <tr>
    <td width="50%">
      <strong>8-Dimension Score Radar & Devil's Advocate</strong><br/>
      <img src="showcase/shot_score_radar.png" alt="Score Radar and Devil's Advocate View" width="100%" />
    </td>
    <td width="50%">
      <strong>1-Click Point-by-Point Rebuttal Studio</strong><br/>
      <img src="showcase/shot_rebuttal_studio.png" alt="Point-by-Point Rebuttal Studio" width="100%" />
    </td>
  </tr>
</table>

---

## Quick Start

### 1. One-Command Skill Install

**Windows (PowerShell):**
```powershell
git clone https://github.com/XinsenWang/researchagent-review-skill.git
cd researchagent-review-skill
.\install.ps1 -AlsoClaude
```

**macOS / Linux:**
```bash
git clone https://github.com/XinsenWang/researchagent-review-skill.git
cd researchagent-review-skill
bash install.sh --also-claude
```

### 2. Single-File Portable Edition
Prefer a single Markdown skill you can drop into any agent? Use [`dist/professor-review-standalone.md`](dist/professor-review-standalone.md) — it bundles the full specification, contract, and interactive HTML template in one file.

### 3. Launch the Interactive Demo with Live JSON Sync
```bash
python scripts/launch_review_ui.py demo/demo_real_professor_audit.html
```

---

## Repository Structure

```text
researchagent-review-skill/
├── SKILL.md                              # Root skill entry (v12.3 Real-Professor Edition)
├── references/
│   ├── built-env-paper-audit-v4.md       # Full v4.1 Real-Professor audit protocol
│   └── task-contract.md                  # Review + Rebuttal + Cover Letter contract
├── assets/
│   ├── audit_v4_word_mode_template.html  # Standalone 3-col Word-mode audit UI
│   └── rebuttal_studio_template.html     # Standalone point-by-point rebuttal UI
├── scripts/
│   └── launch_review_ui.py               # Auto-open browser + real-time /api/sync server
├── demo/
│   └── demo_real_professor_audit.html    # Live interactive Real-Professor audit demo
├── dist/
│   └── professor-review-standalone.md    # All-in-one single-file portable skill
├── docs/                                 # Standalone GitHub Pages showcase + live demo
├── showcase/                             # Custom banners & real UI screenshots
├── install.ps1 / install.sh              # 1-command installers
└── skill/researchagent-review/           # Canonical installable skill directory
```

## License
MIT © 2026 [XinsenWang](https://github.com/XinsenWang)
