# Designing from the scientific action

## Before a single mark

Write an internal one-line brief with the reader, action, comparison, and exact supporting source. Name the primary route with verbs. A reconstruction keeps the original framing and panel lettering when fidelity is the goal. A redesign may change graphic grammar while preserving evidence. Follow the author and venue before applying house defaults.

Plan the family of figures together. Establish the main method figure's nouns, color roles, abbreviations and type once. Use the same encoding in the ablation, error analysis and appendix. Give later figures different jobs. A few precise values can be a table. A tall full-width architecture often improves when an auxiliary branch moves below the trunk.

## Choose the view by the question

| Question | What to hold fixed | What to draw | Final check |
|---|---|---|---|
| Which cells can now interact? | Cell positions and each original region's color | Shift only the window outline. If the method uses masking, show excluded pairs where relevant. | Can a reader point to cells from two previously separate regions? |
| How does a head compute its output? | One head's accent across scales | Lead from that head to the score, mask, normalization and value weighting. | Trace one row and verify its output. Mark any simplified numbers as illustrative. |
| What changed after feedback? | Environment and task | Align the two trajectories, name the observation on the return path, show the changed action. | Hide the feedback text. If either trajectory could be inferred, restore the smallest decisive observation. |
| Where are both cavities? | Core, shell radii and colors | Separate parts in one view, section the assembled object along the same axis in another. Use a radius strip for layer order. | Compare the strip, section and dimension list. Never measure gaps from an exploded view. |
| Which particles touch? | Centers, radii and camera | Use real occlusion, broad sources and contact shadows. Validate distances numerically. | A shadow describes depth. It cannot establish physical contact on its own. |

Before export, read the draft once with all text hidden, once in grayscale and once at its final printed width. Repair hierarchy with scale and alignment. Restore a label where geometry leaves a specific ambiguity. Crop dead margins only after checking the bounding boxes of leaders, subscripts and marks.

## When a panel earns its place

1. Start with the action. Draw an uninterrupted route through inputs, transformations, returns and outputs. Branches, depth changes, sequential operations, magnified details and before/after states alone do not require lettered panels. A leader, shared scale, repeated mark or change of direction often expresses the relationship.
2. Split when the figure must support independent readings, such as two experiments with different axes or a microscopy observation alongside a separate measurement. Check the caption, in-text references and venue. Use locators when readers need to address these views individually. Preserve requested lettering during literal reproductions.
3. Decide about subtitles separately. Give a view a short subtitle only when a condition or question would otherwise be ambiguous. Keep quantities, units, mechanisms, arrows, role names and variable symbols. Draw "softmax" beside the operation and "8 × 64" on the joined tensor. Repeating "Attention computation" above that chain adds no evidence. A biological sample marked A or a variable b is not automatically a panel.
4. Hide the candidate titles and rules. If the chain breaks, reconnect the geometry first. If a specific distinction disappears, restore the shortest local cue for that distinction. Tighten empty title bands. Confirm the reading order at thumbnail size and verify the caption references after renumbering.

For recipe-based builds, the optional metadata `panel_reason` and `heading_reason` can record why a structure is intentional. The build report prompts review without deleting any supplied text. Do not turn a single flow into three titled strips simply because the script has a panel helper.

## Two practical tests against a web-template look

**Scene test.** Temporarily remove the container, fill behind the title, all corner radii, shadows and legend. If the meaning disappears, identify the missing visual object. Draw it. Keep a boundary only where it encodes a real scope such as an execution device, training phase or membrane. Use a fine bracket, line break, white space or shared baseline first. Avoid a frame for the panel, another for the stage and a pill for its name. A group in the SVG tree requires no visible box.

**Three-second test.** Reduce to 300–360 px in grayscale and briefly look away. On return, identify the input, main transformation and end state by shape and flow. If only tiles survive, make the main operation physically larger, move detail onto a secondary baseline and remove equal-weight headings. Follow the arrows backwards once. A label should be readable at final print size even if it disappears in this thumbnail.

| If the draft says | Draw the operation | Check the science |
| --- | --- | --- |
| Patch embedding | Partition the actual input or a declared toy pattern, then show its feature lattice. | Patch count versus image stride, special tokens and order. |
| Feature extraction | Show changing fields, receptive footprints or channel slabs. | Label full dimensions if a grid is reduced. |
| Freeze / adapt | Change tone at the exact boundary and put a range bracket above it. | Distinguish parameter updates from the forward pass. |
| Attention / gating | Mark a participating row, display masked cells, then align weighted contributions. | State normalization axis. Masked logits and zero weights differ. |
| Pool / sample / retrieve | Collapse specific rows or follow an indexed subset through selection. | Verify ordering, exclusion, ties and aggregation. |
| Concatenate / add | Join adjacent bands or converge at a small plus junction. | Match dimensions. Reserve a circle for the operator. |
| Stop gradient / auxiliary loss | Use a secondary dashed path, concise endpoint label and explicit merge. | A detached path can still carry forward values. |
| Interface blocking | Show the intercepted trajectory and draw the actual layer beneath it. | Check polarity, species, normal direction and physical contact. |
| Ablation / gain | Aligned dot, interval or paired difference with a directly attached label. | Preserve baseline, uncertainty, unit, denominator and lower bounds. |

