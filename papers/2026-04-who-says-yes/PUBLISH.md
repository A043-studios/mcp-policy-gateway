# Who Says Yes (2026-04) — publish checklist

Everything here is **prepared, not executed**. Nothing has been pushed. The paper is **not
disclosure-gated** (it studies our own gateway, not third-party systems), so these steps can run
whenever you choose.

## State as finished

- Branch `paper-2026-04-wip`, local only, no upstream. Twelve commits.
- Paper compiles clean: `paper/main.pdf` (20 pp), `paper/supplement.pdf` (4 pp); distributables
  `Who-Says-Yes_…-DRAFT.pdf` and `…-DRAFT-with-results.pdf` (24 pp merged).
- Code: `mcpgate approve` + normaliser + queue; 52 tests pass.
- Study: `study/` — four deterministic stages + the model-judge variant; results in
  `study/results/`.
- Publish drafts ready (below).

## Publish steps (when ready)

1. **Merge / land the code.** Decide where the `paper-2026-04` reproducible commit lives (as with
   Paper 2's tag on `main`). Merge `paper-2026-04-wip` as you prefer.
2. **Tag** that commit `paper-2026-04` (annotated) and push the tag.
3. **Journal page.** Drop `blog/who-says-yes/index.md` into the website repo's
   `journal/who-says-yes/index.md` source (the static-site format, same as Paper 2's
   who-decides), add a hero image at `assets/img/who-says-yes.jpg` (+ webp variants + OG via
   `make-assets.mjs`), add the PDF at `assets/papers/Who-Says-Yes_A43-Working-Paper-2026-04.pdf`,
   run `scripts/build.mjs`, and open a PR.
4. **LinkedIn.** Post `blog/linkedin-who-says-yes.txt` (fill in the real paper URL).
5. **Roadmap.** Flip README row 4 from "In progress" to "Published, tag `paper-2026-04`."

## Drafts in this folder

- `blog/who-says-yes/index.md` — the journal post, site format, ~12 min read.
- `blog/linkedin-who-says-yes.txt` — the LinkedIn post.
