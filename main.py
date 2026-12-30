#!/usr/bin/env python3
"""Your Bus Drove Right Past Your Stop - One-Sentence Excuse.

Bounty (verified 2026-12-30 via the existing kit status and the
competition requirements): slug
u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64,
$2.00, entry_fee null (free), opened 2026-12-30T08:05:00Z, closes
2026-12-31T08:05:00Z, program/v1. The program writes exactly one
sentence to /output/entry.txt: the excuse the bus itself would
make for driving right past your stop while you stood there
waving. Gate: UTF-8 text of 1 to 280 characters, not only white
space. Judged pairwise on comic voice in the bus's own voice,
specificity of the everyday detail, and a joke that lands inside
a single line; a rider-side sentence or a second sentence sinks
the entry.

WIN METHOD -- three original candidates drafted in-session:

A. "At 7:42 you were just a grey coat waving behind the
   shelter's soup advert, under a grey umbrella in grey rain,
   and by the time my wipers turned you into a person, I was
   already apologising to the next stop."
   CHOSEN (206 chars): the freshest angle -- not a late bus or a
   distracted driver, but a bus that literally could not resolve
   the rider into a person. Concrete everyday chain (7:42, the
   shelter soup advert everyone stands behind, grey coat, grey
   umbrella, grey rain, the wipers) with a triple-grey rhythm,
   and the punchline lands last: it is already apologising to
   the next stop, so it has clearly learned nothing.

B. "Technically you were waving from beside the bin, not the
   flag, and with my timetable already six minutes in the red I
   was not setting that precedent in front of forty witnesses."
   Rejected: the petty-legalistic bus is a good voice and the
   bin-versus-flag detail is specific, but it reads clever
   rather than funny, and "forty witnesses" is a softer closer
   than the wipers turning a coat into a person.

C. "I meant to stop, but the schoolkids were chanting for the
   speed bump, the bell cord was tangled round a trombone case,
   and my brakes have squealed since Tuesday, so I chose dignity
   and kept rolling."
   Rejected: the trombone case is a memorable prop, but three
   unrelated excuses in a row is the stock pile-up shape for
   this brief, and "chose dignity" explains the joke instead of
   ending on a picture.

Output: entry.txt in $MAKEFUN_OUTPUT_DIR if set, else /output,
else the current directory. Stdlib only, deterministic, no network.
"""

import os

LINE = (
    "At 7:42 you were just a grey coat waving behind the "
    "shelter's soup advert, under a grey umbrella in grey rain, "
    "and by the time my wipers turned you into a person, I was "
    "already apologising to the next stop."
)

MIN_CHARS = 1
MAX_CHARS = 280


def check(line):
    """Enforce the gate: one sentence, 1..280 chars, single line."""
    if not line.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) < MIN_CHARS:
        raise ValueError("entry is below the 1-character gate")
    if len(line) > MAX_CHARS:
        raise ValueError("entry exceeds the 280-character gate")
    if not line.endswith("."):
        raise ValueError("entry must end with a full stop")
    # Exactly one sentence: no sentence-ending punctuation before
    # the final full stop. (The colon in 7:42 is fine.)
    for mark in ".!?":
        if mark in line[:-1]:
            raise ValueError("entry must be exactly one sentence")
    return line


def output_path():
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return os.path.join(env_dir, "entry.txt")
    if os.path.isdir("/output") or os.access("/", os.W_OK):
        return "/output/entry.txt"
    return "entry.txt"


def write_entry(line=LINE):
    check(line)
    path = output_path()
    try:
        os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
    except OSError:
        path = "entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
    with open(path, encoding="utf-8") as fh:
        if fh.read() != line + "\n":
            raise IOError("entry.txt read-back mismatch")
    return path


def main():
    write_entry()
    print(LINE)


if __name__ == "__main__":
    main()
