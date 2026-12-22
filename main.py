#!/usr/bin/env python3
"""Write one fictional Christmas gift tag to entry.txt.

The tag is a single fixed line: a front-garden inflatable snowman
witnessed a parcel theft, but as a witness it has a hard expiry --
it deflates at dawn. Deterministic, standard library only.
"""

import os
import sys
from pathlib import Path

LINE = (
    "To: the neighbours. From: the inflatable snowman. "
    "I saw who took your parcel. I deflate at dawn."
)


def audit_variants() -> list[tuple[str, str, str]]:
    """Losing finalists B/C plus fresh sparring tags, for comparison.

    Each row is (label, tag line, why it loses to the winner). The
    winner stays the only line ever written to entry.txt; this audit
    exists so the choice can be re-checked, not re-rolled. B is a
    clean workplace-grievance joke a crowded field also reaches; C
    is warm but moves more than it makes anyone laugh or ask what
    happened. The sparring tags below each fail at least one of:
    real To/From tag format, one joke only, a story the reader
    wants followed, or a twist landing on the final word.
    """
    return [
        ("B", "To: Santa. From: the chimney. After 40 years, I "
              "would like a doorbell and hazard pay.",
         "clean, but grievance frame is crowded; no open story"),
        ("C", "To: Grandma. From: Grandpa's empty chair. I kept "
              "your seat warm; save me the last dance.",
         "warmest, but empty-chair grief cluster; moves, not funny"),
        ("S1", "To: Dad. From: the loft ladder. The presents you hid "
               "in October are still up here. Bring a torch.",
         "good secret, but no deadline pressing on the teller"),
        ("S2", "To: the cat. From: the bauble you murdered. I have "
               "nine cousins on this tree. Sleep lightly.",
         "cat-vs-tree cluster the brief field will flood"),
        ("S3", "To: Mum. From: the gravy boat. I have seen things "
               "no sauce should see. Retire me with honours.",
         "vague horrors; nothing concrete to picture"),
        ("S4", "To: the reindeer. From: the roof tiles. Next year, "
               "please land like you pay rent here.",
         "rent joke is familiar; no story left open"),
        ("S5", "To: my brother. From: the last mince pie. You know "
               "what you did in 2019. I remember everything.",
         "accusation without a scene; reader cannot picture it"),
        ("S6", "To: Santa. From: the mince pie plate. He ate me, "
               "not you. We need to talk about credit.",
         "credit grievance again, same family as B"),
        ("S7", "To: the neighbours' dog. From: the turkey. I heard "
               "your plan through the kitchen door. Woof.",
         "final word is a sound effect, not a twist"),
        ("S8", "To: Grandad. From: the remote control. I was down "
               "the sofa all along. The batteries were innocent.",
         "cosy mystery, but Christmas is only wallpaper"),
        ("S9", "To: the Christmas tree. From: the vacuum cleaner. "
               "January is coming. I will be gentle, probably.",
         "menace softened by probably; deadline too far away"),
        ("S10", "To: the snow. From: the school gate. The children "
                "have a list. Melt on your own time, please.",
         "addressee cannot act; stakes stay abstract"),
        ("S11", "To: the postman. From: the wreath. You have "
                "delivered to this door 214 times. This one's yours.",
         "sweet and specific, but no joke turns at the end"),
        ("S12", "To: the elf on the shelf. From: the bookshelf. You "
                "blinked on Tuesday. I have witnesses.",
         "witness idea, but shelf-elf is a crowded cluster"),
    ]


def run_audit() -> int:
    rows = [("A (winner)", LINE, "witness expires at dawn; story open")]
    rows.extend(audit_variants())
    for label, line, note in rows:
        gate = "ok" if 1 <= len(line) <= 120 and line.strip() else "FAIL"
        fmt = "tag" if line.startswith("To:") and " From:" in line else "no-tag"
        print(f"{label:10} {len(line):3} chars gate={gate} {fmt} "
              f"last={line.rsplit(' ', 1)[-1]} :: {note}")
        print(f"           {line}")
    return 0


def output_dir() -> Path:
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        return Path(override)
    return Path("/output")


def main(argv: list[str]) -> int:
    if argv == ["--audit"]:
        return run_audit()
    if argv:
        print(f"unknown arguments: {' '.join(argv)}", file=sys.stderr)
        return 2
    if not 1 <= len(LINE) <= 120 or not LINE.strip():
        print("line outside 1-120 character gate", file=sys.stderr)
        return 1
    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    (target_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
