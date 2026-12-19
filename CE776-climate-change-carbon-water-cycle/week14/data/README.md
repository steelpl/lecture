# camels_precipitation_daily.csv

Daily basin-mean precipitation (mm/day) for four CAMELS basins, 1 January 2000 to 31 December 2002, from three gridded products.

| Column | Meaning |
|---|---|
| `date` | Day (YYYY-MM-DD) as labelled in each forcing file |
| `basin` | USGS gauge ID (keep as text: leading zero) |
| `daymet`, `maurer`, `nldas` | Basin-mean precipitation of each product (mm/day) |

| Basin | Name |
|---|---|
| 01022500 | Narraguagus River at Cherryfield, Maine |
| 01547700 | Marsh Creek at Blanchard, Pennsylvania |
| 02064000 | Falling River near Naruna, Virginia |
| 03015500 | Brokenstraw Creek at Youngsville, Pennsylvania |

**Source** · CAMELS basin-mean forcing data: Newman et al. (2015), HESS 19, 209–223, doi:10.5194/hess-19-209-2015; Addor et al. (2017), HESS 21, 5293–5313, doi:10.5194/hess-21-5293-2017. Values were taken unchanged (`prcp` column, rounded to 0.01 mm) from the CAMELS subset in the NeuralHydrology test data, `test/test_data/camels_us/basin_mean_forcing/{daymet,maurer,nldas}/` at commit `ab4df047c3562825dcecabcba4ecde19cf644eca` (BSD-3-Clause).

**Known limitations** · All three products are interpolated from rain-gauge networks, so their errors are not independent. Their daily accumulation windows differ: Daymet on day *t* matches Maurer on day *t*−1. Check the CAMELS documentation before using these values for research.
