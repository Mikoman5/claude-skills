#!/usr/bin/env python3
"""Build a visual recipe card: recipe JSON in, one self-contained HTML file out.

  python3 make_card.py recipe.json [-o card.html]   build the card
  python3 make_card.py recipe.json --check          validate only
  python3 make_card.py --example                    print the example recipe JSON
  python3 make_card.py --palette                    list the named food colours

The card draws the finished dish and step pictures from the "dish" and "scene" specs, and runs
timers, a servings scaler, metric/US units, cook mode and light/dark themes in the browser. Local
images (photo, step images) are embedded, so the file works offline and can be sent as is.
Schema: references/recipe-writing-visuals.md. Standard library only.
"""
import argparse
import base64
import html
import json
import mimetypes
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
TEMPLATE = os.path.join(HERE, "..", "assets", "recipe-card.html")
DATA_RE = re.compile(r'(<script id="recipe-data" type="application/json">)(.*?)(</script>)', re.S)
TOP_VESSELS = {"plate", "bowl", "skillet", "pan", "wok", "pot", "mug", "cup", "dish", "baking-dish",
               "casserole", "square-dish", "square-pan", "brownie-pan", "sheet", "tray", "sheet-pan", "board", "board-round", "round-board", "none", "plain"}
SIDE_VESSELS = {"plate", "glass", "jar", "mug", "cup", "stand", "board", "none"}
LAYERS = {"bun-bottom", "bun-top", "patty", "lettuce", "wavy", "cheese", "layer", "sponge", "cream",
          "drip", "pancake", "liquid", "foam", "crust", "filling", "toast", "ice"}
TOPPERS = {"berry", "cherry", "leaves", "mint", "sprinkle", "dollop", "straw", "wheel", "drizzle"}
PLACES = {"all", "center", "edge", "left", "right", "top", "bottom"}
MAX_IMAGE = 4 * 1024 * 1024


def template_text():
    with open(TEMPLATE, encoding="utf-8") as f:
        return f.read()


def block(text, name):
    m = re.search(r"var %s = \{(.*?)\n\};" % name, text, re.S)
    return m.group(1) if m else ""


def known(text):
    pal = set(re.findall(r"'([a-z0-9-]+)':'#", block(text, "PAL")))
    kinds = set(re.findall(r"\bK\.(\w+) = function", text))
    icons = set(re.findall(r"^\s*(\w+):'<", block(text, "IC"), re.M))
    alias = set(k.strip("'") for k in re.findall(r"('[^']+'|\w+):'\w+'", block(text, "ALIAS")))
    return pal, kinds, icons | alias


def is_colour(c, pal):
    return isinstance(c, str) and (c.lower().strip() in pal or re.fullmatch(r"#([0-9a-fA-F]{3}|[0-9a-fA-F]{6})", c.strip()))


def embed(img, base_dir, where, warn):
    """Turn a local image path into a data URI. URLs and data URIs are left alone."""
    if not isinstance(img, dict) or not img.get("src"):
        return
    if img.get("kind") not in ("ai", "real"):
        warn.append("%s: image has no \"kind\"; set to \"ai\" so it is labelled as an AI illustration. "
                    "Use \"real\" only for a real photo." % where)
        img["kind"] = "ai"
    src = img["src"]
    if src.startswith("data:"):
        return
    if re.match(r"https?://", src):
        warn.append("%s: image is a web link, so the card needs internet to show it. Download it and "
                    "pass the file path to embed it." % where)
        return
    path = src if os.path.isabs(src) else os.path.join(base_dir, src)
    if not os.path.isfile(path):
        raise SystemExit("%s: image file not found: %s" % (where, path))
    size = os.path.getsize(path)
    if size > MAX_IMAGE:
        warn.append("%s: image is %.1f MB; resize it under 1 MB to keep the card light." % (where, size / 1e6))
    mime = mimetypes.guess_type(path)[0] or "image/jpeg"
    if not mime.startswith("image/"):
        raise SystemExit("%s: not an image: %s" % (where, path))
    with open(path, "rb") as f:
        img["src"] = "data:%s;base64,%s" % (mime, base64.b64encode(f.read()).decode("ascii"))


