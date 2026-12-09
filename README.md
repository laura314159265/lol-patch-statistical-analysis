# Patch as a Natural Experiment: Statistical Evaluation of Game Design Changes

## Research Question
Did a specific game patch significantly change player behavior (surrender rate, game duration), after controlling for rank bracket, position, and data quality issues?

## Why This Matters
This project treats a product patch as a natural A/B test. The methodology is directly transferable to evaluating any product change in industry: how to prove whether a change actually worked using observational data, while dealing with confounders and dirty data.

## Data Source
- Riot Games API (Match-V5)
- Matches pulled from before and after a specific patch
- Rank brackets: Gold and Diamond (for subgroup comparison)

## Statistical Methods (mapped to course syllabus)
- Descriptive Statistics: distributions, outliers, missing values
- Point Estimators & Confidence Intervals: surrender rate and game duration estimates
- Hypothesis Testing: two-proportion z-test (surrender rate), Mann-Whitney U (game duration)
- Regression: logistic regression controlling for rank, position, and duration
- Robustness Checks: conclusions before vs. after outlier removal

## Repository Structure
(To be filled as the project develops)

## How to Reproduce
(To be filled after data collection script is ready)

## Status
Project setup phase — data collection starting soon.

## Specific Design Decisions

### Treatment (the "patch")
January 2027 on-hit / item system overhaul (Terminus, Wit's End, BotRK changes,
new items, Kleptomancy return). Exact patch number to be confirmed via `gameVersion`
once live.

### Comparison groups
- **Before**: matches from the last full patch before the treatment patch.
- **After**: matches from the first full patch after the treatment patch (allow
  a short buffer to exclude patch-day instability).

### Rank brackets
- **Gold** (large sample, representative)
- **Diamond** (subgroup comparison, different behavioral dynamics)

### Primary outcomes
1. **Surrender rate** (`gameEndedInSurrender`) — binary, compared with a two-proportion z-test.
2. **Game duration** (`gameDuration`) — continuous, right-skewed, compared with Mann-Whitney U.

### Controls / regression
Logistic regression: `surrender ~ patch + rank_bracket + team_position + game_duration`
(to be refined after data exploration).

## Data Collection Plan
- Riot API Match-V5, EUW region (closest to you; consistent player base).
- Development key limits: 20 req/s, 100 req/2min . Pull in **small batches**
  and store raw JSON locally in `data/raw/` (never committed to GitHub).
- Target sample: **~150–200 matches per group per rank bracket** (enough for
  stable proportions and nonparametric tests; adjust after a pilot pull).
- Pull order: get match IDs by PUUID (from a small set of seed players or the
  league-entries endpoint), then fetch match details one by one.
