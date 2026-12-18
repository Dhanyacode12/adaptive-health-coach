# Prototype review feedback

Developer review comments on each prototype / pre-MVP version, one folder per version. Building the next version starts here: every comment gets a decision before the new version is built (see the [prototype review loop](../../docs/project-management/working-agreement.md#prototype-review-loop)).

| Version | Prototype | Feedback | Decisions |
|---|---|---|---|
| pre-MVP v1 | [pcos-coach-prototype.html](../pcos-coach-prototype.html) · [claude.ai link](https://claude.ai/artifact/TxFh6vGeknfKNMRgCQH7CG#play-Main) | [pre-mvp-v1/](pre-mvp-v1/) | [decisions.md](pre-mvp-v1/decisions.md) |
| pre-MVP v2 | [pcos-coach-prototype-v2.html](../pcos-coach-prototype-v2.html) | [pre-mvp-v2/](pre-mvp-v2/) | [decisions.md](pre-mvp-v2/decisions.md) |
| pre-MVP v3 | [app/web/](../../app/web/) on the real backend: run `scripts/dev.sh`, open http://127.0.0.1:8000 ([how to run](../../app/README.md)) | [pre-mvp-v3/](pre-mvp-v3/) | [decisions.md](pre-mvp-v3/decisions.md) |
| Purple concept (design proposal, based on v2) | [pcos-coach-prototype-purple.html](../pcos-coach-prototype-purple.html) | [pre-mvp-v2-purple/](pre-mvp-v2-purple/) | [README.md](pre-mvp-v2-purple/README.md#decisions-for-the-team) |

## How to review: offline copy (Review mode)
1. Download the latest version from the table above (now [pcos-coach-prototype-v2.html](../pcos-coach-prototype-v2.html)) and open it in a browser.
2. Press **Review** (bottom right) or `Shift+R`.
   - **Click** any button, text, card or input to comment on it. The app does not react to the click.
   - **Alt/Option+click** works the app as normal (switch screens, open a meal) while review mode stays on.
3. Pick a type: **Rename** (with "rename to…"), **Remove**, **Change**, **Bug** or **Idea**. Write what should change and why, then add your name and save. A numbered pin marks the element.
4. **Comments** opens the list: filter by screen or status, edit, delete, set the status.
5. When you are done, press **Export JSON** and commit the file to this version's folder as `review-<name>-<YYYY-MM-DD>.json`.

Comments are stored in your browser (localStorage, per version) until you export them. **Import JSON** merges a teammate's file into your list (duplicates are skipped). **Copy Markdown** gives a table to paste into an issue or the chat.

## How to review: claude.ai link
The hosted canvas can't run the Review mode script. Use its built-in comments instead: open the link, select an element and comment. Then ask Claude to "pull the artifact comments for pre-MVP v1". It saves them as `pre-mvp-v1/artifact-comments.json` in the same format.

## Comment format
```json
{ "id": "c-…", "version": "pre-mvp-v1", "screen": "Cycle", "element": "Button “Cycle”",
  "label": "Cycle", "tag": "button", "selector": "div:nth-of-type(1)>…",
  "type": "Rename", "text": "Users call it period tracker", "renameTo": "Period",
  "author": "Tim", "created": "2026-12-15T10:00:00.000Z", "status": "open" }
```

## Carrying Review mode into the next version
Copy the block between `<!-- REVIEW LAYER: BEGIN -->` and `<!-- REVIEW LAYER: END -->` into the new prototype before `</body>`, and set `<body data-proto-version="pre-mvp-v2">`. The block does not depend on app code. It needs a `#app` root and a `<nav>` whose current tab has `aria-current="page"` (used to name the screen).
