#!/usr/bin/env python3
"""Rebuild the progress and project tables in README.md from the repo's files.

Topic status comes from the note's front matter (status, quiz). Code links come
from notebooks/<slug>.ipynb. Projects come from projects.json. No dependencies.
"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
README = ROOT / "README.md"


def front_matter(path):
    text = path.read_text(encoding="utf-8")
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n", text, re.S)
    data = {}
    if m:
        for line in m.group(1).splitlines():
            line = line.split("#", 1)[0].strip()
            if ":" in line:
                k, v = line.split(":", 1)
                data[k.strip().lower()] = v.strip()
    return data


def progress_block():
    topics = json.loads((ROOT / "topics.json").read_text(encoding="utf-8"))
    rows, done = [], 0
    for t in topics:
        note = ROOT / f"{t['slug']}.md"
        nb = ROOT / "notebooks" / f"{t['slug']}.ipynb"
        note_cell = f"[`{t['slug']}.md`]({t['slug']}.md)" if note.exists() else ""
        code_cell = f"[notebook](notebooks/{t['slug']}.ipynb)" if nb.exists() else ""
        quiz, status = "", "Not started"
        if note.exists():
            fm = front_matter(note)
            quiz = fm.get("quiz", "")
            status = "Done" if fm.get("status", "").lower() == "done" else "In progress"
        if status == "Done":
            done += 1
        rows.append(f"| {t['num']} | {t['title']} | {note_cell} | {code_cell} | {quiz} | {status} |")
    head = (
        f"**{done} of {len(topics)} topics done.**\n\n"
        "| # | Topic | Note | Code | Quiz | Status |\n"
        "| --- | --- | --- | --- | --- | --- |\n"
    )
    return head + "\n".join(rows)


def projects_block():
    projects = json.loads((ROOT / "projects.json").read_text(encoding="utf-8"))
    rows = []
    for p in projects:
        if p.get("repo"):
            name, status = f"[{p['name']}]({p['repo']})", "Live"
        else:
            name, status = p["name"], f"Planned, week {p['week']}"
        rows.append(f"| {name} | {p['shows']} | {status} |")
    return (
        "| Project | Demonstrates | Status |\n| --- | --- | --- |\n" + "\n".join(rows)
    )


def replace(text, tag, block):
    pattern = re.compile(rf"(<!-- {tag}:START -->)(.*?)(<!-- {tag}:END -->)", re.S)
    if not pattern.search(text):
        sys.exit(f"Markers for {tag} not found in README.md")
    return pattern.sub(lambda m: f"{m.group(1)}\n{block}\n{m.group(3)}", text)


def main():
    text = README.read_text(encoding="utf-8")
    new = replace(text, "PROGRESS", progress_block())
    new = replace(new, "PROJECTS", projects_block())
    if new != text:
        README.write_text(new, encoding="utf-8")
        print("README.md updated")
    else:
        print("README.md already up to date")


if __name__ == "__main__":
    main()
