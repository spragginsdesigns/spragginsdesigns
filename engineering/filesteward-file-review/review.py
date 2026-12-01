"""In-memory example of reviewing a batch of rename proposals."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Rename:
    source: str
    revision: int
    target: str
    selected: bool = True


def apply_review(files, proposals, before_write=None):
    """Return a batch status and the names successfully changed."""
    selected = [proposal for proposal in proposals if proposal.selected]
    sources = set()
    targets = set()
    for proposal in selected:
        if (
            files.get(proposal.source) != proposal.revision
            or proposal.source in sources
            or proposal.target in files
            or proposal.target in targets
        ):
            return "needs review", []
        sources.add(proposal.source)
        targets.add(proposal.target)

    renamed = []
    for proposal in selected:
        if before_write:
            before_write(files, proposal)
        if files.get(proposal.source) != proposal.revision or proposal.target in files:
            continue
        files[proposal.target] = files.pop(proposal.source)
        renamed.append(proposal.target)

    if len(renamed) == len(selected):
        return "complete", renamed
    return ("partial" if renamed else "needs review"), renamed
