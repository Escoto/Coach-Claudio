---
myst:
  html_meta:
    description: &text "Evidence-based training for endurance, strength and hybrid athletes: load, recovery, nutrition, injury prevention and the research behind it."
og:description: *text
---
```{title} Coach Claudio Library
```

# Training rules with the *evidence attached.*

```{container} hero-lede
Coaching based on real research.
```

```{raw} html
<button type="button" class="hero-search search-button__button pst-js-only">
  <i class="fa-solid fa-magnifying-glass" aria-hidden="true"></i>
  <span>Search: Progressive Overload / VO2MAX / Sleep</span>
</button>
```

`````{container} hero-example
Readiness check

Am I ready for today's threshold session?

````{container} hero-check
[Readiness](#thresholds.readiness) **72** *60-80: go*

```{raw} html
<div class="gauge"><input class="pst-js-only" type="range" min="0" max="100" step="1" value="72" aria-label="Readiness"><div aria-hidden="true"><i style="flex:40"></i><i style="flex:20"></i><i class=on style="flex:20"></i><i style="flex:20"></i><b style="left:72%"></b></div><span style="left:0%">0</span><span style="left:40%">40</span><span style="left:60%">60</span><span style="left:80%">80</span><span style="left:100%">100</span></div>
```
````

````{container} hero-check
[Load ratio](#thresholds.acwr) **1.10** *0.8-1.3: on target*

```{raw} html
<div class="gauge"><input class="pst-js-only" type="range" min="0" max="2" step="0.05" value="1.1" aria-label="Load ratio"><div aria-hidden="true"><i style="flex:40"></i><i class=on style="flex:25"></i><i style="flex:10"></i><i style="flex:25"></i><b style="left:55%"></b></div><span style="left:0%">0</span><span style="left:40%">0.8</span><span style="left:65%">1.3</span><span style="left:75%">1.5</span><span style="left:100%">2</span></div>
```
````

```{container} hero-verdict
**Execute** *Do the session as planned.*
```

Pain or illness? Then [Safety](safety.md) decides, not the numbers.

```{raw} html
<script src="_static/readiness.js" defer></script>
```
`````

## Your AI Training Coach

```{container} project-lede
Coach Claudio is an open project that helps AI assistants (LLMs), such as Claude Code and Codex, plan your training. The assistant reads your fitness data and follows the rules in this library.
```

```{container} project-steps
1. **Share your fitness data**\
   Connect Garmin, import a CSV file, or describe your training in your own words.
2. **Coach Claudio checks it**\
   It compares your recovery and training load with the limits in the library.
3. **Get a plan that fits you**\
   Plan your week, review your sessions, and ask why.
```

**YOUR DATA IS YOURS.** Your athlete profile, training plans and Coach Claudio reviews are saved on your computer, and **we NEVER see them**. Only the AI assistant you choose processes what it reads, under its own privacy terms.

[Set up Coach Claudio on GitHub](https://github.com/Escoto/Coach-Claudio#readme)

## The Knowledge Library

How do you train? The pages for you stay bright.

```{raw} html
<div class="who" role="radiogroup" aria-label="Show the pages for">
  <input type="radio" name="who" id="who-all" checked><label for="who-all">All</label>
  <input type="radio" name="who" id="who-endurance"><label for="who-endurance">Endurance</label>
  <input type="radio" name="who" id="who-strength"><label for="who-strength">Strength</label>
  <input type="radio" name="who" id="who-hybrid"><label for="who-hybrid">Hybrid</label>
</div>
```

`````{container} library-training
[Training](training/index.md)

````{container} library-groups
```{container} library-group for-endurance for-strength for-hybrid
General

- [Thresholds & Guardrails](training/thresholds.md)\
  The limits for load, readiness and recovery.\
  *{{ thresholds }}*
- [Periodization](training/periodization.md)\
  Build weeks, deloads and the return after a break.\
  *{{ periodization }}*
```

```{container} library-group for-strength for-hybrid
Strength

- [Strength Basics](training/strength.md)\
  The basics, and how hard a set should be.\
  *{{ strength }}*
- [Goals](training/strength-goals.md)\
  Muscle, strength or power.\
  *{{ strength_goals }}*
- [Reps, Load, Tempo & Rest](training/strength-sets.md)\
  How to choose what you do in a set.\
  *{{ strength_sets }}*
```

```{container} library-group for-endurance for-hybrid
Endurance

- [Endurance Basics](training/endurance.md)\
  For runners, cyclists, triathletes and swimmers.\
  *{{ endurance }}*
- [Intensity Zones](training/intensity-zones.md)\
  How much easy work, and how much hard work.\
  *{{ intensity_zones }}*
```

```{container} library-group for-hybrid
Hybrid

- [Strength and Endurance Together](training/hybrid.md)\
  How to combine lifting with endurance work.\
  *{{ hybrid }}*
```
````
`````

```{container} library-tiles
- [Safety](safety.md)\
  Signs that stop a session.

  [Red flags](safety.md) · [Yellow flags](#injury-prevention.yellow-flags)
- [Recovery](recovery/index.md)\
  When to push and when to rest.

  [HRV](#recovery-monitoring.hrv) · [Readiness](#recovery-monitoring.readiness) · [Sleep](#recovery-monitoring.sleep) · [Workload](#recovery-monitoring.acwr) · [Deload](#recovery-monitoring.deload-triggers)
- [Nutrition](nutrition/index.md)\
  Eat enough for the work.

  [Fueling](#nutrition.fueling) · [Events](#nutrition.event-nutrition) · [Weight](#nutrition.weight)
- [Injury](injury/index.md)\
  Catch problems early.

  [Load safety](#injury-prevention.load-management) · [Yellow flags](#injury-prevention.yellow-flags)
```

## Where Our Papers Come From

We are looking for research papers all over the internet, open archives and journals:

````{container} source-groups
```{container} source-group
Medical library

- [PubMed](https://pubmed.ncbi.nlm.nih.gov/)\
  The catalogue where we search
- [PubMed Central](https://pmc.ncbi.nlm.nih.gov/)\
  Free full papers. Most of ours come from here.
```

```{container} source-group
Open journals

- [PLOS](https://plos.org/)\
  Such as PLOS One
- [Frontiers](https://www.frontiersin.org/)\
  Such as Frontiers in Physiology
```

```{container} source-group
Early versions

- [SportRxiv](https://sportrxiv.org/)\
  Sport and exercise studies
- [OSF](https://osf.io/)\
  Open research platform
```

```{container} source-group
National archives

- [HAL](https://hal.science/)\
  France
- [NVA](https://nva.sikt.no/)\
  Norway
```

```{container} source-group
Universities

- [Groningen](https://research.rug.nl/)\
  The Netherlands
- [Granada](https://digibug.ugr.es/)\
  Spain
- [Jyväskylä](https://jyx.jyu.fi/)\
  Finland
```
````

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
