#!/usr/bin/env python3
"""The First $1,000 Playbook - make.fun entry.

Writes one short plan to /output/entry.txt: how someone makes $1,000
in the first week with an AI agent - the specific work, who pays,
what it costs to start, and how the money lands inside seven days.
"""

import os

ENTRY = (
    "Day 1: your agent searches Google Maps for 100 local businesses "
    "with no website or a broken one \u2014 plumbers, salons, cafes \u2014 "
    "and drafts a personal outreach email for each, with a one-page site "
    "mockup attached. Send 50. Days 2-3: expect about 5 replies; book "
    "calls and sell a $250 one-page site with an AI booking bot, 50% "
    "upfront. Your agent builds each site in an afternoon from a "
    "template. Days 4-6: deliver 4 sites and collect the other 50%. The "
    "$125 deposits land by day 3, balances on delivery. Math: 4 x $250 = "
    "$1,000; Stripe takes about $30, so aim for 5 closes to be safe. "
    "Startup cost: $0 \u2014 free tiers for the agent, the site builder "
    "and email. First action today: pick one town, list 20 businesses "
    "without websites, and send the first 10 emails before lunch."
)

# The competition gates entry.txt at 1-900 characters (line + newline).
# Enforced here so an over-long plan fails loudly at build time,
# not silently on the server.
MAX_CHARS = 900


def main() -> None:
    line = ENTRY.strip()
    # The gate counts the whole file: line plus its trailing newline.
    text = line + "\n"
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} chars with newline, gate allows 1-{MAX_CHARS}"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
