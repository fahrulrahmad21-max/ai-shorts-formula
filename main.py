"""Best AI Shorts Formula — make.fun entry.

Writes a compact, repeatable AI Shorts formula (1-280 chars) to
/output/entry.txt. The formula is rebuilt from named parts: the hook,
the caption system, the retention beats, and the kill rule.
"""

MAX_CHARS = 280

HOOK = "HOOK (0-3s): one bold claim plus a visual shock"
CAPTION = "CAPTION: five words max, keyword first, question last"
RETENTION = (
    "RETENTION: interrupt every 4s, tease the payoff at 0:08, "
    "deliver it at 0:20, loop the hook in the final frame"
)
KILL_RULE = "Track 3s hold rate; kill anything under 40%"


def build_line() -> str:
    line = f"{HOOK}. {CAPTION}. {RETENTION}. {KILL_RULE}."
    assert 1 <= len(line) <= MAX_CHARS, f"line is {len(line)} chars"
    assert "\n" not in line, "entry must be a single line"
    return line


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(build_line())


if __name__ == "__main__":
    main()
