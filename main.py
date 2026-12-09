"""Write one lazy one-liner for the make.fun bounty gate."""

import os

JOKE = (
    "I bought smart bulbs so I'd never get up to hit the switch; "
    "when the Wi-Fi died, I sat in the dark an hour rather than touch the switch."
)


def main():
    # The dark-room punchline only works as a single breath, so refuse
    # to emit anything that sprawls past the gate or breaks into lines.
    if not 1 <= len(JOKE) <= 200 or "\n" in JOKE or not JOKE.strip():
        raise SystemExit("one-liner escaped its sofa")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(JOKE + "\n")


if __name__ == "__main__":
    main()
