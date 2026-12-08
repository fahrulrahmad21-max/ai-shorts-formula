"""Best AI Shorts Formula — make.fun entry.

Writes a compact, repeatable AI Shorts formula (<=280 chars) to /output/entry.txt.
"""

LINE = "HOOK (0-3s): one bold claim plus a visual shock. CAPTION: five words max, keyword first, question last. RETENTION: interrupt every 4s, tease the payoff at 0:08, deliver it at 0:20, loop the hook in the final frame. Track 3s hold rate; kill anything under 40%."

if __name__ == "__main__":
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
