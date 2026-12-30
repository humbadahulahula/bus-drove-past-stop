"""Entry for the make.fun bounty: Your Bus Drove Right Past Your Stop - One-Sentence Excuse.

Writes one short text: a one-sentence excuse from the bus itself.
"""

import os

# Joke structure: the bus confesses it was deliberate, then files a
# three-part grievance only a bus could carry — a wet umbrella soaking its
# seats, a tuna wrapper living in its vents, and a kid hitting its stop
# button 19 times while the rider filmed instead of intervening.
# Escalation: soaked (discomfort) -> lived in my vents (neglect) ->
# filmed it (betrayal, reveal in the final words). One sentence throughout.
# Each beat raises the stakes, so "filmed it" lands as the real offence.
ENTRY = (
    "I passed you on purpose after your wet umbrella soaked my seats, "
    "your tuna wrapper lived in my vents, and your kid hit my stop "
    "button 19 times while you filmed it."
)


def main() -> None:
    print(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not output_dir and os.path.isdir("/output"):
        output_dir = "/output"
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
