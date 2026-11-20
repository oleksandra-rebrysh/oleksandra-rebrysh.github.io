#!/usr/bin/env python3
"""Sanity-check a translation file against the English master.

    python3 check.py uk es it de fr sv
"""
import sys, re
from build import _module, _TAG, _ALT, load

en = load("en")

def nodes():
    s = []
    for html in en["pages"].values():
        for chunk in _TAG.split(html):
            if chunk.startswith("<") and chunk.endswith(">"):
                for m in _ALT.finditer(chunk):
                    s.append(m.group(2))
                continue
            t = " ".join(chunk.split())
            if t and re.search(r"[A-Za-z]{2}", t):
                s.append(t)
    return s

ALL = nodes()
SET = set(ALL)

for code in sys.argv[1:]:
    mod = _module(code)
    T = mod.TRANS
    bad = [k for k in T if k not in SET]
    todo = [s for s in dict.fromkeys(ALL) if s not in T]
    print(f"--- {code}: {len(T)} keys, {len(bad)} unmatched, {len(todo)} left in English")
    for k in bad:
        print("   UNMATCHED KEY:", repr(k))
    for t in todo:
        print("   english:", repr(t))
