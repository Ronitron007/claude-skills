---
name: berberine-widget-ui
description: Design, simplify, and review desktop widget UIs with clear visual hierarchy, progressive disclosure, real actionable controls, and mandatory cross-model visual critique before operator handoff. Use whenever designing, building, or fixing any widget or desktop panel UI.
---

# Desktop Widget UI Design & Review

Use this skill before writing or modifying any widget page UI. Great widget UI is calm, scannable in two seconds, and ruthlessly free of clutter.

## 1. The Two-Second Rule (Visual Hierarchy First)

Before writing a single line of JSX, answer three questions from the operator's perspective:
1. **Where am I?** (Current state / stage / timeline visible at the top.)
2. **What needs my eye right now?** (One clear primary block — never buried below metadata.)
3. **What button do I click?** (One obvious primary action, visible without scrolling.)

If a screenshot fails the two-second scan, the layout is wrong — simplify before polishing.

## 2. Ruthless Progressive Disclosure

Treat desktop widget space as scarce real estate:
- **Primary canvas (always visible):** Current status/timeline, active decision or content, and primary action button(s).
- **Secondary metadata (collapsed by default):** File paths, git commit SHAs, internal IDs, role rosters, configuration details, and extra reference lists belong inside a collapsed disclosure (`Details` / `Metadata` toggle) — never dumped above the main content.
- **Zero duplication:** Never render the same file path, status, or label in two different sections on the same screen.

## 3. Zero Dead Text & Zero Fake Affordances

- Never display a raw file path unless clicking it **actually does something useful** (opens an inline preview, opens in the user's editor, or copies with visible confirmation).
- Every button must perform a real, verified action — never describe something as "clickable" or "live" unless the click handler is wired and tested.
- Keep copy plain and action-oriented (`Open in editor`, `View spec`, `Approve plan`), not cryptic internal identifiers (`plan@2`, `spec-reconcile`, `extraRefs`).

## 4. Show Real History in Multi-Stage Workflows

Whenever a widget represents a pipeline or multi-step workflow:
- Render a compact **stage timeline** at the top showing completed stages (with concise outcomes, e.g. `Spec Review · 1 resolved`), the active stage (highlighted), and upcoming stages.
- Let the user click or expand any completed stage to inspect what happened there — never hide past approvals or resolved findings behind the current gate.

## 5. Surface Hygiene & Visual Restraint

- **No card-inside-card nesting:** Use spacing, subtle dividers, and typography hierarchy instead of wrapping every sub-field in its own bordered rectangle.
- **Inspect real primitive CSS:** Never assume a shared UI component (like `CardHeader` or `Select`) includes padding or layout classes — inspect its source and verify the rendered screenshot.
- **Calm typography:** Maximum 3 font sizes, weights `<= 500` (use ink contrast and size for hierarchy, not heavy bold everywhere), `tabular-nums` for counts/revisions, `-webkit-font-smoothing: antialiased` on macOS.
- **Purposeful color:** Reserve accent/destructive fills strictly for the active step, blockers, or the single primary CTA — keep the rest neutral.
- **Responsive from narrow check to desktop:** Verify both the narrow render-check viewport (e.g. `320px`, zero horizontal overflow) and the real desktop window size.

## 6. Mandatory Cross-Model Critique (Open-Ended UI Rule)

Widget UI design is an **open-ended task**. Never rely solely on self-review before handing a new or redesigned widget to the operator:
1. Build and install/render the widget, then capture **real screenshots** of every tab and key state (empty, active decision, expanded disclosure, narrow width).
2. Send the screenshots + intended user goal to an **independent reviewer (a different model family or fresh review session)** using a concrete critique rubric:
   - Does it pass the 2-second scan?
   - Is any secondary metadata cluttering the primary view?
   - Is any text dead/non-actionable or duplicated?
   - Are there alignment, padding, clipping, or box-in-box issues?
3. Fix every valid Priority Issue raised by the reviewer and capture a fresh verification screenshot.
4. Only after independent critique passes, present the widget to the operator.
