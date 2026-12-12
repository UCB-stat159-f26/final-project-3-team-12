# Berkeley Traffic Safety and Police Activity

**2024–2025 · STAT 159/259 · Team 12**  
Jolene Seng, Lisa Liem, and Yoonha Kim

How did recorded police stops, collisions, and calls for service vary across Berkeley? We explored patterns by street, time of day, day of the week, and UC Berkeley’s academic and football calendars.

{button}`Read the full report <notebooks/main_report.ipynb>` · [Data and reproducibility](README.md)

[![Binder](https://mybinder.org/badge_logo.svg)](https://mybinder.org/v2/gh/UCB-stat159-f26/final-project-3-team-12/HEAD)

## Explore the analyses

::::{grid} 1 3 3 3
:class: analysis-cards

:::{card} Streets and semesters
Streets with more recorded collisions tended to have more traffic-related calls. Average daily collision counts were higher during UC Berkeley instructional periods than during breaks.

[Explore hotspots and the academic calendar](notebooks/jolene_spatial_academic.ipynb)
:::

:::{card} Daytime and weekly patterns
Daytime accounted for 69.5% of recorded collisions. Friday–Sunday averaged 11.5% fewer collisions per day than Monday–Thursday.

[Explore time-of-day and weekly patterns](notebooks/time_patterns.ipynb)
:::

:::{card} Monthly trends and game days
Monthly traffic stops and injury collisions had a weak same-month correlation. The football analysis compared 12 home-game Saturdays with 20 non-game Saturdays.

[Explore monthly traffic stops and collisions](notebooks/stops_vs_injury_collisions.ipynb)

[Explore Cal football Saturdays](notebooks/football_saturdays.ipynb)
:::

::::

:::{figure} figures/day_night_comparison.png
:alt: Bar chart comparing daytime and nighttime shares of traffic stops, collisions, and traffic-related calls.
:align: center

Daytime and nighttime shares of recorded activity. Daytime runs from 6:00 a.m. to just before 6:00 p.m. local time.
:::