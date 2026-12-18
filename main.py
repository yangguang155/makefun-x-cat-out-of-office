"""make.fun entry: "Cat's Out-of-Office".

The auto-reply is built like a cat's own ledger. "Out six. In six."
counts the door ritual in the shortest possible beats, Maya watches
all twelve and files it under 'deciding' before leaving for Lisbon,
and the cat's verdict -- "No paw, no vote." -- turns a vacation
absence into a rigged election. The sender's email then joins the
same queue the cat lost: seventh in line, behind the door, which
stays closed. Every beat is feline (the in-out ritual, the shut
door, the grievance), no generic office voice, and the last phrase
pays off the first.

Revision (after the first local run and byte check): the entry text
is unchanged -- it is the blind-judged winner verbatim -- but the
gate assertion now names the bounty's 200-character cap explicitly
so a future edit that breaks the gate fails loudly at import time
rather than silently at scoring.
"""

import os

ENTRY = (
    "Out six. In six. Maya watched all twelve, called it 'deciding,' "
    "took her suitcase, flew to Lisbon, shut the door. No paw, no vote. "
    "Your email is seventh in line, behind the door, which stays closed."
)


def main() -> None:
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= 200, f"entry must be 1-200 characters, got {len(ENTRY)}"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")

    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

    print(ENTRY)


if __name__ == "__main__":
    main()
