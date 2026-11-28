# Image pipeline (Rep Log exercise photos)

Kept in the repo so the tools survive workspace resets.

- `specs/redo.py`: one precise spec per exercise (camera, equipment, frames, checks, avoid, glow). `S` holds stacked specs; `M` holds 2-panel left/right specs.
- `prompt.py <module> <id> [pose]`: builds the Figma prompt (stacked panels, or one pose).
- Figma `generate_image` (gpt-image-2.5-flare, 1024x1536). Download the PNG with `curl -fL`.
- `fig_split.py <png> <id> <n> <outdir>`: splits the panels, applies one shared crop box and resizes to width 640.
- `assemble.py`: joins single-pose images into frames.
- `stage.py <frames_dir> <ids...>`: writes `img/<id>-<k>-<sha1[:8]>.jpg`, updates `PHOTOS` in index.html and git-removes the old files.
- `release.sh` (`MSG="..."`): bumps the sw.js cache version, commits and pushes. GitHub Pages then serves it.

Rules learned with Karim:
- Show the full movement (3–4 frames when needed). Shorts in every frame.
- Chest presses use an elevated front three-quarter view from the foot end, so the whole bar or both dumbbells are visible.
- Left/right moves need a centered symmetric camera. Show one side, and make the other side a mirror of it: horizontal mirror for a camera at the head or feet, vertical flip for a top-down view with the body horizontal. Re-align the mirrored frame on the mat.
- Review every frame together in order, against the spec and Karim's note, before staging.
- The app resets a review when the first frame path changes (imgReviewOf compares src[0]).

## Daily image round (scheduled task, runs every morning)
1. If `/home/claude/rep-log` is missing, clone `https://github.com/karimabdelaah10/rep-log` first. Everything needed is in `_tools/`.
2. `python3 _tools/queue.py next 10`. Karim's rejected images come first (add them from a new app export with `queue.py rejects <export.json>`), then exercises with a spec but no photo, and repeat offenders last.
3. For each id, `python3 _tools/prompt.py any <id>` gives the stacked-panel prompt. Call Figma `generate_image` (gpt-image-2.5-flare, 1024x1536, file hg3dtckZzjCHpYkoBLpzRu), then `_tools/dl.sh <id> <url>` (run inside a work dir that has a png/ folder) and `fig_split.py png/<id>.png <id> <n_frames> frames`.
4. Review all frames together against the spec's check/avoid. If they are good, run `queue.py done <id>`; if not, run `queue.py tried <id>` (two failures park the id).
   - Left/right exercises: use the centered-camera plus mirror method above.
5. `stage.py frames <ids…>`, then `MSG="Daily images <date>: …" release.sh` (this also commits state.json).
6. About 10 Figma calls per round. Stop early if Figma refuses for credits.
7. Report to Karim in Arabic: the version plus the accepted exercise names only.
