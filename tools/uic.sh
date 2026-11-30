#!/usr/bin/env bash
# Manage a lightweight local copy of the UI catalogue (indexes only, media on demand).
#   uic.sh sync            clone or update the indexes (data/, ~11 MB). Prints the repo dir.
#   uic.sh fetch PATH...   download specific media files (paths as given in the data). Prints local paths.
# Env: UIC_DIR (default ~/.cache/ui-catalogue), UIC_REPO (default nehtan00/ui-catalogue)
set -euo pipefail
UIC_DIR="${UIC_DIR:-$HOME/.cache/ui-catalogue}"
UIC_REPO="${UIC_REPO:-https://github.com/nehtan00/ui-catalogue.git}"
PATTERNS="$UIC_DIR/.git/info/sparse-checkout"

sync() {
  if [ ! -d "$UIC_DIR/.git" ]; then
    mkdir -p "$(dirname "$UIC_DIR")"
    git clone --quiet --depth 1 --filter=blob:none --no-checkout "$UIC_REPO" "$UIC_DIR"
    git -C "$UIC_DIR" config core.sparseCheckout true
    printf '/*.md\n/llms.txt\n/data/\n/tools/\n' > "$PATTERNS"
    git -C "$UIC_DIR" checkout --quiet
  else
    # Older caches may predate tools/; make sure it is checked out.
    if ! grep -qxF '/tools/' "$PATTERNS" 2>/dev/null; then echo '/tools/' >> "$PATTERNS"; git -C "$UIC_DIR" read-tree -mu HEAD; fi
    # Refresh at most once a day; a failed refresh keeps the cached copy.
    stamp="$UIC_DIR/.git/FETCH_HEAD"
    if [ ! -f "$stamp" ] || [ -n "$(find "$stamp" -mmin +1440 2>/dev/null)" ]; then
      # The cache is read-only, so jump straight to the latest commit (a shallow pull can't merge).
      if git -C "$UIC_DIR" fetch --quiet --depth 1 origin main 2>/dev/null; then
        git -C "$UIC_DIR" reset --quiet --hard FETCH_HEAD
      fi
    fi
  fi
  echo "$UIC_DIR"
}

fetch() {
  [ -d "$UIC_DIR/.git" ] || sync >/dev/null
  local added=0
  for p in "$@"; do
    p="${p#/}"
    case "$p" in media/*) ;; *) echo "skip (not a media path): $p" >&2; continue;; esac
    case "$p" in *.mp4|*.webm) echo "skip video (use the poster): $p" >&2; continue;; esac
    if ! grep -qxF "/$p" "$PATTERNS"; then echo "/$p" >> "$PATTERNS"; added=1; fi
  done
  # Re-apply the sparse patterns; git downloads only the newly listed files.
  [ "$added" = 1 ] && git -C "$UIC_DIR" read-tree -mu HEAD
  for p in "$@"; do p="${p#/}"; if [ -f "$UIC_DIR/$p" ]; then echo "$UIC_DIR/$p"; fi; done
}

cmd="${1:-sync}"; shift || true
case "$cmd" in
  sync) sync ;;
  fetch) fetch "$@" ;;
  *) echo "usage: uic.sh sync | fetch PATH..." >&2; exit 2 ;;
esac
