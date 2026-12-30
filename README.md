# Rainfall persistence in Ballyhaise, Ireland

**At Ballyhaise, rain followed 82.74% of wet days and 43.00% of dry days.** The gap persisted in every month, even as the seasonal chance of rain changed.

[Read the analysis](notebooks/01-weather-analysis.ipynb) · [Met Éireann station data](https://data.gov.ie/dataset/ballyhaise-daily-data)

## Does today’s rain tell us anything about tomorrow?

Across 8,409 consecutive pairs with both readings available, the difference was **39.74 percentage points**. Grouping by the first day’s calendar month gives a useful check on seasonality. Even in August, when the gap was smallest, it reached 22.17 points.

![Rain was more likely after wet days in all twelve months. The two lines were closest in August.](figures/persistence.png)

## Which month was wettest?

November had the highest share of wet days (82.89%). December had heavier rainfall on wet days (4.43 mm on average) and the highest mean across all observed days (3.38 mm). [Compare monthly frequency and intensity](figures/seasonality.png).

## How long did wet and dry spells last?

A wet day recorded more than 0 mm. The median wet spell lasted four days and the median dry spell one. The longest observed wet spell lasted **51 days**, from 27 September to 16 November 2017.

A geometric model gives each spell a constant daily chance of ending. Estimating that chance from the same record almost guarantees close agreement on mean duration. The differences become clearer at the extremes.

| Spell length | Observed | Model |
|---|---:|---:|
| Exactly one wet day | 24.52% | 17.26% |
| At least 28 wet days | 19 of 1,044 (1.82%) | 0.60% |
| Exactly one dry day | 51.40% | 43.00% |
| At least 14 dry days | 7 of 1,039 (0.67%) | 0.067% |

![Observed wet spells lasted just one day more often than the model predicted.](figures/wet-spells.png)

The seven long dry spells make that comparison particularly uncertain. Gaps and record boundaries can shorten observed spells. Seasonal variation can also affect the pooled model. These results describe one station’s history and have not been tested as forecasts.

## Data and reproducibility

Met Éireann’s Ballyhaise station in County Cavan supplied **8,421 valid daily observations** from 8 October 2003 to 30 November 2026. The notebook restores 20 absent dates and keeps 14 unavailable readings as missing. All 34 interrupt spells.

Download the [Ballyhaise daily observations](https://clidata.met.ie/cli/climate_data/webdata/dly675.csv).
The download script preserves the original file, including its station metadata,
in `data/raw/dly675.csv`. Git ignores this local copy.

## Setup

With Python 3.14 and Git Bash on Windows, clone the repository and prepare the environment. If you already have a clone, start in its root and skip the first two commands.

```bash
git clone https://github.com/daraln/rainfall-persistence.git
cd rainfall-persistence
python -m venv .venv
source .venv/Scripts/activate
python -m pip install -r requirements.txt
python src/download_data.py
```

The script skips the download if the file already exists.
Open the [notebook](notebooks/01-weather-analysis.ipynb) in VS Code
and select the project's `.venv` as the kernel.
Run all cells in order with `notebooks/` as the working directory. Charts appear inline. To update the three tracked PNGs in `figures/`, set `SAVE_FIGURES = True` in the first code cell, rerun the notebook, then restore the default `False` before saving.

The source updates monthly. For an exact comparison, the CSV used here has SHA-256 `39eeea970aef87330556c2817a1a9f428eea71ab5cb137e08079762aa9de4dd6`. A later download may change the results. The written interpretation refers to the period above.


### Data attribution

Copyright Met Éireann. Source: [met.ie](https://www.met.ie/) · [Ballyhaise daily data](https://data.gov.ie/dataset/ballyhaise-daily-data). The observations are published under [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/).

The download preserves the CSV unchanged. This analysis selects rainfall records, restores missing dates and derives daily classifications, statistics and charts. Met Éireann accepts no liability for errors, omissions, data availability or loss or damage resulting from use. See [Met Éireann’s open data terms](https://www.met.ie/about-us/specialised-services/open-data).

## Licensing

The [MIT licence](LICENSE) applies to the Python source files and the Python code in the notebook.

Dara Callinan retains copyright in the original written analysis and visualisations (© 2026). These are excluded from the MIT licence. All rights reserved in those original contributions.

The underlying Met Éireann observations remain available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See [Data attribution](#data-attribution) for details.
