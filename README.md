# Coach Claudio

A training coach for AI agents such as Claude Code and Codex. Works for triathletes, runners, cyclists, bodybuilders, and any endurance or strength athlete. Provides weekly planning, session review, and training analysis — driven by your data.

This repository is only the coach. It contains instructions, training knowledge and templates, and no code. It reads Garmin data through the [garmin-connect skill](https://github.com/Escoto/python-garminconnect-skill), a separate project.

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

## Setup in Ubuntu 24.04 on WSL

Use Make, Git and Claude Code in Ubuntu. The status line uses jq.
Run these commands in Bash.

```bash
cd path/to/Coach-Claudio
umask 077
install -d -m 700 ~/.coach-claudio ~/.coach-claudio/imports
make test
```

Keep your profile, imports, plans and reviews in `~/.coach-claudio/`.
In Windows Explorer, use `\\wsl.localhost\Ubuntu-24.04\home\<linux-user>\.coach-claudio`.
Use your Ubuntu user name. Run Claude Code in WSL for the same home directory.
The profile is `athlete-profile.md`. The files in `plans/` and `reviews/` use
the Monday date as the file name, for example `2026-04-06.md`.
Claude Code can send data that it reads to the model. Use only data you agree to share.
Git ignore rules do not protect files that Git already tracks.
Check `git status --short`. Stage only named code files before you use `make push`.

## Copy old files if necessary

Run this block from the project directory after setup. It keeps the originals.
It copies old folders and CSV files to a new private backup with their paths.

```bash
backup=$(mktemp -d "$HOME/.coach-claudio/legacy.XXXXXXXX") && (
  for dir in .claude/memory athlete_plan; do
    if [ -d "$dir" ]; then cp -R --parents "$dir" "$backup/"; fi
  done
  find . -path ./.git -prune -o -type f -iname '*.csv' -exec cp --parents -t "$backup" -- {} +
  echo "$backup"
)
```

Copy selected CSV files from the backup to `imports/`. Use /onboard to check
and approve your old profile. Check the dates in each old plan and log.
For each week, select one review from the log or ledger. Ask Claude to preview
each selected record and save it with your approval for the correct Monday.

## First session test

Use a separate temporary home for the sample. This can require a new Claude sign-in.
Run this block in the same Bash window. The subshell restores your usual home on exit.

```bash
(
  set -e
  HOME=$(mktemp -d)
  export HOME
  mkdir -p "$HOME/.coach-claudio/imports"
  printf 'date,type,duration_min,distance_km,rpe\n2026-04-07,run,30,5,4\n' > "$HOME/.coach-claudio/imports/sample.csv"
  claude
)
```

1. Run `/onboard`. Use a sample runner with one year of experience.
   Select general fitness, three 30-minute runs per week, outdoor routes,
   CSV only, no injuries, good sleep and low stress. Answer the other questions.
   Check the profile. Say "I approve creation of this profile."
2. Run `/plan-week 2026-04-06`. Ask for a sample plan for April 6 to 12 with
   an easy run on Tuesday. Give a sample energy score of 4 out of 5.
   Check all seven days. Say "I approve creation of this plan."
3. Run `/review-session 2026-04-07`. Select sample.csv. Check the 30-minute
   run against Tuesday. The session review stays in the conversation.
4. Run `/review-week 2026-04-06`. Select sample.csv. Confirm one run and no
   other sessions. Answer the rating questions. Check the dates and total.
   Say "I approve creation of this review."
5. Run `/review-week 2026-04-06` again. Decline replacement. Check that the
   original review remains. Exit Claude with `/exit`. The temporary files remain
   in the temporary directory. For real training, run `claude` again and start
   with `/onboard`. Use your own data and dates.

## Skills

| Command | What it does |
|---------|-------------|
| `/onboard` | Conversational intake to build your athlete profile (goals, availability, fitness, injuries). Run this first. See [[onboard]]. |
| `/plan-week` | Generates a Monday-Sunday training plan with [[readiness gates\|readiness gates]], [[intensity-zones\|intensity targets]], and [[periodization\|progression guardrails]]. See [[plan-week]]. |
| `/review-session` | Deep analysis of a single training session — plan vs execution, [[intensity-zones\|intensity zones]], coaching observations. See [[review-session]]. |
| `/review-week` | Full weekly summary — volume, [[recovery-monitoring\|recovery trends]], execution vs plan, flags, and a primer for next week. See [[review-week]]. |
| `/visualize-plan` | Shows a saved weekly plan as an HTML page with a 7-day strip and day cards. |

Two more skills maintain the [knowledge base](#knowledge-base): `/research-finder` finds research papers for a topic, and `/knowledge-builder` updates the knowledge files from them.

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
  coach-knowledge/       # Training science knowledge base (Obsidian-compatible)
    index.md            # Map of Content
    thresholds.md        # All hard numerical guardrails
    periodization.md     # Mesocycles, progression, session sequencing
    recovery-monitoring.md # HRV, readiness, sleep, ACWR, deload triggers
    intensity-zones.md   # Zone models, RPE scales, polarized distribution
    sport-adaptations.md # Endurance, strength, hybrid guidance
    injury-prevention.md # Load management, red/yellow flags
    nutrition.md         # Fueling, event nutrition, weight management
  skills/                # Coaching and research skills, shared by every agent
  .claude/skills/        # Pointer files so Claude Code finds the skills
  .agents/skills/        # Pointer files so Codex finds the skills
  templates/             # Output format references and CSV guide
```


## Knowledge Base

The `coach-knowledge/` directory contains training science, recovery protocols, and sport-specific guidance as individual Markdown files with Obsidian-compatible linking. Open the [knowledge index](coach-knowledge/index.md) for a map of all topics. You can browse and extend this knowledge base using [Obsidian](https://obsidian.md) if desired.

| Knowledge File | Covers |
|---------------|--------|
| [[thresholds]] | All hard numerical guardrails (single source of truth) |
| [[periodization]] | Mesocycles, progression, session sequencing, readiness gates |
| [[recovery-monitoring]] | HRV, readiness, sleep, ACWR, deload triggers |
| [[intensity-zones]] | Zone models, RPE scales, cardiac drift, recovery estimation |
| [[sport-adaptations]] | Endurance, strength, hybrid athlete guidance |
| [[injury-prevention]] | Load management, red/yellow flags |
| [[nutrition]] | Fueling, event nutrition, weight management |

## Customization

- **Athlete profile:** Run [[onboard|/onboard]] again to update any section
- **Data source:** Garmin Connect through the garmin-connect plugin, declared in `.claude/settings.json`
- **Model:** Set your preferred Claude model in `.claude/settings.json`

## License

This project is licensed under the [GNU General Public License v3.0](LICENSE).

## Version

v0.2.1
