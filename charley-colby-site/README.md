# Charley Colby — Portfolio site

Static site for GitHub Pages. No build step needed to host it.

## Editing
- Project text, order, photos and status all live in the `PROJECTS` list at the top of `build.py`.
- After editing, run `python3 build.py` to regenerate every page.
- Add photos to `images/` as `<name>.jpg` (large, ~1800px) and `<name>-sm.jpg` (~900px), then list them in that project's `photos`.
- Featured projects on the home page: `FEATURED` in `build.py`.

## Notes
- `resume.pdf` in the repo root is linked from the Contact page.
- Projects marked `quiet=True` (early-stage builds) show last on the Work page in a smaller, muted tile.
- `build.py` runs on Python 3.8 or newer.
