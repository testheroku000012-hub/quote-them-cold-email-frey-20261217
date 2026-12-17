"""Cold email formula: quote the prospect, one cost, one proof, one-word ask."""

ENTRY = """SUBJECT — pick one:
1. "[Their exact phrase]" — still true, [Name]?
2. [Name], saw [Company]'s [post/launch/review]
3. 3 lines for [Company]'s [goal]

Hi [Name] — your [site/post] says "[quote, 6 words max]." If [pain it implies] still eats [hours/$] a week, that line costs you twice.

[Similar company] swapped [old way] for [Product]'s [mechanism]: [result] in [time], without [usual friction].

Want the 3-line version for [Company]? Reply "send" — I'll paste it here. No deck, no call unless you ask.
— [You], [Product]

FOLLOW-UP (day 4, new proof): [Name], [similar team] just published [metric]. I mapped it to [Company]'s [goal] in 3 lines — send it, or close this out?

FILLED: "Onboarding in a day" — still true, Ana? Your site promises it; if setup eats 6 hrs/week, it costs twice. Loopwork swapped spreadsheets for Acme checks: live in 2 days, no IT ticket. Reply "send" for your 3 lines.

RULE: quote them, one cost, one proof, one-word ask."""


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