def check_dish(spec, where, pal, kinds, warn):
    if not isinstance(spec, dict):
        warn.append("%s: should be an object" % where)
        return
    view = spec.get("view", "top")
    if view not in ("top", "side"):
        warn.append("%s: view \"%s\" unknown; use \"top\" or \"side\"" % (where, view))
    vessel = str(spec.get("vessel", "plate")).lower()
    if vessel not in (SIDE_VESSELS if view == "side" else TOP_VESSELS):
        warn.append("%s: vessel \"%s\" unknown for a %s view; it will draw as a plate" % (where, vessel, view))
    for key in ("vessel_color", "lid_color", "foam"):
        if key in spec and not is_colour(spec[key], pal):
            warn.append("%s: %s \"%s\" is not a colour name or #hex" % (where, key, spec[key]))
    if view == "side":
        items = [("layers", spec.get("layers", []), LAYERS), ("toppers", spec.get("toppers", []), TOPPERS)]
        if not spec.get("layers") and vessel not in ("mug", "cup"):
            warn.append("%s: side view with no layers draws an empty %s" % (where, vessel))
    else:
        items = [("components", spec.get("components", []), kinds)]
        if not spec.get("components"):
            warn.append("%s: no components, so the %s will be empty" % (where, vessel))
    for label, lst, allowed in items:
        for i, c in enumerate(lst or []):
            w = "%s.%s[%d]" % (where, label, i)
            if not isinstance(c, dict):
                warn.append("%s: should be an object" % w)
                continue
            if str(c.get("kind", "")).lower() not in allowed:
                warn.append("%s: kind \"%s\" unknown (skipped). Known: %s" % (w, c.get("kind"), ", ".join(sorted(allowed))))
            for key in ("color", "accent", "edge", "swirl"):
                if key in c and not is_colour(c[key], pal):
                    warn.append("%s: %s \"%s\" is not a colour name or #hex" % (w, key, c[key]))
            if "place" in c and c["place"] not in PLACES:
                warn.append("%s: place \"%s\" unknown. Known: %s" % (w, c["place"], ", ".join(sorted(PLACES))))


def validate(r, base_dir, embed_images=True):
    pal, kinds, icons = known(template_text())
    err, warn = [], []
    if not isinstance(r, dict):
        return ["the recipe must be a JSON object"], warn
    if not str(r.get("title", "")).strip():
        err.append("title is missing")
    if not isinstance(r.get("servings"), int) or r["servings"] < 1:
        err.append("servings must be a whole number of 1 or more (used by the scaler)")
    ing = r.get("ingredients")
    if not isinstance(ing, list) or not ing:
        err.append("ingredients must be a non-empty list (of items, or of {\"group\", \"items\"})")
    else:
        groups = ing if isinstance(ing[0], dict) and "items" in ing[0] else [{"items": ing}]
        for g in groups:
            for i, it in enumerate(g.get("items") or []):
                w = "ingredient \"%s\"" % (it.get("name") if isinstance(it, dict) else i)
                if not isinstance(it, dict) or not it.get("name"):
                    err.append("%s: every ingredient needs a name" % w)
                    continue
                q = it.get("qty")
                if q is not None and not isinstance(q, (int, float, str, list)):
                    err.append("%s: qty must be a number, a [min, max] pair, or text" % w)
                if isinstance(q, list) and (len(q) != 2 or not all(isinstance(v, (int, float)) for v in q)):
                    err.append("%s: a qty range is [min, max] with two numbers" % w)
                us = it.get("us")
                if us is not None and not ((isinstance(us, list) and len(us) == 2) or (isinstance(us, dict) and "qty" in us)):
                    err.append("%s: us must be [qty, unit] or {\"qty\", \"unit\"}" % w)
                if isinstance(q, str) and it.get("scale", True) and re.match(r"^\s*\d", q):
                    warn.append("%s: qty \"%s\" is text, so the scaler can't change it; use a number" % (w, q))
    steps = r.get("steps")
    if not isinstance(steps, list) or not steps:
        err.append("steps must be a non-empty list")
        steps = []
    for i, st in enumerate(steps):
        w = "step %d" % (i + 1)
        if not isinstance(st, dict) or not str(st.get("text", "")).strip():
            err.append("%s: needs text" % w)
            continue
        if st.get("icon") and str(st["icon"]).lower() not in icons:
            warn.append("%s: icon \"%s\" unknown (a chef's hat is drawn). Known: %s" % (w, st["icon"], ", ".join(sorted(icons))))
        t = st.get("timer")
        secs = t.get("seconds") if isinstance(t, dict) else t
        if t is not None and (not isinstance(secs, int) or secs <= 0):
            err.append("%s: timer is a whole number of seconds (600 = 10 minutes)" % w)
        looks = st.get("look")
        for lk in (looks if isinstance(looks, list) else [looks] if looks else []):
            if not isinstance(lk, dict) or not is_colour(lk.get("color"), pal) or not lk.get("label"):
                warn.append("%s: look needs {\"color\": name or #hex, \"label\": what to look for}" % w)
        if st.get("scene"):
            check_dish(st["scene"], w + " scene", pal, kinds, warn)
        if embed_images:
            embed(st.get("image"), base_dir, w + " image", warn)
    if r.get("dish"):
        check_dish(r["dish"], "dish", pal, kinds, warn)
    elif not (r.get("photo") or {}).get("src"):
        warn.append("no \"dish\" spec and no photo: the hero will be an empty plate")
    if embed_images:
        embed(r.get("photo"), base_dir, "photo", warn)
    for key in ("tags", "allergens", "equipment", "safety", "notes"):
        if key in r and not isinstance(r[key], list):
            err.append("%s must be a list of strings" % key)
    return err, warn


