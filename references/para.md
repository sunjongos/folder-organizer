# PARA operating rules

Use PARA to organize information by actionability, not file type.

- `1 Projects`: active efforts with a defined outcome and completion point. Name folders by outcome, not department.
- `2 Areas`: ongoing responsibilities or standards with no finish line, such as Finance, Health, or Hospital Operations.
- `3 Resources`: topics that may be useful later but carry no current obligation.
- `4 Archives`: inactive material from the other three groups. Preserve its former context in the archive path.
- `0 Inbox`: temporary triage queue for new or ambiguous items. It is not permanent storage.

## Classification questions

Ask in order:

1. Does this support an active outcome with a finish line? → Project.
2. Does this support an ongoing responsibility or standard? → Area.
3. Is it reference material without an active commitment? → Resource.
4. Is its former context inactive? → Archive.
5. Is the answer uncertain? → Inbox and ask the user later.

## Rule design

Rules are ordered glob matches. Prefer narrow, explainable patterns tied to established user vocabulary. Avoid generic patterns such as `*report*` when they could span multiple contexts. A rule destination must begin with one of the five numbered PARA roots.

Review Inbox regularly and archive completed Projects with their supporting materials. Do not duplicate the same item across PARA folders; link to a canonical source when the surrounding system supports links.
