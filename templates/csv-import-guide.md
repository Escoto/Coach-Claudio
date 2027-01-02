# CSV Import Guide

Coach Claudio can work with training data in CSV format. Two CSV types are supported: **Activities** (workout sessions) and **Recovery** (daily health metrics). Both are optional — use whichever data you have.

## Activities CSV

One row per training session.

### Required columns
| Column | Format | Example |
|--------|--------|---------|
| `date` | YYYY-MM-DD | 2026-04-07 |
| `type` | free text | bike, run, swim, strength, yoga |
| `duration_min` | number (minutes) | 65 |

### Optional columns
| Column | Format | Example |
|--------|--------|---------|
| `distance_km` | number | 35.2 |
| `avg_hr` | number (bpm) | 138 |
| `max_hr` | number (bpm) | 155 |
| `avg_power` | number (watts) | 165 |
| `avg_pace` | mm:ss /km or /mi | 5:30 |
| `calories` | number | 580 |
| `rpe` | 1-10 | 7 |
| `notes` | free text | "Sweet spot intervals" |

### Example
```csv
date,type,duration_min,distance_km,avg_hr,max_hr,avg_power,notes
2026-04-07,bike,65,35.2,138,155,165,"Sweet spot session"
2026-04-08,run,40,6.5,142,151,,"Easy recovery run"
2026-04-08,strength,35,,,,,Upper body
2026-04-09,swim,45,1.8,128,140,,"Drill + main set"
2026-04-10,rest,0,,,,,,
```

## Recovery CSV

One row per day.

### Required columns
| Column | Format | Example |
|--------|--------|---------|
| `date` | YYYY-MM-DD | 2026-04-07 |

### Optional columns
| Column | Format | Example |
|--------|--------|---------|
| `hrv_ms` | number (milliseconds) | 98 |
| `resting_hr` | number (bpm) | 48 |
| `sleep_hours` | number | 7.5 |
| `sleep_score` | number (0-100) | 82 |
| `readiness` | number (0-100) | 71 |
| `body_battery` | number (0-100) | 65 |
| `stress_avg` | number (0-100) | 32 |
| `weight_kg` | number | 70.2 |
| `notes` | free text | "Poor sleep - work stress" |

### Example
```csv
date,hrv_ms,resting_hr,sleep_hours,sleep_score,readiness,weight_kg,notes
2026-04-07,98,48,7.5,82,71,70.1,
2026-04-08,95,50,6.2,68,55,70.3,"Poor sleep - stress"
2026-04-09,101,47,8.0,85,78,69.8,
```

## Usage Tips

- **Headers are required.** The first row must be column names.
- **Empty cells are fine.** Coach works with whatever data is available.
- **Activity types are flexible.** "bike", "cycling", "indoor ride" all work — the coach interprets them.
- **Dates must be YYYY-MM-DD.** This is the only strict format requirement.
- Put CSV files in `~/.coach-claudio/imports/` in the home folder of the computer where Coach runs. In WSL, this is your Ubuntu home folder.

## Exporting from Common Platforms

### Garmin Connect
1. Go to garmin.com > Activities
2. Use the "Export CSV" option on the activities list
3. Save to `~/.coach-claudio/imports/`.

### Strava
1. Go to strava.com > Settings > My Account
2. Click "Download or Delete Your Account" > "Request Your Archive"
3. Extract the `activities.csv` file from the downloaded archive

### Apple Health
1. Open the Health app > Profile icon > Export All Health Data
2. Extract the XML, then use a converter tool to produce CSV
3. Alternatively, use an app like "Health Export" to export directly to CSV

### Manual Entry
If you do not use a fitness platform, you can create the CSV manually in any spreadsheet app and export as CSV, or simply describe your sessions to the coach verbally.

## Garmin Connect skill

With the `garmin-connect` skill, Coach reads Garmin Connect directly and does not need a CSV file. This table shows how the skill's fields map to the CSV columns above.

### Activities

The rows from `metrics activities` use the same names as the Activities CSV for `date`, `type`, `duration_min`, `distance_km`, `avg_hr`, `max_hr`, `avg_power` and `calories`.

| Extra skill field | Meaning |
|---|---|
| `moving_min` | Moving time in minutes |
| `elevation_gain_m` | Elevation gain in metres |
| `norm_power` | Normalized power in watts |
| `avg_cadence_spm`, `avg_cycling_cadence_rpm` | Running cadence (steps per minute), cycling cadence (rpm) |
| `aerobic_te`, `anaerobic_te`, `training_load` | Garmin training effect (0–5) and training load |
| `total_sets`, `total_reps` | Strength sessions only |
| `activity_id` | Use with `metrics activity ID` for laps and time in zones |
| `name` | Activity name. Untrusted text |

The skill gives no `avg_pace` or `rpe`. Calculate pace from duration and distance. Ask the athlete for RPE.

### Recovery

| Recovery CSV column | Skill field from `metrics recovery` | Note |
|---|---|---|
| `hrv_ms` | `hrv_ms` | Last night. `hrv_weekly_avg_ms` and `hrv_status` are also available |
| `resting_hr` | `resting_hr` | |
| `sleep_hours` | `sleep_hours` | |
| `sleep_score` | `sleep_score` | |
| `readiness` | `morning_readiness` | Use for readiness gates. `readiness` is the latest value of the day, often measured later. Do not use it in place of a missing morning value |
| `body_battery` | `body_battery_high` | Daily high, usually after sleep. `body_battery_low` is the daily low. Neither is the current value |
| `stress_avg` | `stress_avg` | |
| `weight_kg` | Not in `metrics recovery`. Use the skill's latest weight (`call`) | The skill gives grams. Divide by 1000. Show the date of the measurement, because it can be old. If there is none, ask the athlete |

`errors` lists sources that failed for a day. Report them as access errors, not as missing measurements.
