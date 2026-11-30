#!/usr/bin/env python3
"""Search the UI catalogue indexes and print ranked references.

Usage examples:
  search.py "onboarding paywall" --platform ios
  search.py "settings screen toggles" --kind screens
  search.py "pricing table" --platform web --tags "Dark mode" -n 8
  search.py "inventory grid hud" --kind designs --section "UI Elements"
  search.py --list-tags            # most used tags (exact spelling matters)
  search.py --list-categories      # sections and categories

Kinds: designs (Sites, UI Elements, Motion, Graphic, Ads, Apps & Screenshots)
       screens (real shipping app screens with captions, e.g. Duolingo, Airbnb)
       all (default; both, ranked separately)
Output: JSON lines (default) or --table. Each hit has `preview` = the still image to
fetch with `uic.sh fetch` (videos are represented by their poster frame).
"""
import argparse, json, os, re, sys

DIR = os.environ.get("UIC_DIR", os.path.expanduser("~/.cache/ui-catalogue"))
STOP = set("a an the and or of for with to in on at by ui ux screen screens page app design designs".split())
PLATFORM_TAGS = {"ios": "iOS", "web": "Web", "desktop": "Desktop", "android": "Android"}

def load(name):
    path = os.path.join(DIR, "data", name)
    if not os.path.exists(path):
        sys.exit(f"Missing {path}. Run tools/uic.sh sync first.")
    with open(path) as f:
        return [json.loads(l) for l in f if l.strip()]

def terms(q):
    words = [w for w in re.findall(r"[a-z0-9]+", q.lower()) if w not in STOP]
    # light stemming so "cards" matches "card", "onboarding" stays whole
    return [w[:-1] if len(w) > 4 and w.endswith("s") else w for w in words]

def score_text(fields, ts):
    s, matched = 0.0, set()
    for text, weight in fields:
        t = (text or "").lower()
        for w in ts:
            if re.search(r"\b" + re.escape(w), t):
                s += weight; matched.add(w)
    # reward covering more of the query, not repeating one word
    return s * (len(matched) / max(len(ts), 1)) ** 1.5 if ts else 0.0

def search_designs(a, ts):
    want_tags = {t.strip().lower() for t in a.tags.split(",") if t.strip()} if a.tags else set()
    if a.platform and a.platform.lower() in PLATFORM_TAGS:
        want_tags.add(PLATFORM_TAGS[a.platform.lower()].lower())
    out = []
    for d in load("designs.jsonl"):
        if a.section and d["section"].lower() != a.section.lower(): continue
        if a.category and (d.get("category") or "").lower() != a.category.lower(): continue
        tags_l = {t.lower() for t in d["tags"]}
        if want_tags and not want_tags <= tags_l: continue
        if a.images_only and d["type"] != "image": continue
        s = score_text([(d["title"], 3), (" ".join(d["tags"]), 2.5), (d.get("category"), 2), (d["description"], 1)], ts)
        if ts and s == 0: continue
        if d["type"] == "image": s *= 1.05  # stills show the whole layout
        m = d["media"]
        out.append({"kind": "design", "score": round(s, 2), "id": d["id"], "title": d["title"],
                    "section": d["section"], "category": d.get("category"), "type": d["type"],
                    "description": d["description"], "tags": d["tags"],
                    "preview": m.get("poster") or m["file"],
                    "credit": (d.get("creator") or {}).get("name"),
                    "source": d.get("source_url") or (d.get("creator") or {}).get("url") or d.get("pixlpin_url")})
    out.sort(key=lambda x: -x["score"])
    return out

def search_screens(a, ts):
    apps = {x["id"]: x for x in load("apps.jsonl")}
    out = []
    for sc in load("screens.jsonl"):
        app = apps.get(sc["app_id"], {})
        if a.platform:
            p = a.platform.lower()
            if p in ("ios", "android", "mobile") and app.get("platform") != "mobile": continue
            if p in ("web", "desktop") and app.get("platform") != "web": continue
        if a.app and a.app.lower() not in sc["app"].lower(): continue
        s = score_text([(sc["caption"], 2), (" ".join(app.get("screen_topics", [])), 1.5), (sc["app"], 3)], ts)
        if ts and s == 0: continue
        out.append({"kind": "screen", "score": round(s, 2), "app": sc["app"], "platform": app.get("platform"),
                    "position": sc["position"], "caption": sc["caption"], "preview": sc["file"],
                    "credit": sc["app"], "source": app.get("pixlpin_url")})
    out.sort(key=lambda x: -x["score"])
    # keep variety: at most `per_app` screens from any one app
    seen, varied = {}, []
    for h in out:
        if seen.get(h["app"], 0) < a.per_app:
            varied.append(h); seen[h["app"]] = seen.get(h["app"], 0) + 1
    return varied

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("query", nargs="?", default="")
    ap.add_argument("--kind", choices=["all", "designs", "screens"], default="all")
    ap.add_argument("--platform", help="ios | web | desktop | mobile")
    ap.add_argument("--tags", help="comma-separated exact tags that must all be present, e.g. 'Dark mode,Fintech'")
    ap.add_argument("--section"); ap.add_argument("--category")
    ap.add_argument("--app", help="limit screens to one app name, e.g. Duolingo")
    ap.add_argument("--images-only", action="store_true", help="designs that are stills, not videos")
    ap.add_argument("-n", type=int, default=6, help="hits per kind (default 6)")
    ap.add_argument("--per-app", type=int, default=2, help="max screens per app (default 2)")
    ap.add_argument("--table", action="store_true", help="compact human-readable output")
    ap.add_argument("--list-tags", action="store_true"); ap.add_argument("--list-categories", action="store_true")
    a = ap.parse_args()

    if a.list_tags:
        tags = json.load(open(os.path.join(DIR, "data", "tags.json")))
        print(", ".join(f"{k} ({v['count']})" for k, v in tags.items())); return
    if a.list_categories:
        tax = json.load(open(os.path.join(DIR, "data", "taxonomy.json")))
        for sec, v in tax.items():
            print(f"{sec} ({v['total']}): " + ", ".join(f"{c} ({n})" for c, n in v["categories"].items()))
        return

    ts = terms(a.query)
    groups = []
    if a.kind in ("all", "designs"): groups.append(search_designs(a, ts)[: a.n])
    if a.kind in ("all", "screens") and not (a.section or a.category or a.tags or a.images_only):
        groups.append(search_screens(a, ts)[: a.n])
    hits = [h for g in groups for h in g]
    if not hits:
        print("No hits. Try fewer or broader words, drop --tags, or check spelling with --list-tags.", file=sys.stderr)
        sys.exit(1)
    for i, h in enumerate(hits, 1):
        if a.table:
            name = h.get("title") or f'{h["app"]} #{h["position"]}'
            desc = h.get("description") or h.get("caption")
            print(f'{i:>2}. [{h["kind"]}] {name}  ({h["score"]})\n    {desc}\n    preview: {h["preview"]}\n    credit: {h["credit"]}  {h["source"] or ""}')
        else:
            print(json.dumps(h, ensure_ascii=False))

if __name__ == "__main__":
    main()
