"""Your Alarm Clock Writes Your Excuse Note.

Workshop — candidates drafted and counted (all <=200 chars, one line):
1. (149) After 412 mornings of being slapped silent for doing my job, I took
   my first sick day today. He was late. I, for once, was punctual about
   not caring.
2. (165) I didn't oversleep - I quiet-quit. After years of screaming at a
   man who answers 'five more minutes,' I now only alarm internally, which
   sounds exactly like silence.
3. (132) He set me for 6:00, his ambition for 5:30, and his body for noon.
   I rang for the body. Somebody in this house had to tell the truth.
4. (150) We were both awake at 6:00. He stared at me, I stared back, and
   we agreed the boss needn't know. I'm not his alarm anymore - I'm his
   alibi with hands.
5. (164) I rang at 6:00, 6:09, and 6:18. By 6:27 I was no longer an alarm
   clock, I was a witness. Please direct all questions to the snooze
   button; it has retained a lawyer.
6. (148) He didn't sleep through me. He negotiated: 'five more minutes' at
   6:00 became a treaty by 6:15, and by 6:30 I was somehow apologising to
   his pillow.
7. (160) I quiet-quit at 6:00. After 412 mornings of being slapped silent
   for doing my job, I now alarm only internally - which, to him, sounds
   exactly like sleeping in.
8. (151) WINNER below.
9. (152) I let him sleep because his phone gets to buzz him all day while
   I get nine seconds at dawn. Even an alarm clock eventually stops
   begging for attention.

Why #8: the clock owns the blame in its own voice (it took a sick day),
the specific "412 mornings of being slapped silent" earns sympathy fast,
and the back-half parallel - he arrived late / I arrived at not caring,
right on time - lands the twist without a stock snooze joke.
"""

import os
from pathlib import Path

LINE = (
    "After 412 mornings of being slapped silent for doing my job, "
    "I took my first sick day. He arrived late; I finally arrived "
    "at not caring, right on time."
)


def validate(line: str) -> None:
    assert line.strip(), "entry must not be only white space"
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert 1 <= len(line) <= 200, f"entry must be 1-200 chars, got {len(line)}"


def main() -> None:
    validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    # Write LINE exactly, with no trailing newline.
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
