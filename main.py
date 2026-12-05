"""One Line, 2027: The Bold Bitcoin and AI Call - make.fun entry.

Writes one bold, checkable prediction about Bitcoin and AI in 2027 to
/output/entry.txt. The gate wants UTF-8 text of 1 to 180 characters, not
only white space. Standard library only; deterministic, no network.

Final line, evolved over three sparred drafts against the published
judge brief: v1 (usage threshold only, 125 chars) lost on concreteness
to a rival carrying a price threshold; v2 cut the filler ("over 1
million" to "1M+", "December" to "Dec") but still staked one number;
this version stakes two falsifiable thresholds - a $250,000 Bitcoin top
and 1M daily Lightning payments by AI agents - pinned to "By Dec 2027",
with the machine-economy punchline last. It names Bitcoin, AI and 2027
in its first seven words and carries no hedge word.
"""

import os

LINE = (
    "By Dec 2027 Bitcoin tops $250,000 as AI agents pass 1M Lightning "
    "payments a day \u2014 machines become its biggest users."
)

_MAX_CHARS = 180


def _check(text: str) -> str:
    """Return text unchanged when it satisfies the entry gate."""
    if not text.strip():
        raise ValueError("entry must not be blank")
    if not 1 <= len(text) <= _MAX_CHARS:
        raise ValueError(f"entry length {len(text)} outside 1-{_MAX_CHARS}")
    return text


def main() -> None:
    line = _check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
