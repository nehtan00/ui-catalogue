# tools/

Helpers for AI agents (used by Nate's `ui-catalogue-reference` Claude skill) to search this catalogue and pull only the images they need, without cloning the ~15 GB of media.

| File | What it does |
|---|---|
| `uic.sh sync` | Sparse, blob-less clone of this repo to `~/.cache/ui-catalogue` with only `data/`, `tools/` and top-level docs (~11 MB). Refreshes at most daily. |
| `uic.sh fetch PATH...` | Downloads specific media files (stills only) into the cache and prints their local paths. |
| `search.py "query" [--platform ios] [--kind screens] [--tags "Dark mode"] --table` | Ranked search over designs and captioned app screens. `--list-tags`, `--list-categories` show exact spellings. |
| `board.py out.png IMG... --labels ...` | Tiles shortlisted images into one numbered reference board. Needs Pillow. |
| `guides/` | How to turn references into SwiftUI, web/HTML/Design mockups, and game UI. |

Bootstrap from anywhere:

```bash
D=~/.cache/ui-catalogue
[ -d $D/.git ] || { git clone -q --depth 1 --filter=blob:none --no-checkout https://github.com/nehtan00/ui-catalogue.git $D && git -C $D sparse-checkout set --no-cone '/*.md' '/llms.txt' '/data/' '/tools/' && git -C $D checkout -q; }
bash $D/tools/uic.sh sync
```
