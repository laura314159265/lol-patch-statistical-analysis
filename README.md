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
