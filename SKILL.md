---
name: folder-organizer
description: Audit and organize files using extension categories or Second Brain PARA (Projects, Areas, Resources, Archives), with previews, explicit rules, manifests, and restore. Use when the user says 폴더 정리하자, 폴더 정리해, 파일 정리, Downloads/Desktop 정리, or PARA로 정리; do not use for source-code refactors or system-directory cleanup.
metadata:
  version: 2.0.0
---

# Folder Organizer

Organize a precisely named folder without deleting files or silently overwriting destinations.

When the user says only “폴더 정리하자” without naming a target, inspect safe likely folders and ask one concise target question if more than one plausible folder exists. Never guess a broad target. If one folder is clearly established by the conversation, preview that folder immediately.

## Workflow

1. Resolve the exact target and inspect its top-level structure, size, file count, symlinks, and existing organization. Never infer `/`, a home directory, or a workspace root as the target.
2. Choose a strategy:
   - `extension`: mechanical grouping by file type.
   - `para`: outcome-oriented Second Brain organization. Read [references/para.md](references/para.md) before designing or changing PARA rules.
3. Run a preview first:
   - Extension: `python3 scripts/folder_organizer.py plan <target>`
   - PARA: `python3 scripts/folder_organizer.py plan <target> --strategy para --rules <rules.json>`
4. Explain proposed moves, unmatched Inbox items, and skipped files. Obtain confirmation immediately before applying when the request did not already authorize mutation.
5. Apply using the same strategy and rules used for the preview.
6. Verify the manifest, moved/skipped counts, collisions, and resulting folders.
7. Restore with `python3 scripts/folder_organizer.py restore <manifest.json>`.

## Safety Invariants

- Preview is the default behavior; mutation requires the explicit `apply` command.
- Never delete files. Moves are logged under `<target>/.folder-organizer/manifests/`.
- Never overwrite. Name collisions receive ` (2)`, ` (3)`, and so on.
- Skip symlinks, hidden entries, directories, and the `.folder-organizer` control directory.
- Work only at the selected folder's top level; do not recurse.
- Treat unknown extensions as `Other`; do not infer ownership from filenames.
- In PARA mode, unmatched files go to `0 Inbox`; never guess whether an item is a Project, Area, or Resource.
- PARA rules may target only `0 Inbox`, `1 Projects`, `2 Areas`, `3 Resources`, or `4 Archives`, including their subfolders.
- Stop if the target is missing, not a directory, or resolves to `/`.
- Report restore conflicts instead of overwriting newer files.

## Strategies

- Extension mode groups common formats into `Documents`, `Images`, `Video`, `Audio`, `Archives`, `Data`, `Code`, `Installers`, and `Other`.
- PARA mode uses ordered glob rules from `scripts/para_rules.example.json`. The first match wins; unmatched files remain actionable in `0 Inbox`.
- Archive by lifecycle, not age alone: move an item to `4 Archives` when its Project, Area, or Resource is no longer active.

## Advanced Requests

- For duplicates, compare size plus SHA-256 before proposing quarantine; never deduplicate by filename alone.
- For age- or size-based archival, state the threshold in the preview and move into a dated archive instead of deleting.
- In repositories, preserve project structure and organize only an explicitly designated import/drop directory.
