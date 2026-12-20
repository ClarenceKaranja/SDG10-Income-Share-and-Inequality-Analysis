# SDG 10: How is a country's income shared out?

An interactive dashboard on how income is shared between the richest and the poorest people. Part of a series with one project for each Sustainable Development Goal.

**Finding.** Unevenly, almost everywhere. In the typical country, the richest tenth of people get 27% of all income, while the poorest fifth get 7%. In Kenya it was 31% and 7% in 2022.

![Two charts. Left: the share of income that goes to the richest tenth in Kenya and South Africa at each survey. Right: the poorest fifth's share against the richest tenth's share, by country.](results/income_shares.png)

## Open the dashboard

Download the project and open `dashboard/index.html` in a browser. It needs no server and no internet connection. You can:

- guess how much of Kenya's income goes to the richest tenth, then check
- compare how two countries share their income
- follow one country from survey to survey
- see the most and least even countries

## Problem

SDG 10 aims to reduce inequality within countries. Averages hide how income is shared, so this project looks at what the richest and the poorest get.

## Key findings

- Across 151 countries with a survey since 2015, the middle value for the richest tenth was 27% of income. For the poorest fifth it was 7%.
- In 113 of those countries, the richest tenth got more than three times as much as the poorest fifth, although the poorest fifth has twice as many people.
- In Kenya in 2022, the richest tenth got 31% and the poorest fifth got 7%.
- The richest tenth had the largest share in Namibia, at 47% in its 2015 survey.
- The richest tenth's share fell in 98 of 131 countries with a survey both around 2000 and since 2015.

## Data and ethics

| Series | Code | Original source |
|---|---|---|
| Income share of the poorest fifth, % | `SI.DST.FRST.20` | World Bank Poverty and Inequality Platform |
| Income share of the richest fifth, % | `SI.DST.05TH.20` | World Bank Poverty and Inequality Platform |
| Income share of the richest tenth, % | `SI.DST.10TH.10` | World Bank Poverty and Inequality Platform |

Licence: CC BY 4.0, as stated in the World Bank's record for each series. Download date, web address and checksum for each file are in [`data/sources.json`](data/sources.json).

The data are national and regional figures, with no personal information. Limits to keep in mind:

- Some surveys measure what people earn and others measure what they spend. Spending is usually more even than earnings, so comparisons between countries are rough. Many African and Asian surveys measure spending.
- Very rich people are often missing from surveys, so the true share at the top is probably higher.
- Surveys are years apart, and the latest one differs by country.
- The typical country means the middle one when 151 countries are put in order. It does not count people.
- There is no forecast here. Most countries have too few surveys to test one.

## Methods

1. **Latest survey.** Each country's most recent survey since 2015, using the same survey for all three shares.
2. **Typical country.** The median across those countries.
3. **Change.** The latest survey compared with the one nearest to 2000, from 1995 to 2005. Where two are equally near, the earlier one is used.
4. **No forecast.** Surveys are too few and too far apart to test one fairly.

## Reproduce it

Python 3.13.

```
pip install -r requirements.txt
python src/build.py
python src/check.py
```

`build.py` rebuilds every table and the dashboard data from the files in `data/raw`. `check.py` recalculates the published figures with separate code and confirms they match. To refresh the data, run `python src/download_data.py` first; newer files will change the results. [`notebooks/main.ipynb`](notebooks/main.ipynb) walks through the analysis.

## Future improvements

- Mark which surveys measure income and which measure spending.
- Add inequality between regions within Kenya if official open data allow it.

Author: Clarence Karanja
