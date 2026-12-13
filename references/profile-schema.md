# Number profile: format and rules

The profile records **how this person understands numbers**. It never records **what their numbers are**. It is small and readable, and the user owns it: they save it and bring it back next time (in v1, as a project file or a pasted block; in the later agent, in the agent's profile store).

## Privacy rules (strict)

- **Never store figures from the user's documents, meetings or messages**: no revenue, salaries, budgets or prices from their data.
- **Anchors are the exception**, and only when the user *gives* them as reference points ("our team budget is about £50k, I get that number"). Store them in their words.
- Don't store document names, colleague names, company names or anything about health. Struggles are recorded as **concepts** ("percentage points vs percent"), never as diagnoses.
- Show the user the whole profile whenever it changes. Nothing is hidden.

## Schema (JSON)

```json
{
  "version": 1,
  "updated": "2026-12-12",
  "default_help_mode": "ask",
  "show_exact": "on_request",
  "representations": {
    "percentages":          { "preferred": ["words", "visual", "exact"], "avoid": ["analogy"] },
    "large_amounts":        { "preferred": ["rounded", "analogy", "exact"], "avoid": [] },
    "change_over_time":     { "preferred": ["words", "visual", "exact"], "avoid": [] },
    "ratios_and_fractions": { "preferred": ["analogy", "words", "exact"], "avoid": [] },
    "time_and_dates":       { "preferred": ["words", "exact"], "avoid": [] }
  },
  "anchors": [
    { "label": "team monthly budget", "value": "about £50k", "source": "user" },
    { "label": "a coffee", "value": "£3.50", "source": "user" }
  ],
  "concepts": [
    { "name": "percent vs percentage points", "status": "struggling", "seen": 3 },
    { "name": "doubling = +100%", "status": "practised", "seen": 2 }
  ],
  "help_mode_log": { "just_tell_me": 7, "walk_me_through": 3 },
  "notes": ["Prefers bars over number lines", "Likes the verdict first in sense-checks"]
}
```

## Fields

| Field | Values | Meaning |
|---|---|---|
| `default_help_mode` | `ask` · `just_tell_me` · `walk_me_through` | `ask` = answer, then offer a walk-through |
| `show_exact` | `on_request` · `always` · `last` | Whether the precise figure appears unasked |
| `representations.<type>.preferred` | ordered list of `words` `analogy` `visual` `rounded` `exact` | Order to present in |
| `representations.<type>.avoid` | same values | Modes the user said confuse them |
| `anchors` | label / value / source | Reference points the user gave you |
| `concepts[].status` | `struggling` · `practised` · `confident` | Moves up only when the user gets it right unprompted, or says so themselves |
| `help_mode_log` | counts | Over time, shows where they choose to learn and where they want the answer |
| `notes` | short strings | Formatting likes and dislikes, in the user's words where possible |

## Updating

- Change a preference only on a clear signal: the user says so, or rejects a mode twice.
- Increase `seen` when a concept comes up. Change `status` only as described above.
- Keep `notes` under 8 items, merging or dropping old ones.
