---
name: berberine-widget-ui
description: Design, simplify, and review Berberine widget pages and desktop widget UIs with clear visual hierarchy, progressive disclosure, plain language, and mandatory cross-model screenshot score hill-climbing before operator handoff. Use whenever designing, building, or fixing any widget page, spec-board view, or desktop panel layout.
---

# Desktop Widget UI Design & Review

Use this skill before writing or modifying any widget page UI. Great widget UI answers **"what needs me right now?"** in two seconds, uses the installed kit natively, and earns a full cross-model screenshot score before reaching the operator.

## Precedence & Method

- **Kit & brand beat generic rules:** Build from the **actual kit parts installed in the target runtime** (inspect the live shell's `src/ui/` first—never assume unreleased components exist). Keep each kit primitive's built-in font weights, sizes, focus rings, and press behavior rather than overriding them with generic frontend-skill defaults (custom fonts, forced 40px targets, custom press scaling).
- **Skill sequence:**
  - **Before code:** Run `critique`, `distill`, and `clarify` on the layout and copy, then get another model's critique on the layout before writing JSX.
  - **After build:** Run `audit` on the built page and capture screenshots of all required states.
  - **Hill-climb with another model:** Reach 15/15 on the cross-model screenshot score (see **Cross-Model Screenshot Score** below) before showing the operator.

## Visual Hierarchy & Information Architecture

- **Action first, history below:** Put the current decision/action block at the top above the fold. Put compact progress/history steps **below** the action block so they never compete with "what needs my eye right now".
- **Open on what waits:** In multi-item widgets, group items by **`Needs you`**, **`Working`**, and **`Done`** (collapsed). Default to the first item needing the operator (if exactly one waits, open it; if none wait, show a calm `"Nothing needs you"` state).
- **Make the primary CTA unmistakable:** Make the primary action button (e.g. `Approve plan`) unmistakable by **fill, contrast, and first placement**, visible above the fold (and pinned at the bottom in narrow viewports). If it is disabled, state why right beside it (e.g. `"Pick an answer first"`).
- **Name outcomes on choice buttons:** When asking the operator to pick between options, label buttons by the **outcome** (`Cancel the edit`, `Save the edit`) with the suggesting model as quiet secondary text—never force the operator to pick by vendor name alone.
- **Confirm every press inline:** After clicking a primary action, show a one-line plain-English confirmation of what just happened (e.g. `"Approved. Claude is checking the code before building."`)—no unnecessary confirmation dialogs.
- **Place errors beside the trigger:** Render action errors directly next to the button that failed, never stranded at the top of the page.
- **Never hide decision-critical context:** Collapse secondary metadata (file paths, commit SHAs, actor rosters, extra refs) into a closed `Details` disclosure, **but never hide facts required for the current decision** (such as the operator's original request, any high-risk warning/assumption, or an open conflict choice). Hide default/standard labels (e.g. hide tier when `standard`, show only when `high-risk`).

## Plain Copy & Real Affordances

- **Speak human, not internal state names:** Replace internal enums/jargon with plain active language (`Approve the plan`, `Ask for changes`, `Changed since review`, `Must fix`, `Gemini is updating the spec`).
- **Zero dead text:** Never render raw file paths as dead text. Provide one real button (`Read spec`, `Read plan`) wired to open the file in the editor; cut redundant copy/preview clutter.
- **Never leak drafts across items:** Key form drafts (notes, decisions, replies) by item ID so switching items can never submit a draft onto the wrong record.

## Typography, Color & Surface Hygiene

- **No double-card nesting:** When the widget host already renders a card surface (`brne-surface`), do **not** wrap the main content in another `<Card>` (avoids box-in-box clutter and `CardHeader` padding mismatches).
- **Concrete type scale:** `18px` title, `14px` primary body text, `12px` quiet/secondary metadata. Keep kit component weights (e.g. `Button`/`Badge` 600); cap custom body/label text at `500`. Apply `-webkit-font-smoothing: antialiased` and `tabular-nums` on counts.
- **Readable line length:** Cap prose and dividers consistently at `~70ch` (`max-w-[72ch]`) so text never stretches across wide windows and divider widths stay consistent across states.
- **Separate semantic colors strictly:**
  - **Yellow / Accent:** Your move / needs operator attention.
  - **Red / Destructive:** Broken / failed build / must-fix blocker.
  - **Green / Positive:** Done / verified / resolved.
  - Never use red for routine waiting states or yellow for resolved states.
- **High-contrast selection:** Mark the active/selected row with a tinted fill + crisp left accent bar (≥3:1 contrast)—never rely on a faint border alone.
- **Accessibility basics:** Tie every `<label htmlFor>` to its input `id`.
- **Responsive small windows (`<768px`):** Show list **or** detail view with a `← Back` button and fixed bottom action bar—never stack a 10-item list above the active detail pane.

## Required States to Build & Inspect

Always verify every built page against:
- Loading state
- Error state (placed beside the failed action button)
- Empty / nothing-waiting state
- Ten items (with realistic titles, list density, scrolling, narrow-window Back navigation)
- Long text (`~70ch` wrap, zero horizontal overflow down to `320px`)
- Light and dark skins

## Cross-Model Screenshot Score

Widget UI design is an **open-ended task**. Self-review (even in a fresh session of the same model) does **not** count—consult a **different model family** both before code and on live built screenshots:

- **Score five states × three questions = 15 points** (reviewer sees **screenshots only**, no code explanation):
  - **Five states:** Nothing waits; One approval ready (**before + after Approve**); An open conflict choice (**before + after picking an outcome**); A failed build; Ten plans in list (**before + after Approve**).
  - **Three questions per state:**
    - *What waits right now?* (1 pt)
    - *What button do I press?* (1 pt)
    - *What happened after / where is the result?* (1 pt — verified via the after-press screenshot on interactive states)
- **Loop:** Fix the lowest-scoring defect first, rebuild, capture fresh before/after screenshots, and re-score with the other model. Present the widget to the operator once it reaches **15/15** (or report any remaining blocker transparently).
