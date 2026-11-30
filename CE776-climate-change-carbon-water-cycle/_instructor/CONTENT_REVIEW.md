# CE776 content review

Instructor records, separate from student guidance.

- Source: 29 PPTX files, 812 pages, five workbooks and nine linked GEE notebooks. Original files remain unchanged.
- Common slides: preserve original formatting, figures and media; omit an unrelated Caltech introduction, add two carbon–water connection slides, and replace an abstract calibration page with the original Monte Carlo bus example.
- Dates, times, classroom, deadlines and assessment weights: separate, unconfirmed course information. Observation, example and publication years remain unchanged.
- Physics corrections: approximately 25 mm atmospheric water-vapor equivalent depth; ET concepts and Penman–Monteith units; radiation definitions, light speed and Wien constant; Darcy gradient; 86 mm water-balance storage change.
- Statistics corrections: likelihood versus probability, the target of the CLT, kurtosis versus excess kurtosis, population hypotheses, p-values and rejection decisions, ANOVA interpretation, regression direction and flood-peak descriptions.
- TC and merging corrections: inverse/transpose scope, diagonal entries, noise-to-signal ratio, eigenvector selection, and the distinction between error variance and MSE.
- Correct source notation retained: time averages in eddy covariance and absolute values in MAD, MAE and quantile loss.
- GEE: one analysis question per activity; no forced personal-asset access, Drive mount or automatic export. Remove claims of unlimited free noncommercial use or guaranteed 12-hour GPU sessions.
- Water-index practice does not inherit the source notebook's dB ratio, mislabeled Lee filter or permanent-water definition. It focuses on reflectance indices and thresholds.
- Excel: consolidate duplicate Monte Carlo examples; retain ANOVA, quantile and TC inputs; reduce dependence on dynamic arrays; explain purpose, editable inputs and expected comparisons in each Guide sheet.
- English-medium revision: English course pages, questions, notebook messages, workbook tabs and figure labels. Preserve the original slide layout and calculation logic. Clarify legacy speaker notes on passive microwave emission and avoid interpreting CEI=0 as independence without the source definition.

Original hashes and access provenance are in source-manifest.json. Source PPTX, full papers and videos remain local. Student materials omit old filenames and slide-correspondence numbers.

## Practice review under the 2026-11-21 policy (2026-11-29)

- Scope: 12 notebooks, 4 workbooks, course pages and the policy copy. The repository and the local practice folder were identical before the update.
- Notebooks: each now opens with the goals of the matching revised lecture, one core principle with its equation, and the task. Each ends with Check (expected value or sanity check), Your turn (one new problem, with a collapsed answer where the result is numerical) and Judge (assumptions and limits). Goals and wording follow the revised slides; Bloom levels stay in the slide notes only.
- Equations in notebook Markdown are LaTeX (reflectance scale and offset, NDVI, MNDWI, k-means distance, zonal mean, annual sum, confusion-matrix accuracies, quantile loss and scaling rate). Code cells are unchanged except the W13b plot legend, which now labels quantiles p instead of q to match the text.
- W13b workbook: the chart series and the saved Solver settings still pointed to the old Korean sheet name after the sheet was renamed Scaling. Both now point to Scaling; cell values, formulas and the chart layout are unchanged.
- TEACHING_POLICY.md in this folder now matches the 2026-11-21 course policy, with links adjusted to this folder.
- New reference answers: W08b total area of the study rectangle about 926.6 km2 (ellipsoidal area of 126.80-127.15 E, 37.43-37.70 N); W13b p = 0.95 sensitivity about 5.34 %/K by linear programming (5.35 %/K in the workbook's saved Solver table), lower than both p = 0.9 and p = 0.99.
- Checked and left unchanged: dataset IDs and periods (CHIRPS v2.0 daily, JRC GSW 1.4 for 1984-2021, WorldCover v100, Landsat 8 C2 L2, Sentinel-2 SR Harmonized, SRTM), package pins (earthengine-api 1.7.52, geemap 0.39.0 requiring Python 3.12), Guide-sheet reference values and the bus, ANOVA and TC examples.

## GEE notebook restructuring (2026-11-30)

- Problem: the nine GEE notebooks repeated the same setup and Sentinel-2 code without explanation (the S2 mask and composite appeared four times), used the SRTM mean twice for the same skill, and left core Earth Engine skills untaught: time series, temporal aggregation by month, grouped reducers, pixel counts and scale, explicit aggregation, and exports. Most steps had one line of explanation.
- New design: one progressive sequence. Each notebook lists its new tools and the tools carried forward; carried code is reused unchanged and not re-explained. File names, titles, goals, the study rectangle, periods and the examples used on the slides are unchanged, so slide links and answers stay valid.
- Sequence of new skills: W05a project setup, image metadata, geometries, slope, reduceRegion and maps; W05b collections, metadata filters, scale and offset, QA bits, map, median, display parameters; W06a feature collections, reduceRegions, scale and pixel counts, reduceResolution and reproject, table export; W06b the course Sentinel-2 composite (SCL mask taught once), sampling, k-means, grouped reducer; W07a normalizedDifference, date bands, qualityMosaic, point time series; W07b stratified sampling, random forest, band importance, confusion matrix; W08a image and valid-day counts, histograms, monthly totals with calendarRange and List.map; W08b land cover pixelArea and frequencyHistogram; W08b water thresholds, Image.cat, multi-mask areas, JRC and WorldCover comparison, image export.
- Every step now states what it does, why, and what to look for. New built-in checks: W06a count ratio about 100 between 30 m and 300 m; W08a sum of monthly regional means equals the annual mean; W08b total area about 927 km2 and naive pixel-count area about a quarter too large on the longitude-latitude grid; W08b water area decreasing with threshold.
- Export cells (W06a table, W08b water GeoTIFF) are off by default (RUN_EXPORT = False). GEE_SETUP.md, the course README (skills path table), week READMEs and practice-plan.json tasks were updated to match.
- W04a, W04b and W13b were reviewed and left unchanged: they are local Python notebooks and do not overlap with the GEE sequence.
