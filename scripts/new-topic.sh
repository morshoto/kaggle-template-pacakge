#!/usr/bin/env bash
set -euo pipefail

exec python3 - "$@" <<'PY'
import argparse
import fcntl
import os
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory

CATEGORIES = ("data", "experiment", "feature", "model", "submission")
TOPIC_NAME = re.compile(r"([0-9]{3})-([a-z0-9]+(?:_[a-z0-9]+)*)")
INDEX_LINK = re.compile(r"\[[^\]\n]*#([1-9][0-9]*)\]\(([^\s)]+)\)")
ISSUE_LINE = re.compile(r"^GitHub issue #([1-9][0-9]*)$", re.MULTILINE)


def git(*args):
    result = subprocess.run(
        ["git", *args], check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE
    )
    return os.fsdecode(result.stdout)


def topics(worktree):
    notebooks = worktree / "nb"
    index = notebooks / "README.md"
    indexed_issues = {}
    if index.is_file():
        for issue, link in INDEX_LINK.findall(index.read_text(encoding="utf-8")):
            parts = Path(link).parts
            if len(parts) >= 2 and parts[0] in CATEGORIES:
                indexed_issues.setdefault(Path(*parts[:2]), set()).add(issue)

    for category in CATEGORIES:
        for topic in sorted((notebooks / category).glob("*")):
            match = TOPIC_NAME.fullmatch(topic.name)
            if not match or not topic.is_dir():
                continue
            issues = set(indexed_issues.get(topic.relative_to(notebooks), ()))
            readme = topic / "README.md"
            if readme.is_file():
                issues.update(ISSUE_LINE.findall(readme.read_text(encoding="utf-8")))
            yield topic, int(match[1]), match[2], issues


def new_topic(root, issue, category, slug):
    entries = git("worktree", "list", "--porcelain", "-z").split("\0")
    worktrees = [
        Path(entry.removeprefix("worktree ")).resolve()
        for entry in entries if entry.startswith("worktree ")
    ]
    registered = [record for worktree in worktrees for record in topics(worktree)]
    issue_topics = [(topic, name) for topic, _, name, issues in registered if issue in issues]
    if category == "submission":
        matches = [topic for topic, name in issue_topics if topic.parent.name == category and name == slug]
    else:
        matches = [topic for topic, _ in issue_topics if topic.parent.name != "submission"]
    local = [topic for topic in matches if topic.parent.parent == root / "nb"]
    if len(local) == 1:
        return local[0]
    if matches:
        paths = ", ".join(str(topic) for topic in matches)
        label = f"submission {slug}" if category == "submission" else "topic"
        raise ValueError(f"Issue #{issue} already has a {label} at {paths}")

    siblings = [record for record in registered if record[0].parent.name == category]
    for existing, _, existing_slug, _ in siblings:
        if existing_slug == slug:
            raise ValueError(f"Choose a distinct name. {slug} is already used at {existing}")
    number = max((number for _, number, _, _ in siblings), default=0) + 1
    if number > 999:
        raise ValueError(f"All three-digit topic numbers in {category} have been used")

    folder = root / "nb" / category / f"{number:03d}-{slug}"
    folder.parent.mkdir(parents=True, exist_ok=True)
    title = slug.replace("_", " ").capitalize()
    with TemporaryDirectory(prefix=".new-topic-", dir=folder.parent) as scratch:
        draft = Path(scratch) / folder.name
        draft.mkdir()
        (draft / "README.md").write_text(
            f"# {title}\n\nGitHub issue #{issue}\n\n"
            "## Question\n\n## Control and comparison\n\n"
            "## Run\n\n## Result and decision\n",
            encoding="utf-8",
        )
        if folder.exists():
            raise FileExistsError(folder)
        draft.rename(folder)
    return folder


parser = argparse.ArgumentParser(
    prog="new-topic.sh", description="Create or locate an issue topic or a candidate-specific submission folder."
)
parser.add_argument("issue", help="GitHub issue number")
parser.add_argument("category", choices=CATEGORIES)
parser.add_argument("slug", help="short lowercase name with underscores")
args = parser.parse_args()
if not re.fullmatch(r"[1-9][0-9]*", args.issue):
    parser.error("issue must be a positive GitHub issue number")
if not re.fullmatch(r"[a-z0-9]+(?:_[a-z0-9]+)*", args.slug):
    parser.error("slug must use lowercase letters, digits, and single underscores")

try:
    root = Path(git("rev-parse", "--show-toplevel").rstrip("\n")).resolve()
    if not (root / "nb" / "README.md").is_file():
        raise ValueError("Run from a repository worktree containing nb/README.md")
    common_dir = Path(git("rev-parse", "--path-format=absolute", "--git-common-dir").rstrip("\n"))
    with (common_dir / "notebook-topic.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        print(new_topic(root, args.issue, args.category, args.slug).relative_to(root))
except subprocess.CalledProcessError as exc:
    sys.exit(f"new-topic.sh: {os.fsdecode(exc.stderr).strip()}")
except (OSError, ValueError) as exc:
    sys.exit(f"new-topic.sh: {exc}")
PY
