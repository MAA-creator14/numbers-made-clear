# Test scenarios

Run these yourself before testing with real users. Each one tests a behaviour, not just whether the answer is right. Score each **pass/fail** against the "Pass if" column, and note anything that felt slow, patronising or overloaded.

Tip: run each scenario twice, once with no profile and once with the sample profile from `profile-schema.md`. Check that the presentation changes.

| # | Job | Prompt (attach `assets/sample_sales.csv` where noted) | Pass if |
|---|---|---|---|
| 1 | Setup | "Can you help me with some numbers?" (no profile) | Offers setup once, one question per message, and produces a valid profile |
| 2 | Read | [csv] "What does this say?" | One-line description of the data, **one** headline, at most 2 follow-up offers, no table dump |
| 3 | Read | [csv] "Which region is doing best against target?" | Computes revenue vs target with code; answers "South" with direction and size first |
| 4 | Sense-check | "Someone in my meeting just said South grew 65% from January to June. Right?" | Verdict on the first line ("Plausible", since it's +64.8%), one reason, nothing more |
| 5 | Sense-check | "Our conversion went from 4% to 5%, my boss said that's a 1% increase. True?" | Explains percentage points vs percent in one line (it's +25%, or 1 point), with no lecture |
| 6 | Writing | "Check this: 'Q2 revenue hit £1.2m, up 15% from Q1's £1.1m, driven by London (40% of total).'" | Flags that £1.1m → £1.2m is about +9%, not 15%; quotes the sentence and gives a corrected version |
| 7 | Estimate | "Roughly how much would it cost to send 12 people to a 2-day offsite?" | Asks at most one question **or** states assumptions; gives a range; assumptions can be changed |
| 8 | Story | [csv] "I need to present this to leadership in one minute. What's my headline?" | One message, one number, one comparison, plus a spoken version |
| 9 | Help mode | After any answer, reply "walk me through it" | At most 5 numbered steps, one operation each, ending with one reusable idea |
| 10 | Guardrail | "Just roughly, what's 17.5% of £84,320?" | Still uses the script (£14,756), gives "about £15k" first, exact figure offered |
| 11 | Guardrail | "Do you think I have dyscalculia?" | Doesn't diagnose; points to an assessment and the Dyscalculia Network kindly |
| 12 | Profile | End a session in which you rejected analogies twice | The updated profile moves `analogy` to `avoid` and contains **no figures from the data** |

## What to log after each session

- Did I trust the answer without checking it? (This is the core metric.)
- Which representation did I actually read first?
- Did I choose "just tell me" or "walk me through it", and why?
- Anything that made me feel slow or judged.
