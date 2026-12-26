# 🏛️ Governance Registry (`governance/README.md`)

## 1. Two-Tier Skill Registry (`7 Tier A + 3 Tier B`)

| Skill | Tier | Version | Changelog | Decisions | State |
|---|---|---|---|---|---|
| **`cutframe-planner`** | Tier A (`skills/`) | `v1.0.0` | [CHANGELOG.md](../skills/cutframe-planner/CHANGELOG.md) | [DECISION-LOG.md](cutframe/DECISION-LOG.md) | [OPERATING-STATE.md](cutframe/OPERATING-STATE.md) |
| **`cutframe-script`** | Tier A (`skills/`) | `v1.0.0` | [CHANGELOG.md](../skills/cutframe-script/CHANGELOG.md) | [DECISION-LOG.md](cutframe/DECISION-LOG.md) | [OPERATING-STATE.md](cutframe/OPERATING-STATE.md) |
| **`cutframe-audio`** | Tier A (`skills/`) | `v1.0.0` | [CHANGELOG.md](../skills/cutframe-audio/CHANGELOG.md) | [DECISION-LOG.md](cutframe/DECISION-LOG.md) | [OPERATING-STATE.md](cutframe/OPERATING-STATE.md) |
| **`cutframe-code`** | Tier A (`skills/`) | `v1.0.0` | [CHANGELOG.md](../skills/cutframe-code/CHANGELOG.md) | [DECISION-LOG.md](cutframe/DECISION-LOG.md) | [OPERATING-STATE.md](cutframe/OPERATING-STATE.md) |
| **`cutframe-ai`** | Tier A (`skills/`) | `v1.0.0` | [CHANGELOG.md](../skills/cutframe-ai/CHANGELOG.md) | [DECISION-LOG.md](cutframe/DECISION-LOG.md) | [OPERATING-STATE.md](cutframe/OPERATING-STATE.md) |
| **`cutframe-audit`** | Tier A (`skills/`) | `v1.0.0` | [CHANGELOG.md](../skills/cutframe-audit/CHANGELOG.md) | [DECISION-LOG.md](cutframe/DECISION-LOG.md) | [OPERATING-STATE.md](cutframe/OPERATING-STATE.md) |
| **`cutframe-polish`** | Tier A (`skills/`) | `v1.0.0` | [CHANGELOG.md](../skills/cutframe-polish/CHANGELOG.md) | [DECISION-LOG.md](cutframe/DECISION-LOG.md) | [OPERATING-STATE.md](cutframe/OPERATING-STATE.md) |
| **`skill-interact`** | Tier B (`.agents/skills/`) | `v1.0.0` | [CHANGELOG.md](../.agents/skills/skill-interact/CHANGELOG.md) | [DECISION-LOG.md](cutframe/DECISION-LOG.md) | [OPERATING-STATE.md](cutframe/OPERATING-STATE.md) |
| **`style-trainer`** | Tier B (`.agents/skills/`) | `v1.0.0` | [CHANGELOG.md](../.agents/skills/style-trainer/CHANGELOG.md) | [DECISION-LOG.md](cutframe/DECISION-LOG.md) | [OPERATING-STATE.md](cutframe/OPERATING-STATE.md) |
| **`self-heal`** | Tier B (`.agents/skills/`) | `v1.0.0` | [CHANGELOG.md](../.agents/skills/self-heal/CHANGELOG.md) | [DECISION-LOG.md](cutframe/DECISION-LOG.md) | [OPERATING-STATE.md](cutframe/OPERATING-STATE.md) |

## 2. Shared Base Library & Tracking Assets

| Asset | Purpose | Canonical Path |
|---|---|---|
| **Style Training Dashboard** | Objective `0–100` readiness scores, `Safe to Use?` gate & `Last Updated` dates | [library/video-design-styles/TRAINING-DASHBOARD.md](../library/video-design-styles/TRAINING-DASHBOARD.md) |
| **Video Design Styles Registry** | `19` distinct styles declaring `Supports` + `Recommended` engine tags | [library/video-design-styles/README.md](../library/video-design-styles/README.md) |
| **Script Frameworks Registry** | `7` unified frameworks (`bitep` flagship + 6 proven video formats) | [library/script-frameworks/README.md](../library/script-frameworks/README.md) |
| **Platform Adapters** | Isolated `platforms/code/` and `platforms/ai/` (`google-flow` + template) | [platforms/README.md](../platforms/README.md) |
| **Release & Invariant Checks** | Two-Tier boundary, `library/`, 10-skill `v1.0.0`, 11-way `LICENSE.md`, AST | [scripts/dev_mode.py](../scripts/dev_mode.py) · [scripts/self_heal.py](../scripts/self_heal.py) |
