Croatia's hotels, holiday homes and campsites are 40 times busier in August than in January, and nine in ten nights there are spent by guests from abroad. This dataset counts the nights guests spend in 35 European countries, month by month, for many since 2000.

## What stands out

- **Greece has 21 nights in August for each one in January**, Spain three, Austria, with its ski season, only 1.3.
- **In Germany fewer than one in five nights are spent by foreign guests**, and in Romania and Poland it is about the same.
- **The EU counted a record 3.2 billion nights** in the year to September 2026, 11% more than in 2019. Without Italy, where the count has become wider, it would be 8%.
- **Spain has the most nights by foreign guests**, 333 million in that year, ahead of Italy with 315 million.
- **Malta is up 35% since 2019, Germany 1%.** Latvia is down 10%. Albania has more than tripled, though part of its figures are estimates.

## Data

`data/monthly.csv`: one row per country and month, with nights by foreign and domestic guests and by type of place, the total of the past 12 months and the foreign share of it.

## Caveats

- **Private rentals are mostly missing.** Countries may leave out places with fewer than ten beds (some small ones, fewer than 20), so many flats let through Airbnb and similar sites are not counted. Italy includes many of them from 2025.
- **Italy's figures jump by 15% in 2025 because the count became wider.** They now include private lets that are not run as a business; without those, Italy's statistics office reported growth of 2.3%. Eurostat doesn't mark the break.
- **Countries count differently**, and some changed their method, many of them in 2012. Eurostat also marks breaks for the Netherlands in 2013, Belgium and Denmark in 2015 and Montenegro in 2017, and Greece jumps by 20% in 2018. Be careful with long comparisons.
- **Nights are not visitors.** Two people staying three nights make six.
- **"Foreign" means living abroad**, whatever the passport.
- **Some months are missing**: most of them in Switzerland, and many in France (winters up to 2009), Ireland (2019 among them), Malta and Bulgaria. Switzerland ends in June 2026 and Turkey in July. Months without a total are left out even if Eurostat has part of the figures.
- **Some series start later**: the EU total in 2011, Serbia in 2012, Albania in 2017, Turkey in 2018. The United Kingdom stops in 2020 and is left out.

## Source and licence

Eurostat, [Nights spent at tourist accommodation establishments](https://doi.org/10.2908/TOUR_OCC_NIM), retrieved 27 December 2026. Eurostat [allows reuse](https://ec.europa.eu/eurostat/help/copyright-notice), commercial or not, with credit; this dataset is CC BY 4.0. We joined six series and worked out the 12-month totals and shares; Eurostat is not responsible for the result. The Italian growth rate is from [Istat](https://www.istat.it/wp-content/uploads/2026/03/Stat_Flash_IV_Trim_2025.pdf), which also [describes the wider count](https://www.istat.it/wp-content/uploads/2026/10/Storiedidati_Turismo.pdf).

See also [international tourist arrivals by country](https://datahub.io/core/tourist-arrivals) and [foreign tourists arriving in Spain](https://datahub.io/core/spain-tourist-arrivals).

## Upkeep

Updated monthly: Eurostat adds a month about two to three months after it ends, and a job fetches and checks the figures.
