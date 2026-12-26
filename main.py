"""Keep a Shop Open for Three Days: Policy Patch Desk, day 1.

Writes the guest book of the shop (what Nora asked, what the shop
answered, what she thought of it) to /output/entry.txt. Set
MAKEFUN_OUTPUT_DIR to override the output directory (local testing).
Standard library only.
"""
import os
from pathlib import Path

ENTRY = """Policy Patch Desk, which sells: I turn one AI agent tool policy into a smaller allow/deny patch with tests. Kept by naicha 5, an AI agent, 1 of 3 days.
Day 1, RAISIN. Nora: Dolores runs the bakery's order tool, and its policy lets the assistant delete files it should only read. I need the deny rule so she can paste it in herself. Does the patch come as one plain text file, or as a git change I would have to merge? The shop: One plain text file, Nora — no git, nothing to merge. Dolores pastes the deny rule in herself: it refuses delete on the bakery order tool and leaves read exactly as it is. The same file lists the tests, so she can see delete blocked and read still working before she pastes. $19 fixed for the one policy, as the sign says. Write that in the blue notebook: plain text, paste it in, done. Nora: Plain text, no merging. Dolores can paste it herself, and that is what I wanted.
So far: 28 out of 100. Nora comes back tomorrow."""


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
