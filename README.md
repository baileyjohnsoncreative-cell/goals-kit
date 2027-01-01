# My goals kit

Plan your year in three steps, then track it on your own dashboard. You can do it two ways:

- **[Open the web page](https://baileyjohnsoncreative-cell.github.io/goals-kit/)** and fill it in yourself. There is nothing to install and no account to make.
- **[Build it with your own AI](#build-it-with-your-own-ai)**, which interviews you, sharpens your goals and sets up your dashboard.

1. **Choose your goals.** Look back on the year, empty your head onto a list, then choose your top 3 to 5. The rest stay on your list for later.
2. **Make them SMART.** Five short questions turn each wish into a goal that is specific, measurable, achievable, relevant and time-bound.
3. **Track them on your dashboard.** Give yourself stars for habits, update your numbers, do a monthly check-in, and watch yourself climb the mountain.

It works for one person, or for you and a partner.

![A made-up example of the dashboard, with two climbers on two mountains](example.png)

## Use the web page

Open [the page](https://baileyjohnsoncreative-cell.github.io/goals-kit/) and press **Start my plan**. To look around first, press **See a finished example**.

Want your own copy? Click `index.html` in the file list above, press the download button, then double-click the downloaded file. It works without internet.

**On an iPhone, iPad or Mac:** in Safari, tap Share, choose Add to Home Screen (or Add to Dock), and always start from that icon. Otherwise Safari can clear your answers if you go about a week without using the page.

## Build it with your own AI

Your AI asks you questions one at a time. Plan on 30 to 60 minutes.

### Claude

Skills work on every Claude plan, including Free.

1. **[Download the skill](https://github.com/baileyjohnsoncreative-cell/goals-kit/raw/main/goals-kit-skill.zip).** Leave it as a ZIP file. If your computer opens it into a folder, zip that folder again.
2. On a computer, open [claude.ai](https://claude.ai) and go to **Settings**, then **Capabilities**. Make sure **code execution** is on. It may be called "Create and edit files".
3. Click **Plugins** in the sidebar, then **Add**, then **Upload plugin**, and choose the ZIP. If your sidebar says **Customize** instead, go to **Customize**, then **Skills**, press **+**, then **Create skill**, then **Upload a skill**.
4. Start a new chat and type: **Use the goals-kit skill to help me plan my year.**
5. At the end, download **my-goals-dashboard.html**, keep it somewhere safe, and double-click it to open your dashboard.

On a phone, download **my-goals-plan.json** instead, open [the web page](https://baileyjohnsoncreative-cell.github.io/goals-kit/), and press **Open a backup**.

Menus change now and then. If yours look different, see [Claude's own guide](https://support.claude.com/en/articles/12512180-use-skills-in-claude).

### ChatGPT, Grok, Gemini and other AIs

1. Open **[the prompt](https://github.com/baileyjohnsoncreative-cell/goals-kit/raw/main/prompt-for-any-ai.txt)**, select all of it and copy it.
2. Paste it into a new chat and answer the questions.
3. At the end, your AI gives you your plan in a box. Copy all of it.
4. Open [the web page](https://baileyjohnsoncreative-cell.github.io/goals-kit/), press **Paste a plan from an AI**, paste it in, and press **Open this plan**.

These AIs do the interview and the SMART goals, and the web page is your dashboard. The skill file is made for Claude. Some other AIs can load skills too, but this one hasn't been tested there, so use the prompt.

### Make it look like yours

Once you have your dashboard file, ask your AI to change it. For example: "Change the colors in my dashboard to greens and keep everything else the same." Save your old file until you've checked the new one. You're welcome to download this kit, change it and make it your own.

## Your answers are private

- **If you use an AI,** your answers go to that AI company under your own account and its privacy settings. Leave out anything you wouldn't want to share with it. The points below are about the dashboard.
- What you type is saved only in your own browser, on your own device. The dashboard never sends it to the person who shared this with you, or to anyone else.
- That also means nobody can recover it for you. Press **Download a backup** about once a month.
- To move to another device, open your backup file there with **Open a backup**.
- Anyone who uses the same browser on your device can see your plan.

## Where the ideas come from

The order of the steps is inspired by [Grace Beverley's yearly planning episode](https://shows.acast.com/working-hard-hardly-working/episodes/ep-118-plan-with-me-for-2025-a-step-by-step-framework-for-ac). The star chart, easy habits and getting back on track after a miss are inspired by [James Clear's writing on habits](https://jamesclear.com/habit-tracker). The wording is original, and neither of them made or endorsed this kit.

The fonts are Gabarito and Figtree, used under the SIL Open Font License (see `FONT-LICENSES.txt`).

## What's in this folder

- `index.html`: the web page and dashboard
- `goals-kit-skill.zip`: the skill to add to Claude
- `skill/goals-kit`: the same skill unzipped, so you can read what it does first
- `prompt-for-any-ai.txt`: the prompt for other AIs
