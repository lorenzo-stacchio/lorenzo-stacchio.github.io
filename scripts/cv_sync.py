"""Detect what changed in the CV since the site was last aligned with it.

    pip install "bibtexparser<2"        (pandoc must be on PATH)
    python scripts/cv_sync.py check     what changed, and papers missing from the .bib files
    python scripts/cv_sync.py private public    look for personal data in a built site
    python scripts/cv_sync.py mark      record the CV just checked as aligned

The CV path comes from --cv, else $CV_PATH, else .cv-state/cv_path.txt.

This repository is public and the CV holds personal data (tax code, home
address, phone, students' names). The text snapshots therefore stay in
.cv-state/, which is git-ignored. Never commit it, nor the CV itself.

`check` exits 0 when nothing changed, 10 when there is something to review.
"""

import argparse
import difflib
import os
import re
import subprocess
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STATE = ROOT / ".cv-state"
SYNCED = STATE / "synced.md"    # CV text the site is aligned with
CHECKED = STATE / "checked.md"  # CV text seen by the last `check`
BIBS = [ROOT / "content/publication" / n for n in ("journals.bib", "conferences.bib")]


def cv_path(arg):
    saved = STATE / "cv_path.txt"
    value = arg or os.environ.get("CV_PATH") or (
        saved.read_text(encoding="utf-8").strip() if saved.exists() else "")
    if not value or not Path(value).is_file():
        sys.exit(f"CV not found: {value or '(no path given)'}")
    return Path(value)


def cv_text(path):
    # Read through a pipe: pandoc would fail on a file that Word holds open.
    run = subprocess.run(["pandoc", "-f", "docx", "-t", "plain", "--wrap=none"],
                         input=path.read_bytes(), capture_output=True, check=True)
    return run.stdout.decode("utf-8").replace("\r\n", "\n")


def norm(text):
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]", "", text.lower())


def check(args):
    text = cv_text(cv_path(args.cv))
    STATE.mkdir(exist_ok=True)
    CHECKED.write_text(text, encoding="utf-8", newline="\n")

    import bibtexparser
    titles = []
    for bib in BIBS:
        parser = bibtexparser.bparser.BibTexParser(common_strings=True)
        parser.customization = bibtexparser.customization.convert_to_unicode
        with open(bib, encoding="utf-8") as handle:
            titles += [norm(e["title"]) for e in bibtexparser.load(handle, parser).entries]

    # Publication lines carry a code such as [J26g] or [C24a] before the authors.
    cited = re.findall(r"^\s*\d+\.\s+(\[[JC]\d\d\w\].*)$", text, re.M)
    if not cited:
        sys.exit("No [Jxx]/[Cxx] publication lines found: has the CV layout changed?")
    missing = [c for c in cited if not any(t in norm(c) for t in titles)]
    print(f"Publications: {len(cited)} lines in the CV, {len(missing)} not in the .bib files")
    for line in missing:
        print("  MISSING", line)

    if SYNCED.exists():
        old = SYNCED.read_text(encoding="utf-8").splitlines()
        diff = [d for d in difflib.unified_diff(old, text.splitlines(), "synced", "current",
                                                lineterm="", n=0) if d[1:].strip()]
        print("CV text: " + ("changed since the last alignment" if diff else "unchanged"))
        print("\n".join(diff))
    else:
        diff = True
        print("CV text: no previous alignment recorded, review the whole CV")
    sys.exit(10 if missing or diff else 0)


def private(args):
    text = cv_text(cv_path(args.cv))
    fiscal = set(re.findall(r"\b[A-Z]{6}\d\d[A-Z]\d\d[A-Z]\d{3}[A-Z]\b", text))
    phones = {re.sub(r"\D", "", p)[-10:] for p in re.findall(r"\(\+39\)[\d ]+", text)}
    pec = set(re.findall(r"[\w.]+@pec\.\w+", text))
    streets = {m.strip() for m in re.findall(r"Residenza\s+([^,\d]+)", text, re.I)}
    if not (fiscal and phones and pec and streets):
        sys.exit("Could not read the personal data to look for: has the CV layout changed?")
    secrets = {norm(s) for s in fiscal | phones | pec | streets}

    bad, seen = [], 0
    for path in Path(args.site).rglob("*"):
        if path.suffix.lower() == ".pdf":
            run = subprocess.run(["pdftotext", str(path), "-"], capture_output=True, check=True)
            body = run.stdout.decode("utf-8", "ignore")
        elif path.suffix.lower() in {".html", ".json", ".xml", ".txt", ".bib", ".md"}:
            body = path.read_text(encoding="utf-8", errors="ignore")
        else:
            continue
        seen += 1
        if any(s in norm(body) for s in secrets):
            bad.append(path)
    if not seen:
        sys.exit(f"Nothing to check in {args.site}")
    print(f"Personal data: {seen} files checked, {len(bad)} with a match")
    for path in bad:
        print("  ", path)
    sys.exit(1 if bad else 0)


def mark(args):
    if not CHECKED.exists():
        sys.exit("Run `check` first")
    # The text reviewed, not the CV as it is now: it may have been edited since.
    CHECKED.replace(SYNCED)
    print("Recorded: the site is aligned with the CV last checked")


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("command", choices=["check", "private", "mark"])
    ap.add_argument("site", nargs="?", default="public")
    ap.add_argument("--cv")
    args = ap.parse_args()
    {"check": check, "private": private, "mark": mark}[args.command](args)
