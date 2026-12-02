#!/usr/bin/env python3
"""Build helpers for the English edition of the ebook (the Quarto project in en/).

The Portuguese site is the source of truth. The English site mirrors its tree with the
same file names:

  * .md / .qmd pages      -> hand-translated, committed under en/
  * .ipynb notebooks      -> GENERATED here: PT notebook + i18n/notebooks/<path>.json
                             (translated cell sources keyed by cell id; outputs are reused)
  * images, PDFs, ...     -> copied here from the PT tree (see SYNC_EXTENSIONS / SYNC_EXTRA)
  * data/templates with UI text (projects.yml, provedores.json, *.ejs, ...) -> translated,
                             committed under en/ (see TRANSLATED_DATA)

Generated and copied files are gitignored (see .gitignore, "English edition" block).

Usage (from anywhere; Python stdlib only):
  python3 scripts/i18n/build_en.py sync              # copy assets + generate EN notebooks
  python3 scripts/i18n/build_en.py status            # what is translated / stale / missing
  python3 scripts/i18n/build_en.py extract <nb>...   # create/refresh a translation sidecar
  python3 scripts/i18n/build_en.py check <nb>...     # validate sidecars (unknown ids, empty text)

`sync` runs automatically as the en/ project's pre-render step.

Sidecar format (i18n/notebooks/<notebook path>.json):
  {
    "source": "deep-learning/dl0_introducao_pytorch.ipynb",
    "cells": {
      "<cell id>": {"type": "markdown", "pt_sha": "<sha1 of PT source>",
                    "pt": "<PT source, for reference>", "en": "<translated source or null>"},
      "<code cell id>": {"type": "code", "pt_sha": "...", "pt": "...",
                         "subs": [["# comentário em PT", "# comment in EN"], ["'Título'", "'Title'"]]}
    }
  }
"en" replaces the whole cell source (used for markdown). "subs" applies exact substring
replacements to the PT source instead (used for code cells, so only comments/labels change
and the code itself can never drift from the PT version). "skip": true marks a cell that was
reviewed and needs no translation.

A cell whose PT source changed after translation (pt_sha mismatch, or a "subs" pair that no
longer matches) is STALE: the English build keeps the PT text for that cell until the
translation is updated (re-run `extract` to refresh "pt"/"pt_sha" while keeping existing
translations, then fix them).
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
EN = ROOT / "en"
SIDECARS = ROOT / "i18n" / "notebooks"

# Binary assets referenced by pages/notebooks, copied into en/ at the same relative path.
SYNC_EXTENSIONS = {".png", ".jpg", ".jpeg", ".gif", ".svg", ".webp", ".pdf", ".mp4"}
# Text files that are language-neutral and shared as-is.
SYNC_EXTRA = [
    "course-info/data/temas_provedores_bubble.js",
    "course-info/data/temas_provedores_bubble.css",
]
# Text files that need an English version committed under en/ (reported by `status`).
TRANSLATED_DATA = [
    "capstone_projects/projects.yml",
    "course-info/data/provedores.json",
    "course-info/data/temas_provedores_bubble.html",
    "capstone_projects/_project-card.ejs",
    "capstone_projects/_project-teaser.ejs",
]
# PT pages deliberately left out of the English site (drafts / scratch notes).
SKIP_PAGES = {"capstone_projects/ongoing-projects.md"}

NOTE_UNTRANSLATED = (
    "::: {.callout-note}\n"
    "## Translation in progress\n"
    "This lesson has not been translated into English yet, so it is shown in its original "
    "Portuguese. You can follow along with your browser's translate feature in the meantime.\n"
    ":::\n"
)
NOTE_PARTIAL = (
    "::: {.callout-note}\n"
    "## Partially translated\n"
    "Some parts of this lesson are still in Portuguese while the translation is being updated.\n"
    ":::\n"
)


# --------------------------------------------------------------------------- helpers
def repo_files() -> list[str]:
    """Tracked + untracked-but-not-ignored files (what a local Quarto render can see)."""
    out = subprocess.run(
        ["git", "ls-files", "--cached", "--others", "--exclude-standard"],
        cwd=ROOT, capture_output=True, text=True, check=True,
    ).stdout
    return [p for p in out.splitlines() if (ROOT / p).is_file()]


def is_pt_content(path: str) -> bool:
    """Files Quarto renders/serves for the PT site: skip en/, scripts, and _ or . folders."""
    parts = Path(path).parts
    if parts[0] in {"en", "scripts", "i18n"}:
        return False
    return not any(p.startswith(("_", ".")) for p in parts[:-1])


def pt_notebooks() -> list[str]:
    return sorted(p for p in repo_files()
                  if p.endswith(".ipynb") and is_pt_content(p) and not Path(p).name.startswith("_"))


def src(cell: dict) -> str:
    s = cell.get("source", "")
    return "".join(s) if isinstance(s, list) else s


def sha(text: str) -> str:
    return hashlib.sha1(text.encode("utf-8")).hexdigest()[:12]


def to_lines(text: str) -> list[str]:
    return text.splitlines(keepends=True)


def sidecar_path(nb: str) -> Path:
    return SIDECARS / (nb[:-len(".ipynb")] + ".json")


def load_sidecar(nb: str) -> dict | None:
    p = sidecar_path(nb)
    return json.loads(p.read_text("utf-8")) if p.exists() else None


def copy_if_newer(src_path: Path, dst_path: Path) -> bool:
    if dst_path.exists() and dst_path.stat().st_mtime >= src_path.stat().st_mtime \
            and dst_path.stat().st_size == src_path.stat().st_size:
        return False
    dst_path.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(src_path, dst_path)
    return True


# Code cells worth offering for translation: they contain comments or string literals with words.
_CODE_TEXT = re.compile(r"#\s*\S|[\"'][^\"'\n]*[A-Za-zÀ-ÿ]{3,}[^\"'\n]*[\"']")


def translatable(cell: dict) -> bool:
    text = src(cell).strip()
    if not text:
        return False
    if cell["cell_type"] == "markdown":
        return True
    return cell["cell_type"] == "code" and bool(_CODE_TEXT.search(text))


def translate(entry: dict | None, pt_text: str) -> tuple[str, str]:
    """Return (status, text) for one cell: status is "done", "stale" or "todo"."""
    if not entry or not (entry.get("en") or entry.get("subs") or entry.get("skip")):
        return "todo", pt_text
    if entry.get("pt_sha") != sha(pt_text):
        return "stale", pt_text
    if entry.get("skip"):          # reviewed: nothing to translate (already English / no text)
        return "done", pt_text
    if entry.get("en"):
        return "done", entry["en"]
    text = pt_text
    for old, new in entry["subs"]:
        if old not in text:
            return "stale", pt_text
        text = text.replace(old, new)
    return "done", text


# --------------------------------------------------------------------------- sync
def build_notebook(nb: str) -> tuple[int, int, int]:
    """Write en/<nb>. Returns (translated, stale, translatable) cell counts."""
    pt_path = ROOT / nb
    nbjson = json.loads(pt_path.read_text("utf-8"))
    car = load_sidecar(nb)
    cells = (car or {}).get("cells", {})
    done = stale = total = 0
    for cell in nbjson["cells"]:
        if not translatable(cell):
            continue
        total += 1
        status, text = translate(cells.get(cell.get("id")), src(cell))
        if status == "done":
            cell["source"] = to_lines(text)   # attachments keep working: same names
            done += 1
        elif status == "stale":
            stale += 1

    # Tell the reader when (part of) the lesson is still in Portuguese.
    note = NOTE_UNTRANSLATED if done == 0 else NOTE_PARTIAL if done < total else None
    if note:
        nbjson["cells"].insert(1 if _starts_with_title(nbjson) else 0,
                               {"cell_type": "markdown", "id": "i18n-note", "metadata": {},
                                "source": to_lines(note)})

    out = EN / nb
    out.parent.mkdir(parents=True, exist_ok=True)
    text = json.dumps(nbjson, ensure_ascii=False, indent=1) + "\n"
    if not out.exists() or out.read_text("utf-8") != text:
        out.write_text(text, "utf-8")
    return done, stale, total


def _starts_with_title(nbjson: dict) -> bool:
    """Keep the note below a leading YAML front-matter (raw) cell or an H1 title cell."""
    if not nbjson["cells"]:
        return False
    first = nbjson["cells"][0]
    s = src(first).lstrip()
    return first["cell_type"] == "raw" or s.startswith("---") or s.startswith("# ")


def cmd_sync(_args) -> int:
    copied = 0
    for p in repo_files():
        if not is_pt_content(p) and not p.startswith(("assets/", "images/")):
            continue
        if Path(p).suffix.lower() in SYNC_EXTENSIONS or p in SYNC_EXTRA:
            copied += copy_if_newer(ROOT / p, EN / p)
    stale_total = 0
    for nb in pt_notebooks():
        _, stale, _ = build_notebook(nb)
        if stale:
            print(f"[i18n] STALE: {stale} cell(s) in {nb} changed in PT since translation")
        stale_total += stale
    print(f"[i18n] synced assets ({copied} updated) and {len(pt_notebooks())} notebooks into en/"
          + (f"; {stale_total} stale cell(s) — run `build_en.py status`" if stale_total else ""))
    return 0


# --------------------------------------------------------------------------- extract / check
def cmd_extract(args) -> int:
    for nb in args.notebooks:
        nb = str(Path(nb).resolve().relative_to(ROOT)) if Path(nb).exists() else nb
        nbjson = json.loads((ROOT / nb).read_text("utf-8"))
        old = (load_sidecar(nb) or {}).get("cells", {})
        cells = {}
        for cell in nbjson["cells"]:
            if not translatable(cell):
                continue
            prev = old.get(cell["id"], {})
            text = src(cell)
            entry = {"type": cell["cell_type"], "pt_sha": sha(text), "pt": text,
                     "en": prev.get("en")}
            for key in ("subs", "skip"):
                if prev.get(key):
                    entry[key] = prev[key]
            if (prev.get("en") or prev.get("subs") or prev.get("skip")) and prev.get("pt_sha") != entry["pt_sha"]:
                entry["stale_from"] = prev.get("pt")   # what the existing translation was made from
            cells[cell["id"]] = entry
        out = sidecar_path(nb)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps({"source": nb, "cells": cells}, ensure_ascii=False, indent=1)
                       + "\n", "utf-8")
        print(f"[i18n] wrote {out.relative_to(ROOT)} ({len(cells)} translatable cells)")
    return 0


def cmd_check(args) -> int:
    bad = 0
    for nb in args.notebooks or [n for n in pt_notebooks() if sidecar_path(n).exists()]:
        nb = str(Path(nb).resolve().relative_to(ROOT)) if Path(nb).exists() else nb
        car = load_sidecar(nb)
        if not car:
            print(f"{nb}: no sidecar"); bad += 1; continue
        ids = {c.get("id") for c in json.loads((ROOT / nb).read_text("utf-8"))["cells"]}
        for cid, e in car["cells"].items():
            if cid not in ids:
                print(f"{nb}: unknown cell id {cid}"); bad += 1
            elif e.get("en") is not None and not e["en"].strip():
                print(f"{nb}: empty translation for {cid}"); bad += 1
            elif e.get("subs") and translate(e, e.get("pt", ""))[0] != "done":
                print(f"{nb}: {cid} has a 'subs' pair that does not match the PT source "
                      "(pairs are applied in order: an earlier pair may have changed the text)"); bad += 1
            elif e.get("stale_from"):
                print(f"{nb}: {cid} still marked stale_from (remove after updating 'en')"); bad += 1
    print("ok" if not bad else f"{bad} problem(s)")
    return 1 if bad else 0


# --------------------------------------------------------------------------- status
def cmd_status(_args) -> int:
    print("Notebooks (translated / translatable cells, stale):")
    for nb in pt_notebooks():
        car = load_sidecar(nb)
        if car is None:
            print(f"  {'—':>9}  {nb}  (no sidecar)")
            continue
        nbjson = json.loads((ROOT / nb).read_text("utf-8"))
        cells = car.get("cells", {})
        total = done = stale = 0
        for cell in nbjson["cells"]:
            if not translatable(cell):
                continue
            total += 1
            status, _ = translate(cells.get(cell["id"]), src(cell))
            done += status == "done"
            stale += status == "stale"
        pct = 100 * done // total if total else 100
        print(f"  {pct:>3}% {done:>3}/{total:<3} {nb}" + (f"  STALE: {stale}" if stale else ""))

    print("\nPages (.md/.qmd) without an English version in en/:")
    missing = [p for p in repo_files()
               if p.endswith((".md", ".qmd")) and is_pt_content(p)
               and Path(p).name != "README.md" and p not in SKIP_PAGES and not (EN / p).exists()]
    print("".join(f"  {p}\n" for p in missing) or "  none\n", end="")

    print("\nData files that need an English copy in en/:")
    for p in TRANSLATED_DATA:
        print(f"  {'ok     ' if (EN / p).exists() else 'MISSING'} {p}")
    pj, ej = ROOT / "course-info/data/provedores.json", EN / "course-info/data/provedores.json"
    if ej.exists():
        urls = lambda f: {p["url"] for c in json.loads(f.read_text("utf-8"))["categorias"]
                          for p in c["provedores"]}
        extra = sorted(urls(pj) - urls(ej))
        if extra:
            print("  provedores.json: providers missing from the English copy:")
            print("".join(f"    {u}\n" for u in extra), end="")
    py, ey = ROOT / "capstone_projects/projects.yml", EN / "capstone_projects/projects.yml"
    if ey.exists():
        titles = lambda f: set(re.findall(r'^- title:\s*"?(.*?)"?\s*$', f.read_text("utf-8"), re.M))
        if len(titles(py)) != len(titles(ey)):
            print(f"  projects.yml: {len(titles(py))} projects in PT, {len(titles(ey))} in EN")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = ap.add_subparsers(dest="cmd")
    sub.add_parser("sync")
    sub.add_parser("status")
    for name in ("extract", "check"):
        sp = sub.add_parser(name)
        sp.add_argument("notebooks", nargs="*" if name == "check" else "+")
    args = ap.parse_args()
    return {"sync": cmd_sync, "status": cmd_status, "extract": cmd_extract,
            "check": cmd_check}.get(args.cmd or "sync")(args)


if __name__ == "__main__":
    sys.exit(main())
