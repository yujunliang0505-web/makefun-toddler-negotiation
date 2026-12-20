"""A toddler's one-line negotiation.

A final offer with lopsided exchange rates: one broccoli buys
three stories, and the moon is dragged in as a bargaining chip.
Written to /output/entry.txt, with a local fallback folder.
"""

from pathlib import Path

OFFER = (
    "Okay, final offer: I eat ONE broccoli, you read THREE "
    "stories, and the moon stays up past my bedtime. Deal?"
)
GATE = 120  # the bounty's stated cap, tighter than the 500 gate


def main():
    length = len(OFFER)
    if not 1 <= length <= GATE:
        raise SystemExit(f"offer is {length} chars, gate is 1..{GATE}")
    # /output is where the gate reads; the local folder is a fallback.
    spots = [Path("/output"), Path(__file__).resolve().parent / "output"]
    for spot in spots:
        try:
            spot.mkdir(parents=True, exist_ok=True)
            filed = spot / "entry.txt"
            filed.write_text(OFFER + "\n", encoding="utf-8")
        except OSError:
            continue
        print(f"{filed} ({length} chars): {OFFER}")
        return
    raise SystemExit("no folder would accept the offer")


if __name__ == "__main__":
    main()
