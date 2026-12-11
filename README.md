# Final Project: Berkeley Police Transparency Data Analysis

**How do traffic stops, traffic collisions, and calls for service in Berkeley relate to each other in time and place?**

[![Binder](https://mybinder.org/badge_logo.svg)](https://mybinder.org/v2/gh/UCB-stat159-f26/final-project-3-team-12/HEAD)

**Authors:** Jolene, Lisa and Yoonha (Team 12)
**Course:** STAT 159, UC Berkeley, Fall 2026

## Launch

    git clone https://github.com/UCB-stat159-f26/final-project-3-team-12.git
    cd final-project-3-team-12
    make env
    conda activate stat159-final
    make all

Or launch the project in your browser with the Binder badge above.

## Overview

The Berkeley Police Department (BPD) publishes open records through its Transparency Hub. This project combines three of those datasets (stops, collisions, and calls for service) to ask where and when these events happen, and whether they move together. Each team member investigated two questions. The analysis covers spatial hotspots, academic-calendar effects, time-of-day and weekday patterns, monthly trends, and game-day effects.

## Data

The analysis uses three public BPD datasets, stored unmodified in `data/raw/`:

| Dataset | File | Source page |
|---|---|---|
| Stop Data | `stops.csv` | [Stop Data](https://bpd-transparency-initiative-berkeleypd.hub.arcgis.com/pages/stop-data) |
| Collision Data | `collisions.csv` | [Traffic Safety](https://bpd-transparency-initiative-berkeleypd.hub.arcgis.com/pages/traffic-safety) |
| Calls for Service | `calls_for_service.csv` | [Calls for Service](https://bpd-transparency-initiative-berkeleypd.hub.arcgis.com/pages/cfs-stats) |

The raw files cover different periods (the stop data starts in 2024, while collisions and calls go back further), so every analysis restricts the data to **January 2024 through December 2025**. All analyses use the same fixed snapshot of the files in this repository, so results do not change when BPD updates its portal.

### Key Definitions & Preprocessing

- **Stops are counted once per stop, not once per person.** The stop file has one row per person stopped, so we deduplicate on the stop record ID.
- **Traffic stops** are stops with a traffic violation type recorded.
- **Calls for service timestamps are converted to Pacific time** before assigning calendar dates, because the raw timestamps are in UTC.
- **Injury collisions** are those with a Minor, Possible, Serious, or Fatal injury severity. **Severe collisions** are Serious or Fatal.

## Research Questions

| # | Question | Author | Notebook |
|---|----------|--------|----------|
| 1 | Do high-collision blocks correspond to areas with more traffic stops and calls for service? | Jolene | [`notebooks/jolene_spatial_academic.ipynb`](notebooks/jolene_spatial_academic.ipynb) |
| 2 | How do collisions, calls, and stops shift between UC Berkeley semesters and breaks? | Jolene | [`notebooks/jolene_spatial_academic.ipynb`](notebooks/jolene_spatial_academic.ipynb) |
| 3 | How do day/night ratios differ across traffic stops, collisions, and traffic-related calls? | Yoonha | [Time patterns](notebooks/time_patterns.ipynb) |
| 4 | How do daily volume and composition differ between Monday-Thursday and Friday-Sunday? | Yoonha | [Time patterns](notebooks/time_patterns.ipynb) |
| 5 | Do months with more traffic stops show fewer injury or severe collisions, in the same month or the next? | Lisa | [`notebooks/stops_vs_injury_collisions.ipynb`](notebooks/stops_vs_injury_collisions.ipynb) |
| 6 | How do daily stops, collisions, and calls on Cal home football Saturdays compare with non-game Saturdays? | Lisa | [`notebooks/football_saturdays.ipynb`](notebooks/football_saturdays.ipynb) |

## Team Member Findings

- **Q1:** Street-level collision counts showed a strong positive Spearman correlation with traffic-related calls for service (r = 0.71, p < 0.0001), led by University Ave (185 collisions, 2,493 calls), Shattuck Ave (179 collisions, 1,481 calls), Ashby Ave (174 collisions, 1,737 calls), and San Pablo Ave (131 collisions, 1,401 calls). Street-matched traffic stops showed a weak correlation (r = 0.17, p = 0.0014) because street names are only populated for 42 of 9,118 records in the public RIPA stops dataset.
- **Q2:** Across 731 days in 2024–2025 (462 in-session days vs. 269 break days), active UC Berkeley instructional semesters showed significantly higher daily averages across all three datasets: collisions averaged 2.40/day in session vs. 2.06/day on break (+16.5%, p = 0.0066), police stops 12.99 vs. 11.59 (+12.1%, p = 0.0090), and calls for service 170.22 vs. 158.41 (+7.5%, p < 0.0001).
- **Q3-Q4 Time-of-day and weekday patterns:** Daytime records accounted for 56.2% of traffic stops, 69.5% of collisions, and 62.2% of traffic-related calls. Compared with Monday-Thursday, Friday-Sunday daily averages were 24.6% lower for traffic stops, 11.5% lower for collisions, and 7.5% lower for all calls for service. Equipment violations made up a larger share of weekend traffic stops (22.0%) than weekday stops (14.2%). These results describe recorded activity and do not establish causal effects or differences in traffic risk.
- **Q5:** Monthly traffic stops were not correlated with injury collisions in the same month (r = -0.18, p = 0.39) or the next month (r = 0.17, p = 0.45). Results for severe collisions were similar. With only 24 monthly points, a modest effect could be missed.
- **Q6:** Across 32 fall Saturdays (12 home game days), none of the differences was significant where traffic stops averaged 5.8 on game days vs. 7.5 otherwise (p = 0.24), collisions 2.2 vs. 2.0 (p = 0.76), and calls 172.7 vs. 176.3 (p = 0.68).

See each notebook for the full analysis, figures, and limitations.

## Repository Structure

    final-project-3-team-12/
    ├── data/
    │   ├── README.md             # raw data sources and snapshot dates
    │   ├── processed/            # saved tables produced by the notebooks
    │   └── raw/                  # original BPD CSV files
    ├── figures/                  # saved figures used in the report
    ├── notebooks/                # analysis notebooks, main narrative, contributions
    ├── src/                      # reusable functions with docstrings
    ├── tests/                    # pytest tests for the functions in src/
    ├── ai-documentation.txt      # how our group used AI tools
    ├── environment.yml           # conda environment
    ├── instructions.md           # assignment requirements
    ├── LICENSE                   # license terms
    ├── Makefile                  # env, all, and test targets
    └── README.md                 # this file

## Reproducing The Analysis

Create or update the conda environment, then activate it:

    make env
    conda activate stat159-final

Run every notebook from top to bottom:

    make all

Run the tests:

    make test

Notebooks save their tables to `data/processed/` and their figures to `figures/`, so the main narrative notebook can load them without recomputing. Any step that uses randomness sets a fixed random seed.

## Testing

Reusable functions in `src/` are tested with pytest. With the environment activated, run `make test` or `python -m pytest tests -q` from the repository root.

## Limitations

- Several analyses rest on small samples (24 monthly points, 12 game days), so they have limited power to detect modest effects.
- Results show association, not cause and effect.
- Stop, collision, and call records come from different BPD systems and may define locations and categories differently.

## Collaboration

We each worked on our own branch and merged into `main` through pull requests. Each member's contributions and reflections are in [`notebooks/author_contributions.ipynb`](notebooks/author_contributions.ipynb).

## License & Citation

This repository follows the Reproducible Research Standard (Stodden, 2009), separating licensing terms across software, written/visual media, and underlying data:

- **Code (`src/`, `tests/`, `Makefile`, and notebook code cells):** Licensed under the **BSD 3-Clause License** (see the root [`LICENSE`](LICENSE) file for full terms).
- **Narrative Text, Figures, and Processed Tables (`figures/`, `data/processed/`, and notebook Markdown):** Licensed under the **Creative Commons Attribution 4.0 International License ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/))**. You are free to share and adapt these materials provided appropriate credit is given.
- **Raw Data (`data/raw/`):** The underlying public safety datasets originate from the **Berkeley Police Department (BPD) Transparency Hub** and remain subject to the City of Berkeley's public data terms of use.

### Suggested Citation
> Kim, Y., Liem, L. & Seng, J. (2026). *Traffic Enforcement, Collisions, and Campus Activity in Berkeley (2024–2025)*. STAT 159/259 Final Project (Team 12), University of California, Berkeley. https://github.com/UCB-stat159-f26/final-project-3-team-12