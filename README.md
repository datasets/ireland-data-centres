Data centres used 23% of Ireland's metered electricity in 2025, up from 5% in 2015. That is getting close to the 28% used by all the country's homes. This dataset gives the electricity used by data centres, homes and everyone else, by year and by quarter since 2015.

Updated annually, after the Central Statistics Office (CSO) publishes in June or July. The latest figures are for the last quarter of 2025.

## What stands out

- **Data centres account for three-quarters of the growth.** Ireland used 8,400 gigawatt hours more in 2025 than in 2015, and data centres took 6,400 of them.
- **Their use has grown sixfold in ten years,** from 1,200 gigawatt hours to 7,700. It has risen every year.
- **Growth has slowed.** It peaked at 32% in 2021, then fell to 31%, 20%, and about 10% in each of 2024 and 2025.
- **In summer 2025 data centres passed a quarter of the total** for the first time: 25.3% from July to September. Homes use less then, while data centres run all year.
- **Everyone else uses only a little more than in 2015.** Homes are up 8% and other businesses 8%.

## Data

### data/yearly.csv

One row per year: electricity used by data centres, by homes and by everyone else, the total, and the shares.

### data/quarterly.csv

One row per quarter: data centres, all other users together, the total, and the data centres' share. The CSO doesn't split homes out by quarter.

All amounts are in gigawatt hours. One gigawatt hour is a million kilowatt hours, the unit on a home bill.

## Caveats

- **The CSO has to work out which meters are data centres.** Meters aren't marked as data centres, and there is no agreed definition. It goes through about 2.6 million meters, looking at large users, company names and business parks, so small data centres can be missed.
- **Past figures can change.** The CSO can revise any year when it finds a data centre it had missed or included by mistake.
- **"Homes" is a little too high.** Some farms and small shops are on household tariffs, so the CSO counts them as homes and calls its figure for homes an over-estimate. Everyone else is in "other businesses": companies, public services, most farms and street lighting.
- **Only electricity bought from the grid.** What a data centre makes on site, with its own gas or diesel generators, isn't in these figures.
- **This is not all about AI.** The figures don't say what the computers are used for.
- **Small differences are rounding.** Our years add up four rounded quarters, so they can be 1 or 2 gigawatt hours away from the CSO's.

## Source and licence

Source: Central Statistics Office Ireland, tables [MEC02](https://data.cso.ie/table/MEC02) (data centres) and [MEC03](https://data.cso.ie/table/MEC03) (homes), both last updated on 7 July 2026 and retrieved on 23 December 2026. How it finds data centres is in its [background notes](https://www.cso.ie/en/releasesandpublications/ep/p-dcmec/datacentresmeteredelectricityconsumption2025/backgroundnotes/).

Licence: CC BY 4.0. The CSO's [copyright policy](https://www.cso.ie/en/aboutus/whoweare/copyrightpolicy/) says: "Statistical information on this website is accessible free of charge and licensed under Creative Commons Attribution (CC BY 4.0)." Please credit the CSO. DataHub joined the two tables and worked out the shares.

## Upkeep

Living: a [GitHub Actions workflow](https://github.com/datasets/ireland-data-centres/blob/main/.github/workflows/update.yml) downloads both tables on the 9th of January, July and August. The build stops if a quarter is missing, the user groups change or the two tables disagree on the total. To refresh by hand, run `scripts/fetch.py` and then `scripts/build.py` (Python 3, standard library only).
