# Folder Organizer Skill

A safety-first OpenClaw/Codex skill for auditing and organizing cluttered folders while keeping every applied move reversible.

## Core capabilities

- Dry-run preview before changes
- Conservative extension-based categories
- Collision-safe moves without overwrites
- JSON manifest for every applied run
- Restore from a selected manifest
- Hidden file, symlink, directory, and control-folder safeguards

## Safety gates

- No file deletion or recursive traversal
- Refuses `/` as a target
- `apply` is required for mutation
- Restore reports conflicts instead of overwriting

## Installation

```bash
git clone https://github.com/sunjongos/folder-organizer.git \
  /root/.openclaw/workspace-codex/skills/folder-organizer
```

## Usage

```bash
# Preview
python3 scripts/folder_organizer.py plan /path/to/folder

# Apply and create a manifest
python3 scripts/folder_organizer.py apply /path/to/folder

# Restore
python3 scripts/folder_organizer.py restore /path/to/manifest.json
```

Agent workflow and authorization rules are in `SKILL.md`.

## Limitations

- Classification is extension-based and cannot infer business meaning.
- Directories and symlinks are skipped.
- Duplicate removal is not automated.
- Restore requires the manifest and unchanged destination files.

## Version

1.0.0
