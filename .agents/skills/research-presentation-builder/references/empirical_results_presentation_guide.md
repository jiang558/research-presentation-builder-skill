# Empirical Results Presentation Guide

## General Rules

- Start with the research question, treatment/main independent variable, and outcome.
- Show what the coefficient or comparison means before discussing controls.
- Prefer visual summaries in the main deck and full tables in backup.
- Use cautious wording unless the design supports causality.
- Preserve coefficients, signs, p-values, confidence intervals, model numbers, sample sizes, fixed effects, and controls exactly when provided.

## Descriptive Statistics

Audience needs to know sample size, key variables, distributions, and whether values are plausible.

Best visuals: compact summary table, histogram, density plot, missingness chart.

Move variable definitions and long descriptive tables to backup.

## Balance Table

Audience needs to know whether groups are comparable before treatment or intervention.

Best visuals: standardized mean difference plot or compact table with highlighted imbalances.

Safe wording: "The groups are similar across most observed characteristics, although differences remain for X."

Unsafe wording: "This proves there is no selection bias."

## Baseline Regression

Audience needs to know the dependent variable, treatment/main variable, sign, magnitude, significance, and specification logic.

Best visuals: coefficient plot with confidence intervals or simplified regression table.

Safe wording: "The estimates suggest a positive association between the treatment and the outcome after controlling for observed customer characteristics and month fixed effects."

Unsafe wording: "This proves that the treatment caused the outcome."

## Fixed Effects Model

Explain what variation identifies the estimate. State unit and time fixed effects only when the audience needs them.

Best visual: simplified specification ladder or coefficient plot across models.

## Difference-in-Differences

Audience needs to know treatment group, control group, pre/post period, parallel-trends evidence, and main estimate.

Best visuals: event-study plot, pre-trend plot, simple timeline.

Unsafe wording: causal claims without identification assumptions.

## Event Study

Audience needs to know baseline period, event timing, confidence intervals, and pre-trend behavior.

Best visual: event-time coefficient plot.

Move full coefficient table to backup.

## Instrumental Variables

Audience needs to know instrument relevance, exclusion logic, first stage, and interpretation scope.

Best visuals: identification diagram and first-stage summary.

Flag weak instrument or exclusion concerns.

## Mechanism Analysis

Audience needs to know why the mechanism is plausible and how it is measured.

Best visuals: mechanism diagram plus a compact result visual.

Avoid claiming mediation is proven unless the design supports it.

## Heterogeneity Analysis

Audience needs to know subgroup definition, theoretical reason, and whether heterogeneity was pre-specified.

Best visuals: forest plot or grouped coefficient plot.

Avoid overinterpreting noisy subgroup differences.

## Robustness Checks

Audience needs to know whether the main conclusion survives reasonable alternatives.

Best visuals: robustness coefficient plot or short checklist table.

Put extensive alternative specifications in backup.

