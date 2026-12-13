---
name: folder-organizer
description: Audit and organize files in a user-selected folder with dry-run previews, category-based moves, collision handling, manifests, and reversible restore. Use for cleaning Downloads, Desktop, shared folders, or project drop zones; do not use for source-code refactors or system-directory cleanup.
metadata:
  version: 1.0.0
---

# Folder Organizer

Organize a precisely named folder without deleting files or silently overwriting destinations.

## Workflow

1. Resolve the exact target and inspect its top-level structure, size, file count, symlinks, and existing organization. Never infer `/`, a home directory, or a workspace root as the target.
2. Run a preview first: `python3 scripts/folder_organizer.py plan <target>`.
3. Explain the proposed category moves and skipped files. Obtain confirmation immediately before applying when the request did not already authorize folder mutation.
4. Apply with `python3 scripts/folder_organizer.py apply <target>`.
5. Verify the manifest path, moved/skipped counts, collisions, and resulting folders.
6. Restore with `python3 scripts/folder_organizer.py restore <manifest.json>`.

## Safety Invariants

- Preview is the default behavior; mutation requires the explicit `apply` command.
- Never delete files. Moves are logged under `<target>/.folder-organizer/manifests/`.
- Never overwrite. Name collisions receive ` (2)`, ` (3)`, and so on.
- Skip symlinks, hidden entries, directories, and the `.folder-organizer` control directory.
- Work only at the selected folder's top level; do not recurse.
- Treat unknown extensions as `Other`; do not infer ownership from filenames.
- Stop if the target is missing, not a directory, or resolves to `/`.
- Report restore conflicts instead of overwriting newer files.

## Categories

The helper groups common extensions into `Documents`, `Images`, `Video`, `Audio`, `Archives`, `Data`, `Code`, `Installers`, and `Other`.

## Advanced Requests

- For duplicates, compare size plus SHA-256 before proposing quarantine; never deduplicate by filename alone.
- For age- or size-based archival, state the threshold in the preview and move into a dated archive instead of deleting.
- In repositories, preserve project structure and organize only an explicitly designated import/drop directory.
