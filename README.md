# Coach Claudio

A training coach for AI agents such as Claude Code and Codex. Works for triathletes, runners, cyclists, bodybuilders, and any endurance or strength athlete. Provides weekly planning, session review, and training analysis — driven by your data.

This repository is only the coach. It contains instructions, training knowledge and templates. Its only code builds and checks the library website. It reads Garmin data through the [garmin-connect skill](https://github.com/Escoto/python-garminconnect-skill), a separate project.

## Quick start

You need Git, and [Claude Code](https://code.claude.com/docs) or Codex.

```bash
git clone https://github.com/Escoto/Coach-Claudio.git
cd Coach-Claudio
claude
```

For Codex, open the same folder in Codex. Then follow [How to use](#how-to-use).

## Garmin setup

Coach reads Garmin Connect through the [garmin-connect plugin](https://github.com/Escoto/python-garminconnect-skill). Its access is read-only. This project declares the plugin in `.claude/settings.json`, so Claude Code offers to install it when you trust this folder. To install it yourself:

```text
claude plugin marketplace add Escoto/python-garminconnect-skill
claude plugin install garmin-connect@python-garminconnect-skill
```

For Codex, see the plugin README. Then ask Coach to check Garmin access. The plugin's setup skill gives you each step. You sign in to Garmin once, in your own terminal. To update the plugin, see its README.

## Folders

Your data is in your home folder, not in this repository:

| Folder | Contents | Used by | If you delete it |
|---|---|---|---|
| `~/.coach-claudio` | Your profile, plans, reviews, CSV imports and plan pages. Private | Coach | You lose your records. Make a backup of this folder |
| `~/.garminconnect` | Your Garmin login. Secret | garmin-connect plugin | You sign in again |
| `~/.garminconnect-venv` | The software that reads Garmin data. No personal data | garmin-connect plugin | You do the setup again |

Windows and Ubuntu in WSL have different home folders. Run Coach, the Garmin setup and the sign-in on the same system.

The AI assistant sends the data that it reads to its model. Use only data you agree to share.

## Skills

| Command | What it does |
|---------|-------------|
| `/onboard` | Conversational intake to build your athlete profile (goals, availability, fitness, injuries). Run this first. |
| `/plan-week` | Generates a Monday-Sunday training plan with readiness gates, intensity targets, and progression guardrails. |
| `/review-session` | Deep analysis of a single training session — plan vs execution, intensity zones, coaching observations. |
| `/review-week` | Full weekly summary — volume, recovery trends, execution vs plan, flags, and a primer for next week. |
| `/visualize-plan` | Shows a saved weekly plan as an HTML page with a 7-day strip and day cards. |

## How to use

Download the repo and open it in Claude Code or Codex (see [Quick start](#quick-start)). Then:

1. **Set up your profile.** Run `/onboard`. Coach Claudio helps you create your athlete profile.
2. **Plan your week.** Run `/plan-week` to plan your next week of training.
3. **Review your training.** Ask "Review today's workout" or "Review yesterday's workout". If you connected Garmin, Coach gets the data itself. If not, put a CSV file in `~/.coach-claudio/imports/` or describe the workout. Save an Excel file as CSV first.

In Codex, ask for the task in your own words, for example "Onboard me" or "Plan my next week".

## Data Sources

Coach Claudio works with whatever data you have:

Use Garmin Connect through the garmin-connect plugin (see [Garmin setup](#garmin-setup)),
a CSV file in `~/.coach-claudio/imports/`, or a manual description. See the
[CSV guide](templates/csv-import-guide.md). Coach fetches Garmin data fresh for each
task and does not store it. It saves only the profile, plans and reviews that you
approve, and the plan pages, in `~/.coach-claudio/`. Keep credentials outside the project.

## Directory Structure

```
Coach-Claudio/
  AGENTS.md              # Coaching persona and instructions for every agent
  CLAUDE.md              # Imports AGENTS.md for Claude Code
  coach-knowledge/       # Training knowledge, one card for each idea
    index.md             # The index for Sphinx build
    safety.md            # Signs that stop a session
    training/ recovery/ nutrition/ injury/   # Shelves: index, topic pages, cards/
    research/            # Evidence and papers
  coach-site/            # Website files for Sphinx
    conf.py              # Settings for the library website
  skills/                # Coaching skills, shared by every agent
  .claude/skills/        # Pointer files so Claude Code finds the skills
  .agents/skills/        # Pointer files so Codex finds the skills
  templates/             # Output format references and CSV guide
```


## Knowledge Base

The `coach-knowledge/` directory is a library of Markdown cards, one idea in each card. Coach searches the files directly. The same files build the [library website](https://coach-claudio.com/) with [Sphinx](https://www.sphinx-doc.org/) on each push to `main`. Start at the [home page](coach-knowledge/index.md).

To preview the website on your computer (Linux, macOS or WSL):

```bash
python3 -m venv .venv
.venv/bin/pip install -r coach-site/requirements.txt
.venv/bin/sphinx-build -W -c coach-site coach-knowledge coach-site/_build/html
```

Then open `coach-site/_build/html/index.html`. Run `make test` after you change a card.

## Customization

- **Athlete profile:** Run `/onboard` again to update any section
- **Data source:** Garmin Connect through the garmin-connect plugin, declared in `.claude/settings.json`
- **Model:** Set your preferred Claude model in `.claude/settings.json`

## License

This project is licensed under the [GNU General Public License v3.0](LICENSE).

## Version

v0.3.0