def build(r, template):
    data = json.dumps(r, ensure_ascii=False, indent=1)
    data = data.replace("<", "\\u003c")  # nothing inside the JSON can close the script tag
    out, n = DATA_RE.subn(lambda m: m.group(1) + "\n" + data + "\n" + m.group(3), template, count=1)
    if n != 1:
        raise SystemExit("template is missing its recipe-data block: " + TEMPLATE)
    out = out.replace("<title>Recipe card</title>", "<title>%s</title>" % html.escape(str(r.get("title", "Recipe"))), 1)
    lang = re.sub(r"[^A-Za-z-]", "", str(r.get("lang", "en"))) or "en"
    return out.replace('<html lang="en"', '<html lang="%s"' % lang, 1)


def slug(s):
    s = re.sub(r"[^\w\s-]", "", str(s), flags=re.U).strip().lower()
    return re.sub(r"[\s_-]+", "-", s)[:60] or "recipe"


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("recipe", nargs="?", help="recipe JSON file, or - for stdin")
    p.add_argument("-o", "--out", help="output HTML (default: <title>.html next to the JSON)")
    p.add_argument("--check", action="store_true", help="validate only")
    p.add_argument("--example", action="store_true", help="print the example recipe JSON")
    p.add_argument("--palette", action="store_true", help="list named food colours")
    a = p.parse_args()
    tpl = template_text()
    if a.example:
        print(DATA_RE.search(tpl).group(2).strip())
        return
    if a.palette:
        for name, hexv in re.findall(r"'([a-z0-9-]+)':'(#[0-9A-Fa-f]{6})'", block(tpl, "PAL")):
            print("%-18s %s" % (name, hexv))
        return
    if not a.recipe:
        p.error("give a recipe JSON file (or --example to see one)")
    try:
        if a.recipe == "-":
            r, base_dir = json.load(sys.stdin), os.getcwd()
        else:
            with open(a.recipe, encoding="utf-8-sig") as f:
                r = json.load(f)
            base_dir = os.path.dirname(os.path.abspath(a.recipe))
    except (OSError, ValueError) as e:
        raise SystemExit("Can't read the recipe: %s" % e)
    err, warn = validate(r, base_dir, embed_images=not a.check)
    for w in warn:
        print("warning: " + w)
    if err:
        for e in err:
            print("error: " + e)
        sys.exit(1)
    if a.check:
        print("OK: %s (%d steps)" % (r["title"], len(r["steps"])))
        return
    out = a.out or os.path.join(base_dir, slug(r["title"]) + ".html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(build(r, tpl))
    print("Card written: %s (%d KB)" % (os.path.abspath(out), os.path.getsize(out) // 1024))


if __name__ == "__main__":
    main()
