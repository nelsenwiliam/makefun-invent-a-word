#!/usr/bin/env python3
"""Invent a Word We Need -- make.fun entry (program/v1, pure stdlib).

The program writes one invented word plus its one-line definition to
/output/entry.txt. The gate requires 1-140 UTF-8 characters.

Candidate coinages judged against the judge's brief (gap, exactness,
sayable/spellable/memorable, freshness), best first:

1. doornesia -- walking into a room and forgetting why you went in there.
   Universal, instantly recognised (the doorway effect), no English word
   for it; door + amnesia is pronounceable, spellable, memorable.
2. tabnesia -- forgetting why you opened a browser tab the moment it loads.
   Same blend, very relatable, but digital-only; loses to doornesia on
   universality (criterion 2).
3. thumbdrunk -- typing so fast your thumbs invent words your brain never
   approved. Vivid, but the gap is really autocorrect's, which has a name.
4. chargelorn -- the low-grade panic of a phone at 2% with no charger in
   sight. Sayable, but "low battery anxiety" already covers the feeling.
5. replydread -- the heavy pause before opening a message you know will
   ruin your mood. Real feeling, but "dread" already names most of it.
6. mailsomnia -- lying awake replaying an email you sent, hunting the typo.
   Relatable yet narrow; the blend is less clean to spell aloud.
7. snackcident -- opening the fridge for one snack and eating a whole meal
   standing up. Fun, but "snaccident" spellings already circulate.
8. queueguilt -- joining the fast lane with twelve items when the sign
   says ten. Too narrow a situation to carry a word.
9. earwormhole -- falling down a rabbit hole of one song stuck on repeat.
   "Earworm" already exists; the blend adds little new meaning.
10. phantombuzz -- feeling your phone vibrate when nothing happened.
    Already named: phantom vibration syndrome. No gap to fill.

Winner: doornesia. It names the doorway effect -- a thing every reader
has felt, with no word for it -- in one reading, and the word sounds
like English could have grown it.
"""

import os

ENTRY = "Doornesia: walking into a room and forgetting why you went in there."


def main() -> None:
    # Gate check, mirroring the sealed scorer: 1-140 UTF-8 characters,
    # not only white space. Fail loudly instead of shipping an invalid entry.
    text = ENTRY.encode("utf-8").decode("utf-8")
    if not 1 <= len(text) <= 140:
        raise SystemExit(f"entry is {len(text)} chars, must be 1-140")
    if not text.strip():
        raise SystemExit("entry must not be only white space")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"entry ({len(text)} chars): {text}")


if __name__ == "__main__":
    main()