## Preserve useful detail when simplifying

Check what travels along each long arrow. If the reader can name the modules but cannot say what changed, put one sourced action, message, mask, state transition or before/after observation on the actual route. On a feedback loop show what failed, what was retained, and the changed next action when supported by the source. In a dialogue, pair a real instruction with its specific response and show the history passed forward. Cite extra figures or equations if combined. Distinguish a chosen example from the general mechanism.

Reduce the canvas height or shorten the route when useful content is exhausted. Preserve space around arrowheads, mathematical indices and a change of direction. Leave unrelated statistics, decorative icons, title bands and invented examples out. White space should separate competing signals.

## Compose for the eye and the page

- Establish one entry edge, a stable trunk, and a terminal mark. Keep the central change prominent. Leave a clean routing lane for returns. Label the transformation beside the shaft, away from the arrowhead. Avoid decorative waves, arrows without destinations, accidental tangencies and invisible merges.
- Create richness with real distinctions, such as a graph neighborhood becoming a set of vectors, or the same query highlighted in three matrices. Avoid oversized icons, textured backdrops, generic robots, gradient headers, equal-size cards, ornamental bullets and repeated contents without a scientific role.
- Up to two hue families plus neutrals usually suffice. Assign blue to the primary route, rust to a distinct intervention and graphite to context, or adapt to the manuscript. Mark role changes with shape, line pattern or direct text too. Keep the location of high contrast meaningful. Check light/dark and grayscale. Avoid category-by-category rainbow color and habitual violet–teal–orange combinations.
- Put labels next to a bar, point, curve or region. A compact legend is useful when many crossings or repeated encodings would clutter the plot. Limit unnecessary legends and decorative separator dots. Use the caption for prose and for defining abbreviations, sources and representative simplifications.
- Equalize margins by visible ink. Start at 7–12 pt outside, 6–12 pt between groups, 0.5–0.8 pt for leaders, 0.85–1.2 pt for signal, a smaller grid rule where needed. Keep the final smallest cell distinguishable. These are tunable starting values.
- For data inspect both axes, origins, direction, missing observations, bounds, transformations and uncertainty. Never infer error bars or compute a new fit from a screenshot without explicit scope. Mark approximate readings. A line joining points is a guide unless a fitted model was supplied.

## Typography at final size

| Role | Default at 178 mm | Meaning |
| --- | --- | --- |
| Panel letters, only when needed | 11–13 pt, bold | A cross-reference locator. Keep one baseline. |
| Optional subtitle | 9.5–11 pt, semibold | State a distinction that direct labels cannot express. |
| Labels, ticks and units | 7.5–8.8 pt, regular | Keep text live. Avoid compressed tracking. |
| Math and indices | 8.5–10 pt parent, inspect the actual run | The local warning floor is 5.8 pt including indices. Raise it for a stricter venue. |

Use Lexend for labels and Roboto Serif for headings and italic variables by default. Roboto Serif alone also works. Lexend has no supplied italic. For Chinese, use an installed typeface with full glyph coverage such as Microsoft YaHei or Noto Sans CJK SC. With a bilingual design, coordinate script x-heights, count the CJK family, and minimize decorative switches. Store overrides under `fonts`. Match the manuscript's required face if it specifies Arial, Helvetica, Times, etc. PaperDraw's strong preference for distinctive type is an author preference, not a universal publication rule.

Keep quantities italic where appropriate, chemistry and units upright. Use real minus signs, multiplication signs, superscripts and subscripts. Keep math in editable glyph runs. In native PowerPoint export a single label becomes a rich-text box. PowerPoint maps Lexend to Calibri and Roboto Serif to Cambria by default, configurable with `office_fonts`. SVG contains live text and web-font rules for supplied OFL faces. Some desktop editors ignore web fonts. Install only the needed supplied fonts if requested, or use the embedded PDF as the fidelity reference. CJK system fonts are not redistributed. Check any venue's current official rules before claiming compliance.

## Final edit and review

Review at thumbnail size, intended print width and high zoom. Compare silhouettes, overlaps, legibility and line terminations. Examine separate dark and light backgrounds for transparency. For graphics derived from data, verify the printed value, label and geometry together. For physical panels inspect reflections, rim light, contact gaps, grain shape diversity and layer order. Resolve the scientific defect first, then spacing, then polish. Record the observed defect, change and second check. Preserve the accepted design in future edits.
