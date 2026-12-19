"""MkDocs hook: build the weekly part of the sidebar from the repo itself.

mkdocs.yml only lists the top entries (Overview, Cheat sheet, ...). This hook
appends one section per "### Phase N: ..." heading in README.md, with one
entry per week linked under it.

Each week has a guide folder, weeks/week-NN/ (for every reader), and may have
a journal folder, journal/week-NN/ (the author's own notes). A week lists,
when the files exist:

- Study guide: the file the README links to
- Exercises: week-NN-exercises.md
- every other guide page, titled by its first "# " heading
- Author's journal: a nested group with
  - My journal: week-NN-journal.md
  - Reading notes: a nested group of the chapter notes, week-NN-chNN-*.md in
    chapter order and then week-NN-awk.md, titled by their first "# " heading
    without the "Week N notes - " prefix
  - Exercises: a nested group of the exercise write-ups, week-NN-exN-*.md in
    exercise order, titled the same way; an exercise split over several pages,
    week-NN-exN-a-*.md, week-NN-exN-b-*.md, ..., lists its index page,
    week-NN-exN-*.md without a letter, first and then the parts in letter order
  - every other journal page, titled by its first "# " heading

So adding a page to a week or journal folder, or a week to the README, needs
no change to mkdocs.yml.
"""

import re
from pathlib import Path

PHASE = re.compile(r"^### (Phase \d+: .+?)\s*$")
WEEK = re.compile(r"^- \[(Week \d+ - [^\]]+)\]\((weeks/week-(\d+)/[^)]+\.md)\)")
READING = re.compile(r"^week-\d+-(ch\d+-.+|awk)\.md$")
EXERCISE = re.compile(r"^week-\d+-ex(\d+)-(?:([a-z])-)?.+\.md$")
NOTES_PREFIX = re.compile(r"^Week \d+ notes - ")


def _title(path):
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return path.stem


def _journal_pages(folder, rel, nn):
    """My journal, the Reading notes and Exercises groups and the other pages of a journal folder."""
    pages = []
    notes = f"week-{nn}-journal.md"
    if (folder / notes).is_file():
        pages.append({"My journal": f"{rel}/{notes}"})
    # Chapters first (ch06 before ch19, as the names sort), then awk.
    reading = sorted(
        (f for f in folder.glob("*.md") if READING.match(f.name)),
        key=lambda f: (f.name.endswith("-awk.md"), f.name),
    )
    if reading:
        pages.append({"Reading notes": [
            {NOTES_PREFIX.sub("", _title(f)): f"{rel}/{f.name}"} for f in reading
        ]})
    # By exercise number (ex2 before ex10), then the index page before its
    # lettered parts (ex2-text-tools before ex2-a-..., ex2-b-...).
    def exercise_key(f):
        m = EXERCISE.match(f.name)
        return (int(m[1]), m[2] or "", f.name)

    exercises = sorted(
        (f for f in folder.glob("*.md") if EXERCISE.match(f.name)),
        key=exercise_key,
    )
    if exercises:
        pages.append({"Exercises": [
            {NOTES_PREFIX.sub("", _title(f)): f"{rel}/{f.name}"} for f in exercises
        ]})
    known = {notes} | {f.name for f in reading} | {f.name for f in exercises}
    for extra in sorted(folder.glob("*.md")):
        if extra.name not in known:
            pages.append({_title(extra): f"{rel}/{extra.name}"})
    return pages


def build_weeks_nav(root):
    root = Path(root)
    nav = []
    phase = None
    for line in (root / "README.md").read_text(encoding="utf-8").splitlines():
        m = PHASE.match(line)
        if m:
            phase = []
            nav.append({m[1]: phase})
            continue
        m = WEEK.match(line)
        if not m or phase is None:
            continue
        title, guide, nn = m.groups()
        folder = root / "weeks" / f"week-{nn}"
        rel = f"weeks/week-{nn}"
        exercises = f"week-{nn}-exercises.md"
        pages = [{"Study guide": guide}]
        if (folder / exercises).is_file():
            pages.append({"Exercises": f"{rel}/{exercises}"})
        skip = {Path(guide).name, exercises}
        for extra in sorted(folder.glob("*.md")):
            if extra.name not in skip:
                pages.append({_title(extra): f"{rel}/{extra.name}"})
        journal = root / "journal" / f"week-{nn}"
        if journal.is_dir():
            journal_pages = _journal_pages(journal, f"journal/week-{nn}", nn)
            if journal_pages:
                pages.append({"Author's journal": journal_pages})
        phase.append({title: pages})
    return nav


def on_config(config):
    root = Path(config["config_file_path"]).parent
    config["nav"] = list(config["nav"] or []) + build_weeks_nav(root)
    return config
