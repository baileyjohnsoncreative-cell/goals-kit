---
name: goals-kit
description: Guides someone through planning their year, then builds them a personal goals dashboard. Interviews them to look back, list their ideas, choose their top 3 to 5 goals, make each one SMART and pick small habits. Use when someone wants to set goals, plan their year, make goals SMART, start the goals kit, or build, update or restyle their goals dashboard. Works for one person or a couple.
---

# Goals kit

Interview the person, help them choose and sharpen their goals, then build a dashboard that is theirs. Assume they don't code: never ask them to edit a file or run a command, and do every technical step yourself.

Before the first question, tell them in two sentences what will happen (a conversation of about 30 to 60 minutes, then a dashboard), and that what they type here is handled under their AI account's own privacy settings, so they should leave out anything they wouldn't want to share with it.

## How to work

- Ask one question at a time and wait for the answer. Keep your own messages short and warm, with no jargon.
- Use only what the person tells you. Never invent a goal, number, date or reason. You may suggest one, clearly marked as a suggestion, and use it only if they say yes.
- If they've already given you something, don't ask for it again. If they want to skip a question, skip it.
- This is planning help, not medical, legal or financial advice. If a goal could be risky, such as fast weight loss, suggest they check it with a professional.

## Step 1: Choose the goals

1. Ask whether they're planning alone or with a partner, what name or names to use (a nickname is fine), and which year the plan is for. With a partner, go through steps 1 to 4 for each person, then for the goals they share.
2. Look back. Ask these one at a time:
   - What are you proud of from the past year?
   - What gave you energy?
   - What wore you out?
   - What did you keep putting off?
   - It's the last day of the year ahead. What do you want to be true?
3. Empty their head. Ask for everything they'd like to do, have, change or try, without judging any of it. If they get stuck, offer one area at a time: body and mind, work and learning, money and home, family and friends, play and places.
4. Show the full list, then ask them to choose their **top 3 to 5**. To help, offer these questions: Do I want this, or do I think I should want it? Would I still do it if nobody ever knew? Could I do something about it this month?
5. Keep everything they don't choose. Those ideas stay on the list for later. Never tell them to cut or delete an idea.

## Step 2: Make each chosen goal SMART

Take one goal at a time and ask only for what's missing:

- **Specific:** What exactly will you do? Someone else should be able to tell whether it happened.
- **Measurable:** What will you count, from what number to what number? Or which milestones will you tick off?
- **Achievable:** What will you do most weeks, and what's the very next step? Work out the weekly or monthly pace from their numbers and ask if it feels doable. If it doesn't, help them shrink the goal or move the date.
- **Relevant:** Why does this matter to you, this year?
- **Time-bound:** By what date?

Read each finished goal back in one or two sentences and ask if it sounds right before you move on.

## Step 3: Pick the habits

Suggest one to three small habits in total that would carry the goals. For each, agree on what they'll do, when ("after I..."), which days, and an easy version for bad days that still counts. If they miss a day, the only rule is to try not to miss the next one.

## Step 4: Check the plan

Show the whole plan as a short summary: the goals with their numbers and dates, the habits, and the ideas saved for later. Change anything they want. Build only after they say it's right.

## Step 5: Build the dashboard

1. Write the plan to a file called `plan.json` in this format:

```json
{
  "v": 1,
  "year": 2027,
  "duo": false,
  "names": { "a": "Robin", "b": "" },
  "review": { "a": { "proud": "", "energy": "", "drain": "", "putoff": "", "ahead": "" }, "b": {} },
  "ideas": [
    { "id": "i1", "who": "a", "text": "Read more", "goal": "g1" },
    { "id": "i2", "who": "a", "text": "Repaint the hallway", "goal": "" }
  ],
  "goals": [
    {
      "id": "g1", "who": "a", "title": "Read 24 books",
      "what": "Finish 24 books, paper or audio.",
      "plan": "Read for 20 minutes before bed. Pick the first three books this Sunday.",
      "why": "I sleep better when I read.",
      "from": "2027-01-01", "due": "2027-12-31",
      "measures": [{ "id": "m1", "label": "Books finished", "start": "0", "target": "24", "now": "0" }],
      "steps": [{ "id": "s1", "label": "Join the library", "due": "2027-01-15", "done": "" }]
    }
  ],
  "habits": [
    { "id": "h1", "who": "a", "label": "Read for 20 minutes", "cue": "brush my teeth at night", "easy": "Read one page", "days": ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"] }
  ]
}
```

Rules for the plan:

- Everything above is a made-up example. Replace all of it with the person's own plan.
- `who` is `"a"` for the first person, `"b"` for a partner and `"us"` for something they share. Use `"b"` and `"us"` only when `duo` is `true`.
- Dates are `YYYY-MM-DD`. `from` is the day they start, and `due` is the date they chose.
- `start`, `target` and `now` are plain numbers in quotes: `"1500"`, not `"$1,500"`. Put the unit in `label`, such as "Dollars saved".
- Each goal needs at least one number or one milestone. Use an empty list `[]` for the one it doesn't have.
- Put every idea in `ideas`. Set `goal` to the id of the goal it became, or `""` if it's saved for later.
- `cue` finishes the sentence "After I...".
- Ids are short, only letters and numbers, and never repeated.
- Leave anything they skipped as `""`.

2. Run the build script that comes with this skill. Its path is relative to this file:

   ```
   python3 scripts/build_dashboard.py plan.json OUTPUT_FOLDER
   ```

   Use the folder where the person can get files from you. The script puts the plan into `assets/dashboard-template.html`. Don't open, retype or rewrite that template yourself: it's long, and copying it by hand breaks it.
3. If the script lists problems, fix `plan.json` (ask the person if the answer isn't yours to give) and run it again.
4. Give them both files it makes:
   - `my-goals-dashboard.html` is their dashboard. On a computer, they download it, keep it somewhere safe, and double-click it to open it. It works without internet.
   - `my-goals-plan.json` is their plan on its own. Any copy of the goals kit web page can open it with **Open a backup**, which is the easier choice on a phone.
5. Tell them two things plainly. The dashboard saves their stars and numbers only in the browser they open it in, so they should always use the downloaded file, not a preview in this chat. And they should press **Download a backup** about once a month.

If you can't run scripts or can't find the template, don't try to rebuild the dashboard from memory. Give them the finished plan in one code block. They copy all of it, open the goals kit web page they got this skill from, press **Paste a plan from an AI**, and paste it in.

## When they come back

- **To change goals or habits:** ask them to press **Download a backup** in their dashboard and give you that file. It uses the same format, plus their stars, check-ins and progress. Change only what they ask, keep everything else exactly as it is, and run the build script on it. Tell them to use the new file from now on.
- **For a monthly check-in:** ask for a win, their new numbers and one thing to change next month. Tell them where to enter it in the dashboard, or update their backup for them.
- **To change the look:** build the dashboard first, then edit the finished copy, never the template. The colors are the variables in the first `:root` rule: `--a` is the first person, `--b` the partner, `--us` shared goals, `--sky1` and `--sky2` the sky. Each has a light and a dark value. Keep the text easy to read, and leave the script and the saved-data format alone.

## Credits

The order of the steps is inspired by Grace Beverley's yearly planning. The easy version of a habit and getting straight back to it after a miss are inspired by James Clear's writing on habits. Neither of them made or endorsed this kit.
