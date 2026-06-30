# Execution Discipline

This skill borrows the strongest process ideas from `ppt-master`, adapted for native PPTX instead of SVG.

## What To Borrow

- Use a spec lock for long or multi-page jobs.
- Choose a style anchor page before batch reconstruction.
- Generate pages sequentially when visual consistency matters.
- Re-read the spec lock before each page to avoid drift.
- Run a quality gate before delivery.
- Keep decisions explicit: icon retention, report generation, raster exceptions, typography scale.

## What Not To Borrow

- Do not use the SVG generation pipeline.
- Do not export SVG to PPTX as the primary path.
- Do not rely on PowerPoint SVG conversion for text.
- Do not hand-copy `ppt-master`'s SVG live-preview assumptions into native PPTX work.

## Spec Lock

For multi-page or style-sensitive jobs, write or maintain a compact `pptx_spec_lock.md` or equivalent structured note with:

- Slide size and aspect ratio.
- Palette.
- Typography scale.
- Icon retention choice.
- Icon style.
- Grid/margins.
- Card radius and line weights.
- Raster exceptions.
- Per-page rhythm: `anchor`, `dense`, or `breathing`.

Before reconstructing each page, re-read the lock and apply only values from it or from the current page source.

## Token-Saving Workflow

To reduce token waste:

1. Do one preflight source read.
2. Lock global decisions once.
3. Reuse the same icon library and typography scale.
4. For each page, summarize only page-specific differences.
5. Avoid re-explaining global rules after they are locked.
6. Validate with scripts instead of asking the model to recount XML/package facts manually.

## Page Rhythm

Use page rhythm to prevent every page becoming the same card grid:

- `anchor`: a page that defines style and spacing.
- `dense`: information-heavy page; tighter spacing, fewer decorative icons.
- `breathing`: fewer objects; more whitespace and clearer hierarchy.

## Quality Gate

Before delivery:

- Validate the PPTX package.
- Check slide count.
- Check embedded SVG count is 0.
- Check native text boxes exist.
- Check explicit font sizes against the allowed scale.
- Review at least a preview or structured page summary for visual fidelity.
