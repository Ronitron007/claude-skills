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

## Composable `<Slot>`: Controls the Agent Draws at Runtime

A `<Slot>` is one region of a widget page where an agent draws and swaps OpenUI controls while the widget runs, with no rebuild. **The engine stays. The controls change.**

**Availability:** Not shipped yet (`composable_slot`, Spec Board #35). Use it only when the guide of the running app (`widget_guide`) names it. Until then, do not copy a `slot/` folder into a new widget.

### Use one only when at least 3 of these 4 hold

1. A fixed, rich engine must keep running: audio, WebGL, a simulation, or an interactive canvas.
2. There are too many parameters or questions to show at once.
3. The controls depend on what the user just asked in plain words ("make the bass dirtier").
4. Dragging and seeing the result at once beats another chat turn.

Good fits: a music studio, a photo grader, a physics or finance simulator. Bad fits: notes, boards, to-do lists, settings, timers, status cards, fixed dashboards. For those, build a normal page.

### When you build the widget

- **Split fixed from drawn:** The engine, the main view, navigation, and the primary action are fixed page code. Only request-dependent controls go in the slot. If the hand learns where it is, keep it fixed.
- **One slot per widget:** Put it directly below or beside the engine, so the user sees the control and its effect together. Never add a second slot; use `Compare`, or draw both options in the one slot.
- **Declare ports first:** A port is a named value the engine reads (`bassDrive`), with a plain label, a range, a unit, a start value, and a hint. Expose every parameter worth changing, because an agent can only draw controls for ports that exist.
- **Design the empty slot:** Show one line with an example request, such as `"Ask for a dirtier bass"`. Never leave a blank box.
- **The engine must work with an empty or broken slot.** Create the engine once. Never recreate it when the data changes.

**Setup** (names from the draft plan, not final until Rohan approves it):

- Host, `src/index.ts`: `initialState: ctx.slot.start(PORTS)` and `actions: ctx.slot.actions(PORTS, ABOUT)`. The runtime provides it, so import nothing.
- Page: `import { SlotFrame, PortsContext, useSlotPorts } from '@berberine/shell/slot'`. Call `const ports = useSlotPorts(s)`, wrap the page in `<PortsContext.Provider value={ports}>`, then add `<SlotFrame data={s} id="main" hint="Ask for a dirtier bass" />`.

### When you draw in the slot

1. Call the widget's `guide` for its ports and controls.
2. `draw` **one to four** controls that answer the user's words. Name the drawing by the result (`Dirty bass`).
3. Call `look`. `validated` means the host accepted the drawing. `shown` means the window painted it; it stays false while the window is hidden, so do not wait for it. Fix anything in `errors`.
4. For a small change, use `edit` with only the changed statements and the `rev` that `look` gave. If it is refused, the drawing changed: `look` again. Use `open` to go back to an earlier drawing.

| The user wants | Draw |
|---|---|
| One quality in plain words ("dirtier", "warmer") | `Macro`: one knob that moves several ports |
| Ideas to try | Two to four `Look` buttons, side by side |
| To hear or see the difference | `Compare`: hold it to see the state before this drawing |
| One exact value | `Knob` or `Fader`, with a narrow, useful range |
| Two linked values | `Pad`, with its edges named |
| On/off, or one of a few options | `OnOff` or `Choice` |
| A step pattern | `Roll` |
| A target to reach | `Goal`, only when the widget has readings |

- **Label by effect, not by port:** `Dirt`, not `bassDrive`.
- **Add `Compare`** to any drawing that changes how something looks or sounds.
- **Never redraw the whole engine's controls.** A wall of knobs is the problem the slot solves.

### Extra states to check

Empty slot; a drawing with four controls at `320px`; a broken control (its error shows inside the slot and the engine keeps running); a swap of drawings while the engine runs (no restart, no jump).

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
