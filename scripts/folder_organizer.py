#!/usr/bin/env python3
"""Preview, apply, and restore conservative top-level folder organization."""

from __future__ import annotations

import argparse
import json
import shutil
from datetime import datetime, timezone
from pathlib import Path

CATEGORIES = {
    "Documents": {".pdf", ".doc", ".docx", ".odt", ".rtf", ".txt", ".md", ".ppt", ".pptx", ".xls", ".xlsx"},
    "Images": {".jpg", ".jpeg", ".png", ".gif", ".webp", ".svg", ".heic", ".tif", ".tiff"},
    "Video": {".mp4", ".mov", ".mkv", ".avi", ".webm", ".m4v"},
    "Audio": {".mp3", ".wav", ".m4a", ".flac", ".aac", ".ogg"},
    "Archives": {".zip", ".7z", ".rar", ".tar", ".gz", ".bz2", ".xz"},
    "Data": {".csv", ".tsv", ".json", ".jsonl", ".xml", ".parquet", ".db", ".sqlite"},
    "Code": {".py", ".js", ".ts", ".tsx", ".jsx", ".java", ".c", ".cpp", ".h", ".go", ".rs", ".sh", ".sql", ".ipynb"},
    "Installers": {".deb", ".rpm", ".dmg", ".pkg", ".msi", ".exe", ".appimage"},
}


def category_for(path: Path) -> str:
    for category, extensions in CATEGORIES.items():
        if path.suffix.lower() in extensions:
            return category
    return "Other"


def validate_target(raw: str) -> Path:
    target = Path(raw).expanduser().resolve()
    if not target.exists() or not target.is_dir():
        raise SystemExit(f"Target is not an existing directory: {target}")
    if target == Path("/"):
        raise SystemExit("Refusing filesystem root as target")
    return target


def available_destination(directory: Path, name: str) -> Path:
    candidate = directory / name
    if not candidate.exists():
        return candidate
    original = Path(name)
    index = 2
    while True:
        candidate = directory / f"{original.stem} ({index}){original.suffix}"
        if not candidate.exists():
            return candidate
        index += 1


def build_plan(target: Path) -> tuple[list[dict], list[dict]]:
    moves, skipped = [], []
    for item in sorted(target.iterdir(), key=lambda p: p.name.casefold()):
        if item.name == ".folder-organizer":
            skipped.append({"path": str(item), "reason": "control-directory"})
        elif item.name.startswith("."):
            skipped.append({"path": str(item), "reason": "hidden"})
        elif item.is_symlink():
            skipped.append({"path": str(item), "reason": "symlink"})
        elif not item.is_file():
            skipped.append({"path": str(item), "reason": "not-a-file"})
        else:
            category = category_for(item)
            destination = available_destination(target / category, item.name)
            moves.append({"source": str(item), "destination": str(destination), "category": category})
    return moves, skipped


def output(mode: str, target: Path, moves: list[dict], skipped: list[dict], manifest: Path | None = None) -> None:
    counts: dict[str, int] = {}
    for move in moves:
        counts[move["category"]] = counts.get(move["category"], 0) + 1
    print(json.dumps({"mode": mode, "target": str(target), "moveCount": len(moves),
                      "skippedCount": len(skipped), "categories": counts, "moves": moves,
                      "skipped": skipped, "manifest": str(manifest) if manifest else None},
                     ensure_ascii=False, indent=2))


def plan_or_apply(command: str, raw_target: str) -> None:
    target = validate_target(raw_target)
    moves, skipped = build_plan(target)
    if command == "plan":
        output("plan", target, moves, skipped)
        return
    completed = []
    for move in moves:
        source, destination = Path(move["source"]), Path(move["destination"])
        destination.parent.mkdir(exist_ok=True)
        shutil.move(str(source), str(destination))
        completed.append(move)
    control = target / ".folder-organizer" / "manifests"
    control.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    manifest = control / f"organize-{stamp}.json"
    manifest.write_text(json.dumps({"version": 1, "createdAt": datetime.now(timezone.utc).isoformat(),
                                    "target": str(target), "moves": completed, "skipped": skipped},
                                   ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    output("apply", target, completed, skipped, manifest)


def restore(raw_manifest: str) -> None:
    manifest = Path(raw_manifest).expanduser().resolve()
    data = json.loads(manifest.read_text(encoding="utf-8"))
    restored, conflicts, missing = [], [], []
    for move in reversed(data.get("moves", [])):
        source, destination = Path(move["source"]), Path(move["destination"])
        if not destination.exists():
            missing.append(str(destination))
        elif source.exists():
            conflicts.append({"source": str(source), "current": str(destination)})
        else:
            source.parent.mkdir(parents=True, exist_ok=True)
            shutil.move(str(destination), str(source))
            restored.append({"from": str(destination), "to": str(source)})
    print(json.dumps({"mode": "restore", "manifest": str(manifest), "restored": restored,
                      "conflicts": conflicts, "missing": missing}, ensure_ascii=False, indent=2))
    if conflicts:
        raise SystemExit(2)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    for name in ("plan", "apply"):
        child = sub.add_parser(name)
        child.add_argument("target")
    restore_parser = sub.add_parser("restore")
    restore_parser.add_argument("manifest")
    args = parser.parse_args()
    restore(args.manifest) if args.command == "restore" else plan_or_apply(args.command, args.target)


if __name__ == "__main__":
    main()
