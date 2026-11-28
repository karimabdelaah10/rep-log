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
