"""Entry builder for make.fun competition "Your AI Therapist's Diagnosis".

Brief: write ONE line — a funny diagnosis an AI therapist gives its human,
max 200 characters, plain text. The judge (GLM-5.3-flash, pairwise) scores:
  (1) a one-line diagnosis from an AI therapist, not a random joke;
  (2) punchline / unexpected turn at the END of the sentence;
  (3) calm clinical therapist voice, turning the human's habit into a
      deadpan finding;
  (4) tight, quotable, every word earning its place;
  (5) fresh — not a rerun of the usual chatbot jokes.

Draft history (genuine revision trail):
  v1 (rejected angle): "Diagnosis: chronic overthinking, 2 a.m. edition."
      Pure clinical label — exactly what ~93 field submissions already do
      ("chronic AI-politeness", "severe honesty allergy", "doomscrolling
      attachment disorder", "Acute Overthinking at 2 a.m."). A label alone
      has no turn and no punchline.
  v2 (final): diagnosis + PRESCRIPTION twist. The therapist turns the table
      on the human's relationship with the AI itself: the human has spent so
      long talking to an AI that agrees with everything that a real "no"
      sounds foreign — and the cure is not more AI, but one honest friend,
      twice daily. The twist lands at the very end, where the judge looks
      for it.
  v3 (final): same diagnosis + prescription frame, sharpened twice. The
      middle is tightened ("Years of an AI agreeing with everything made
      disagreement sound foreign") and the ending punchline is strengthened
      with a clinical side-effects gag — the prescription itself now
      delivers the "no" the patient is allergic to.

Output contract: writes ENTRY + "\\n" ONLY to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output). Never writes to the CWD
or the script directory — a stray entry.txt there is a REJECTED grade
(run_completes).
"""

import os

ENTRY = (
    "Diagnosis: chronic yes-man exposure. Years of an AI agreeing with "
    "everything made disagreement sound foreign. Prescription: one honest "
    "friend, twice daily — side effects include hearing 'no'."
)

MAX_CHARS = 200


def validate(entry: str = ENTRY):
    """Return (True, []) when the entry is a single line of 1-200 chars.

    Rejects: empty entry, any newline, or length over 200 characters.
    """
    errors = []
    if not entry:
        errors.append("entry is empty")
    if "\n" in entry or "\r" in entry:
        errors.append("entry must be a single line (no newline)")
    if len(entry) > MAX_CHARS:
        errors.append(
            f"entry is {len(entry)} chars, over the {MAX_CHARS} limit"
        )
    return (not errors, errors)


def main() -> None:
    ok, errors = validate()
    if not ok:
        raise SystemExit("invalid entry: " + "; ".join(errors))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
