
# Numbers Made Clear

**A Claude skill for adults who find work numbers hard, including people with dyscalculia.**

It turns spreadsheets, dashboards and figures from meetings into plain English. It also checks numbers before you use them, so you can stop guessing and speak about your data with confidence.

---

## Why this skill exists

At work, someone always asks you to "come up with the numbers". It might be a dashboard review, a proposal, or a meeting where a figure is said out loud and everyone nods.

Many people find this hard, and if you have dyscalculia it can be exhausting. The thinking is rarely the problem. The problem is the numbers: reading them, checking them, and knowing whether one is right.

Most AI tools make this worse. They answer with dense tables, pack five figures into a sentence, and sometimes get the maths wrong. If numbers are hard for you, you can't spot the mistake.

This skill does it differently.

---

## What it does

Use it for five everyday jobs:

| Job | Try asking |
|---|---|
| **Read** a table, dashboard or chart | "What does this spreadsheet say?" |
| **Sense-check** a figure you heard | "My manager said churn is 40%. Does that sound right?" |
| **Check your writing** before you send it | "Are the numbers in this email correct?" |
| **Estimate** a cost, size or timeline | "Roughly how much would this cost?" |
| **Tell the story** behind your data | "How do I explain these results to my team?" |

Every answer follows the same rules:

- **The maths is never done in its head.** Every sum, percentage and comparison is calculated by a small script, so the figures are right.
- **You get one number at a time.** Each figure goes on its own line, so there are no walls of figures.
- **The big picture comes first.** You get the direction ("up"), then the size in the form that suits you ("about a third"), then the exact figure if you want it.
- **The exact figure is always there.** Ask for it and you'll get it straight away.
- **Nothing makes you feel slow.** It never says "simply", "obviously" or "easy", and it never quizzes you unless you ask.
- **It's honest about messy data.** If a unit is missing or a chart's axis is misleading, it tells you instead of guessing.

### It learns how *you* think about numbers

Some people are fine with money but lost with percentages. Others prefer a picture to a figure. When you first use the skill, it can ask four quick questions (about a minute) and create your **number profile**. After that, every answer comes in the form that works for you:

- **Words:** "Revenue roughly doubled."
- **Rounded:** "Up from about £50k to about £100k."
- **Analogy:** "Last month was one full bus. This month is two."
- **Picture:** a simple text bar chart
- **Exact:** "From £48,210 to £97,400 (+102.0%)."

You can skip the setup and still get sensible defaults.

### You choose how much help you want

- **Just tell me:** the answer, with no workings.
- **Walk me through it:** the answer, then the steps one line at a time, plus one idea you can reuse next time.

---

## What it looks like

You upload a sales spreadsheet and ask *"What does this say?"*

> This shows monthly revenue for three regions, January to June.
>
> **Revenue grew steadily, by a bit less than a third.**
>
> January was about £142k.
>
> June was about £184k.
>
> South drove most of the growth.
>
> Want to see how each region did against target, or which region brings in the most?

The answer gives you one headline, one number per line and a clear next step, without a table.

---

## What's inside

```
numbers-made-clear/
├── SKILL.md                      The instructions Claude follows
├── scripts/
│   └── numcalc.py                Does all the arithmetic (Python, no extra installs)
├── references/
│   ├── setup.md                  The one-minute number profile setup
│   ├── profile-schema.md         What the profile stores, and the privacy rules
│   └── dogfood-scenarios.md      Test prompts for checking the skill works
└── assets/
    └── sample_sales.csv          Made-up sample data to try it with
```

---

## Install it

### In the Claude app (web, desktop or mobile)

1. Go to the [latest release](../../releases/latest) and download **numbers-made-clear.zip**.
2. In Claude, open **Settings** and find the **Skills** section.
3. Upload the zip.
4. Make sure **code execution** is turned on. The skill needs it to run its calculator.

Some organisations restrict which skills members can add. If you can't upload it, ask your Claude admin.

### In Claude Code

Copy the `numbers-made-clear` folder into your skills folder, so that the result is:

```
~/.claude/skills/numbers-made-clear/SKILL.md
```

You need Python 3, which most Macs and Linux machines already have. No other installs are needed.

### Check it works

Start a new chat, upload `assets/sample_sales.csv` and ask:

```
What does this spreadsheet say?
```

Claude should offer to set up your number profile, then give you a short, plain-English headline.

---

## Your privacy

Your number profile records **how** you like numbers shown. It never records **what** your numbers are.

- It never stores figures from your documents, meetings or messages.
- It never stores document names, colleague names or company names.
- It records nothing about your health. Things you find tricky are saved as topics (for example "percent vs percentage points"), never as a diagnosis.
- You see the whole profile every time it changes, and you decide whether to save it.

---

## What it's not

- **It's not a diagnostic tool.** It can't tell you whether you have dyscalculia. In the UK, an educational psychologist or specialist assessor can, and the [Dyscalculia Network](https://www.dyscalculianetwork.com) is a good place to start.
- **It's not financial or professional advice.** It helps you understand and check numbers. Decisions stay with you.
- **It's not a replacement for checking critical figures.** For anything high-stakes, such as payroll, contracts or board reports, treat it as a second pair of eyes, not the final word.

---

## Before you use any skill

Skills can run code. Before installing this one or any other:

- Read `SKILL.md` and anything in `scripts/`.
- This skill's script uses only standard Python. It needs no internet access, passwords or secrets.

---

## Feedback and contributing

If you find numbers hard, your feedback matters most. Tell me:

- an answer that confused you,
- a figure it got wrong,
- or a job you wish it could do.

You can [open an issue](../../issues) or get in touch via [marcabraham.com](https://marcabraham.com).

---

## Licence

MIT. You're free to use, adapt and share it. See [LICENSE](LICENSE).
