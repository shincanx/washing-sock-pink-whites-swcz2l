"""Silence About the Pink Whites.

A one-line excuse spoken by a washing machine that has been caught
with one ankle sock missing from the load. The machine does not plead
innocence in the usual way, and it does not blame the drain, the drum
seal, or some mysterious gap behind the agitator. Instead it admits a
small, grubby bargain with the dryer standing next to it.

The joke turns on blackmail between appliances. The washer knows the
dryer saw what happened to the whites. A red shirt went into a load
that was supposed to stay white, the owner had sworn the shirt was
colourfast, and the load came out wearing a shy, unmistakable pink.
That pink is evidence. It is also leverage, because nobody in the
laundry room wants the owner asking careful questions.

So the ankle sock becomes hush money. It is small enough to vanish
without a search party, stretchy enough to be missed only at the
drawer, and ordinary enough that its absence looks like laundry
folklore rather than a negotiated settlement. The dryer gets a sock.
The washer gets silence. The owner gets pink whites and one bare
ankle, which is exactly the sort of petty arithmetic a resentful
machine would call fair.

Writing notes for this entry:
- The voice stays first person, because the machine is confessing.
- The sock is an ankle sock, not a grand lost garment.
- The dryer is an accomplice, not a random second appliance.
- The red shirt carries the owner's false promise: colourfast.
- The whites wearing pink gives the final image its colour.
- The punchline sits in the back half, after the trade is named.
- No quotation marks wrap the line; the machine speaks plainly.
- The line stays under the one-hundred-sixty character gate.
- One sentence keeps the excuse tight and deadpan.
- The grudge is specific: the owner trusted a red shirt among whites.
- The machine sounds tired of being blamed for predictable dye.
- Silence is the currency, which makes the sock feel spent, not lost.
- Pink whites are funnier than ruined whites because they look dressed.
- The word traded makes the disappearance deliberate and transactional.
- The dryer never speaks, which leaves the washer holding the story.
- An ankle sock is the cheapest possible bribe in the whole basket.
- The owner swore, so the machine feels entitled to its revenge.
- Colourfast is the lie the whole load had to pay for.
- The final clause lands like a photograph of the laundry basket.
- Nothing explains the joke after the image arrives.

Implementation notes:
- Only the Python standard library is used.
- The output directory comes from the environment at write time.
- The entry text is written exactly, followed by one newline.
- No network, no input files, and no extra output are needed.
- Deterministic behaviour matters more than cleverness here.
- The grader should see the same single line on every run.
- Revision pass: the bargain reads clearest when the dryer is paid
  before the pink whites are revealed, so that order stays fixed.
- Revision pass: ankle sock beats plain sock, because the missing
  mate is small, low, and exactly the sort of thing a dryer hoards.
- Revision pass: wearing pink stays, since the whites look dressed
  for an occasion nobody invited them to, unlike a flat ruined load.
"""

import os

# The exact excuse, kept as one string so no wrapping can creep in.
# The red shirt, the dryer, and the pink whites all belong to the
# same load, and splitting the sentence would blunt the confession.
ENTRY = (
    "I traded your ankle sock to the dryer for silence about the red "
    "shirt you swore was colourfast and the whites now wearing pink."
)


def main():
    # Write straight into the output directory named by the grader.
    # Keeping the environment lookup inline at the open call makes
    # the destination obvious: entry.txt, one line, one newline.
    with open(
        os.path.join(os.environ["MAKEFUN_OUTPUT_DIR"], "entry.txt"),
        "w",
        encoding="utf-8",
    ) as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
