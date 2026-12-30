---
myst:
  html_meta:
    description: &text "Evidence-based training for endurance, strength and hybrid athletes: load, recovery, nutrition, injury prevention and the research behind it."
og:description: *text
---
```{title} Coach Claudio Library
```

# Training rules with the *evidence attached*.

```{container} hero-lede
**Coaching based on real research.** Coach Claudio is an open project that helps AI assistants, such as Claude Code and Codex, plan your training.
```

```{container} hero-actions
[Set up on GitHub](https://github.com/Escoto/Coach-Claudio#readme) [Explore the library](#library)
```

````{container} hero-rule
```{container} rule-card
How many sets a week build muscle?

**5-10 sets** for each muscle give the most gain for each set.

[Read the rule](#strength-sets.weekly-sets)
```

```{container} rule-paper
[Pelland et al., 2026](research/sources/pmid-41343037.md)

Review of 67 studies with 2,058 people. The evidence for the exact numbers is limited.
```
````

## How It Works

```{container} project-steps
1. **Share your fitness data**\
   Connect Garmin, import a CSV file, or describe your training in your own words.
2. **Coach Claudio checks it**\
   It compares your recovery and training load with the limits in the library.
3. **Get a plan that fits you**\
   Plan your week, review your sessions, and ask why.
```

## Try a Readiness Check

Move the sliders to see how two numbers change the advice. Coach Claudio uses the same limits.

`````{container} readiness-check
Am I ready for today's threshold session?

````{container} check-row
[Readiness](#thresholds.readiness) **72** *60-80: go*

```{raw} html
<div class="gauge"><input class="pst-js-only" type="range" min="0" max="100" step="1" value="72" aria-label="Readiness"><div aria-hidden="true"><i style="flex:40"></i><i style="flex:20"></i><i class=on style="flex:20"></i><i style="flex:20"></i><b style="left:72%"></b></div><span style="left:0%">0</span><span style="left:40%">40</span><span style="left:60%">60</span><span style="left:80%">80</span><span style="left:100%">100</span></div>
```
````

````{container} check-row
[Load ratio](#thresholds.acwr) **1.10** *0.8-1.3: on target*

```{raw} html
<div class="gauge"><input class="pst-js-only" type="range" min="0" max="2" step="0.05" value="1.1" aria-label="Load ratio"><div aria-hidden="true"><i style="flex:40"></i><i class=on style="flex:25"></i><i style="flex:10"></i><i style="flex:25"></i><b style="left:55%"></b></div><span style="left:0%">0</span><span style="left:40%">0.8</span><span style="left:65%">1.3</span><span style="left:75%">1.5</span><span style="left:100%">2</span></div>
```
````

```{container} check-verdict
**Execute** *Do the session as planned.*
```

Pain or illness? Then [Safety](safety.md) decides, not the numbers.

```{raw} html
<script src="_static/readiness.js" defer></script>
```
`````

## Your Data Is Yours

Your athlete profile, training plans and Coach Claudio reviews are saved on your computer, and **we NEVER see them**.

Only the AI assistant you choose processes what it reads, under its own privacy terms.

(library)=
## The Knowledge Library

Choose how you train to see only the pages for you.

```{raw} html
<div class="library-tools">
  <div class="who" role="radiogroup" aria-label="Show the pages for">
    <input type="radio" name="who" id="who-all" checked><label for="who-all">All</label>
    <input type="radio" name="who" id="who-endurance"><label for="who-endurance">Endurance</label>
    <input type="radio" name="who" id="who-strength"><label for="who-strength">Strength</label>
    <input type="radio" name="who" id="who-hybrid"><label for="who-hybrid">Hybrid</label>
  </div>
  <button type="button" class="library-search search-button__button pst-js-only">
    <i class="fa-solid fa-magnifying-glass" aria-hidden="true"></i>
    <span>Search: Progressive Overload / VO2MAX / Sleep</span>
  </button>
</div>
```

````{container} library-cards
```{container} library-group
- [Thresholds & Guardrails](training/thresholds.md)\
  The limits for load, readiness and recovery.\
  *{{ thresholds }}*
- [Periodization](training/periodization.md)\
  Build weeks, deloads and the return after a break.\
  *{{ periodization }}*
```

```{container} library-group for-strength
- [Strength Basics](training/strength.md)\
  The basics, and how hard a set should be.\
  *{{ strength }}*
- [Strength Goals](training/strength-goals.md)\
  Muscle, strength or power.\
  *{{ strength_goals }}*
- [Reps, Load, Tempo & Rest](training/strength-sets.md)\
  How to choose what you do in a set.\
  *{{ strength_sets }}*
```

```{container} library-group for-endurance
- [Endurance Basics](training/endurance.md)\
  For runners, cyclists, triathletes and swimmers.\
  *{{ endurance }}*
- [Intensity Zones](training/intensity-zones.md)\
  How much easy work, and how much hard work.\
  *{{ intensity_zones }}*
```

```{container} library-group for-hybrid
- [Strength and Endurance Together](training/hybrid.md)\
  How to combine lifting with endurance work.\
  *{{ hybrid }}*
```

```{container} library-group
- [Safety](safety.md)\
  Signs that stop a session.\
  *1 card*
- [Recovery](recovery/index.md)\
  HRV, readiness, sleep, workload and deloads.\
  *{{ recovery_monitoring }}*
- [Nutrition](nutrition/index.md)\
  Fueling, event nutrition and weight.\
  *{{ nutrition }}*
- [Injury](injury/index.md)\
  Load safety, and early signs of a problem.\
  *{{ injury_prevention }}*
```
````

## Where Our Papers Come From

```{container} sources
- [PubMed](https://pubmed.ncbi.nlm.nih.gov/)
- [PubMed Central](https://pmc.ncbi.nlm.nih.gov/)
- [PLOS](https://plos.org/)
- [Frontiers](https://www.frontiersin.org/)
- [SportRxiv](https://sportrxiv.org/)
- [OSF](https://osf.io/)
- [HAL](https://hal.science/)
- [NVA](https://nva.sikt.no/)
- [University of Groningen](https://research.rug.nl/)
- [University of Granada](https://digibug.ugr.es/)
- [University of Jyväskylä](https://jyx.jyu.fi/)
```

We thank the authors, the archives and the journals that make this research free to read. They do not review or endorse this library. Each paper has its own page with a link to the original, under [Research](research/index.md).

```{toctree}
:maxdepth: 1
:hidden:

Safety <safety>
training/index
recovery/index
nutrition/index
injury/index
research/index
```
