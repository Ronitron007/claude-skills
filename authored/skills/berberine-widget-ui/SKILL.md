---
name: berberine-widget-ui
description: Design, simplify, and review desktop widget UIs with clear visual hierarchy, progressive disclosure, plain language, and mandatory cross-model 15-point screenshot hill-climbing before operator handoff. Use whenever designing, building, or fixing any widget or desktop panel UI.
---

# Desktop Widget UI Design & Review

Use this skill before writing or modifying any widget page UI. Great widget UI answers **"what needs me right now?"** in two seconds, uses the installed kit natively, and earns a 15/15 cross-model screenshot score before reaching the operator.

## 1. Precedence & Method

- **Kit & brand beat generic rules:** Build from the **actual kit parts installed in the target runtime** (inspect the live shell's `src/ui/` first—never assume unreleased components exist). Keep each kit primitive's built-in font weights, sizes, focus rings, and press behavior rather than overriding them with generic frontend-skill defaults (custom fonts, forced 40px targets, custom press scaling).
- **Skill sequence:**
  1. **Before code:** Run `critique`, `distill`, and `clarify` on the layout and copy, then get another model's critique on the layout before writing JSX.
  2. **After build:** Run `audit` on the built page and capture screenshots of all required states.
  3. **Hill-climb with another model:** Score 15/15 from screenshots only (Section 6) before showing the operator.

## 2. Visual Hierarchy & Information Architecture

- **Action first, history below:** Put the current decision/action block at the top above the fold. Put compact progress/history steps **below** the action block so they never compete with "what needs my eye right now".
- **Open on what waits:** In multi-item widgets, group items by **`Needs you`**, **`Working`**, and **`Done`** (collapsed). Default to the first item needing the operator (if exactly one waits, open it; if none wait, show a calm `"Nothing needs you"` state).
- **Make the primary CTA unmistakable:** The primary action button (e.g. `Approve plan`) must be the **largest, highest-contrast button on screen**, visible above the fold (and pinned at the bottom in narrow viewports).
- **Confirm every press inline:** After clicking a primary action, show a one-line plain-English confirmation of what just happened (e.g. `"Approved. Claude is checking the code before building."`)—no unnecessary confirmation dialogs.
- **Place errors beside the trigger:** Render action errors directly next to the button that failed, never stranded at the top of the page.
- **Never hide decision-critical context:** Collapse secondary metadata (file paths, commit SHAs, actor rosters, extra refs) into a closed `Details` disclosure, **but never hide facts required for the current decision** (such as the operator's original request, any high-risk warning/assumption, or an open conflict choice). Hide default/standard labels (e.g. hide tier when `standard`, show only when `high-risk`).

## 3. Plain Copy & Real Affordances

- **Speak human, not internal state names:** Replace internal enums/jargon with plain active language (`Approve the plan`, `Ask for changes`, `Changed since review`, `Must fix`, `Gemini is updating the spec`).
- **Zero dead text:** Never render raw file paths as dead text. Provide one real button (`Read spec`, `Read plan`) wired to open the file in the editor; cut redundant copy/preview clutter.
- **Never leak drafts across items:** Key form drafts (notes, decisions, replies) by item ID so switching items can never submit a draft onto the wrong record.

## 4. Typography, Color & Surface Hygiene

- **No double-card nesting:** When the widget host already renders a card surface (`brne-surface`), do **not** wrap the main content in another `<Card>` (avoids box-in-box clutter and `CardHeader` padding mismatches).
- **Concrete type scale:** `18px` title, `14px` primary body text, `12px` quiet/secondary metadata. Keep kit component weights (e.g. `Button`/`Badge` 600); cap custom body/label text at `500`. Apply `-webkit-font-smoothing: antialiased` and `tabular-nums` on counts.
- **Readable line length:** Cap prose blocks at `~70ch` (`max-w-[70ch]`) so text never stretches across wide windows.
- **Separate semantic colors strictly:**
  - **Yellow / Accent:** Your move / needs operator attention.
  - **Red / Destructive:** Broken / failed build / must-fix blocker.
  - **Green / Positive:** Done / verified / resolved.
  - Never use red for routine waiting states or yellow for resolved states.
- **High-contrast selection:** Mark the active/selected row with a tinted fill + crisp left accent bar (≥3:1 contrast)—never rely on a faint border alone.
- **Accessibility basics:** Tie every `<label htmlFor>` to its input `id`.
- **Responsive small windows (`<768px`):** Show list **or** detail view with a `← Back` button and fixed bottom action bar—never stack a 10-item list above the active detail pane.

## 5. Required States to Build & Inspect

Always verify every built page against:
1. Loading state
2. Error state (beside the failed action button)
3. Empty / nothing-waiting state
4. Ten items (list density, scrolling, narrow-window Back navigation)
5. Long text (`~70ch` wrap, zero horizontal overflow down to `320px`)
6. Light and dark skins

## 6. Mandatory Cross-Model 15-Point Hill-Climb (Open-Ended UI Rule)

Widget UI design is an **open-ended task**. Self-review (even in a fresh session of the same model) does **not** count—you MUST consult a **different model family** both before code and on live built screenshots:

- **Score 5 states × 3 questions = 15 points** (reviewer sees **screenshots only**, no code explanation):
  - **5 states:** (1) Nothing waits, (2) One approval ready, (3) An open conflict choice, (4) A failed build, (5) Ten plans in list.
  - **3 questions per screenshot:**
    1. *What waits right now?* (1 pt)
    2. *What button do I press?* (1 pt)
    3. *What happened after / where is the result?* (1 pt)
- **Loop:** Fix the lowest-scoring screenshot/issue first, rebuild, capture fresh screenshots, and re-score with the other model. Present the widget to the operator once it hits **15/15** (or report any remaining blocker transparently).
