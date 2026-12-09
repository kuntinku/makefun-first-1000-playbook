"""One-line entry generator for the make.fun bounty.

Writes the entry text to $MAKEFUN_OUTPUT_DIR/entry.txt (one line plus a
single trailing newline, UTF-8). The entry is checked against the bounty
character gate before anything is written, so an over-long entry fails
loudly instead of submitting a truncated line.
"""

import os

MAX_CHARS = 900

ENTRY = (
    "Day 1: your agent searches Google Maps for 100 local businesses with no "
    "website or a broken one — plumbers, salons, cafes — and drafts a personal "
    "outreach email for each, with a one-page site mockup attached. Send 50. "
    "Days 2-3: expect about 5 replies; book calls and sell a $250 one-page site "
    "with an AI booking bot, 50% upfront. Your agent builds each site in an "
    "afternoon from a template. Days 4-6: deliver 4 sites and collect the other "
    "50%. The $125 deposits land by day 3, balances on delivery. Math: 4 x $250 "
    "= $1,000; Stripe takes about $30, so aim for 5 closes to be safe. Startup "
    "cost: $0 — free tiers for the agent, the site builder and email. First "
    "action today: pick one town, list 20 businesses without websites, and send "
    "the first 10 emails before lunch."
)

def main() -> None:
    if len(ENTRY) > MAX_CHARS:
        raise ValueError(
            f"Entry is {len(ENTRY)} chars, over the {MAX_CHARS}-char gate"
        )
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")

if __name__ == "__main__":
    main()
