#!/usr/bin/env python3
"""
Build the multi-language static site.

    python3 build.py

Reads  templates/page.html  +  content/<lang>.py
Writes <lang>/*.html for every language in LANGS.

To change wording, edit the matching content/<lang>.py and run this again.
To add a language, copy content/en.py, translate it, and add the code to LANGS.
"""
import importlib.util, pathlib, re, shutil, sys

ROOT = pathlib.Path(__file__).parent
PAGES = ["about", "research", "experience", "cv", "skills", "publications", "contact"]

# code -> (endonym, needs machine-translation notice)
LANGS = {
    "en": ("English",    False),
    "uk": ("Українська", False),
    "es": ("Español",    False),
    "it": ("Italiano",   False),
    "de": ("Deutsch",    True),
    "fr": ("Français",   True),
    "sv": ("Svenska",    True),
}

def _module(code):
    spec = importlib.util.spec_from_file_location(f"content_{code}", ROOT / "content" / f"{code}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


_TAG = re.compile(r"(<[^>]+>)")
_ALT = re.compile(r'(alt=")([^"]*)(")')


def translate_html(html, trans):
    """Replace every visible text node whose normalised text is a key of `trans`.

    The HTML structure, links, classes and image URLs are never touched, so a
    translation can only ever change wording — it cannot break the page.
    """
    out = []
    for chunk in _TAG.split(html):
        if chunk.startswith("<") and chunk.endswith(">"):
            out.append(_ALT.sub(
                lambda m: m.group(1) + trans.get(m.group(2), m.group(2)) + m.group(3), chunk))
            continue
        norm = " ".join(chunk.split())
        if norm and norm in trans:
            lead = chunk[:len(chunk) - len(chunk.lstrip())]
            tail = chunk[len(chunk.rstrip()):]
            out.append(lead + trans[norm] + tail)
        else:
            out.append(chunk)
    return "".join(out)


def load(code):
    mod = _module(code)
    if hasattr(mod, "CONTENT"):
        return mod.CONTENT
    base = load("en")
    trans = mod.TRANS
    c = dict(base)
    c.update(mod.UI)
    c["pages"] = {p: translate_html(h, trans) for p, h in base["pages"].items()}
    missing = [k for k in c["nav"] if not c["nav"][k]]
    return c

def build():
    tpl = (ROOT / "templates" / "page.html").read_text(encoding="utf-8")
    built = 0
    for code, (endonym, warn) in LANGS.items():
        c = load(code)
        outdir = ROOT / code
        outdir.mkdir(exist_ok=True)

        for page in PAGES:
            nav = "\n".join(
                f'      <a class="navlink" href="{p}.html">{c["nav"][p]}</a>'
                for p in PAGES
            )
            opts = "\n".join(
                '      <option value="../{code}/{page}.html"{sel}>{name}</option>'.format(
                    code=lc, page=page, name=nm,
                    sel=" selected" if lc == code else "")
                for lc, (nm, _) in LANGS.items()
            )
            notice = ""
            if warn:
                notice = ('<div class="ai-notice"><b>{t}</b> {b}</div>'
                          .format(t=c["notice_title"], b=c["notice_body"]))

            html = (tpl
                .replace("__LANG__", code)
                .replace("__RTL__", "")
                .replace("__TITLE__", c["titles"][page])
                .replace("__DESC__", c["meta_desc"])
                .replace("__NOTICE__", notice)
                .replace("__ROLE__", c["role"])
                .replace("__NAV__", nav)
                .replace("__LANGOPTS__", opts)
                .replace("__LANGLABEL__", c["lang_label"])
                .replace("__T_DARK__", c["theme_dark"])
                .replace("__T_LIGHT__", c["theme_light"])
                .replace("__BODY__", c["pages"][page])
                .replace("__FOOT_LEFT__", c["foot_left"])
                .replace("__FOOT_RIGHT__", c["foot_right"]))
            (outdir / f"{page}.html").write_text(html, encoding="utf-8")
            built += 1

    # root redirect to English
    (ROOT / "index.html").write_text(
        '<!DOCTYPE html>\n<html lang="en">\n<head>\n<meta charset="UTF-8">\n'
        '<meta http-equiv="refresh" content="0; url=en/about.html">\n'
        '<title>Oleksandra Rebrysh</title>\n</head>\n<body>\n'
        '<p>Redirecting to <a href="en/about.html">the English site</a>. '
        'Other languages: '
        + " · ".join(f'<a href="{lc}/about.html">{nm}</a>' for lc, (nm, _) in LANGS.items())
        + "</p>\n</body>\n</html>\n", encoding="utf-8")
    print(f"built {built} pages across {len(LANGS)} languages")

if __name__ == "__main__":
    build()
