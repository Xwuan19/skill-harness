#!/usr/bin/env python3
"""Preview or install the curated skills into a project's local harness folders."""
import argparse
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SKILLS = ROOT / "skills"
DESTINATIONS = {"opencode": (".opencode", "skills"), "antigravity": (".agents", "skills")}


def plan(project, harness, selected=None):
    project = Path(project).expanduser().resolve(strict=True)
    if not project.is_dir():
        raise ValueError("Project must be an existing directory")
    if project == ROOT or ROOT in project.parents:
        raise ValueError("Project must not be the skill repository or a directory inside it")
    available = {p.name: p for p in SKILLS.iterdir() if p.is_dir() and not p.is_symlink() and (p / "SKILL.md").is_file()}
    names = sorted(available) if selected is None else selected
    if not names or len(set(names)) != len(names):
        raise ValueError("Select at least one skill, without duplicates")
    unknown = set(names) - set(available)
    if unknown:
        raise ValueError("Unknown skills: " + ", ".join(sorted(unknown)))
    targets = list(DESTINATIONS) if harness == "both" else [harness]
    result = []
    for target in targets:
        parent = project
        for part in DESTINATIONS[target]:
            parent = parent / part
            if parent.is_symlink():
                raise ValueError(f"Refusing symlink in destination: {parent}")
            if parent.exists() and not parent.is_dir():
                raise ValueError(f"Destination parent is not a directory: {parent}")
        for name in names:
            source = available[name]
            # Do not copy links, including links to files outside the source tree.
            if any(item.is_symlink() for item in source.rglob("*")):
                raise ValueError(f"Refusing symlink in skill source: {source}")
            result.append((source, parent / name))
    return result


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", required=True, help="Existing project root")
    parser.add_argument("--harness", required=True, choices=["opencode", "antigravity", "both"])
    parser.add_argument("--skills", help="Comma-separated skill names; default: all")
    parser.add_argument("--apply", action="store_true", help="Write files after reviewing the preview")
    args = parser.parse_args(argv)
    try:
        selected = [x.strip() for x in args.skills.split(",")] if args.skills is not None else None
        items = plan(args.project, args.harness, selected)
        conflicts = [dst for _, dst in items if dst.exists() or dst.is_symlink()]
        print("Mode:", "INSTALL" if args.apply else "PREVIEW (no files written)")
        for src, dst in items:
            print(f"  {src.name} -> {dst}" + (" [CONFLICT]" if dst in conflicts else ""))
        if conflicts:
            print("Conflict: no files written; review existing skills manually.", file=sys.stderr)
            return 1
        if args.apply:
            created = []
            try:
                for src, dst in items:
                    dst.parent.mkdir(parents=True, exist_ok=True)
                    # mkdir ensures an existing destination is never merged or overwritten.
                    dst.mkdir()
                    created.append(dst)
                    for item in src.iterdir():
                        if item.is_dir():
                            shutil.copytree(item, dst / item.name)
                        else:
                            shutil.copy2(item, dst / item.name)
            except (OSError, shutil.Error):
                for dst in reversed(created):
                    shutil.rmtree(dst)
                raise
            print("Installed. Start a new session and verify discovery in the app.")
        return 0
    except (OSError, ValueError, shutil.Error) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
