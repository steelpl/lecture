# CE776 · Climate Change and Carbon/Water Cycle

A graduate course on climate and carbon/water cycles through observations, models and statistics.

Learning goal: define a research question → select suitable data and methods → reproduce the calculation → explain assumptions and limitations.

[Course information](CURRENT_OFFERING.md) · [Study guide](STUDY_GUIDE.md) · [Earth Engine setup](GEE_SETUP.md) · [Data sources](DATA_SOURCES.md)

| Week | Topics | Learning activities |
|---|---|---|
| 01 | Course introduction and research questions / Scientific reading and writing (1) | Paper reading and research-question discussion |
| 02 | Scientific reading and writing (2) / Unsolved problems in hydrology | Paper reading and research-question discussion |
| 03 | Water cycle and carbon–water connections / Energy balance and atmospheric circulation | Lecture, diagrams, equations and hand calculations |
| 04 | Python and Colab basics / Loops, functions and arrays | [Python basics (optional)](week04/CE776_W04a_python.ipynb) · [Loops, functions and arrays (optional)](week04/CE776_W04b_arrays.ipynb) |
| 05 | GEE and elevation data / Reflectance and display | [What does a DEM represent?](week05/CE776_W05a_dem.ipynb) · [Reflectance or display color?](week05/CE776_W05b_reflectance.ipynb) |
| 06 | Zonal statistics and resolution / Unsupervised classification | [How do region and resolution affect mean elevation?](week06/CE776_W06a_zonal.ipynb) · [Are image clusters land-cover classes?](week06/CE776_W06b_clusters.ipynb) |
| 07 | NDVI composites and observation dates / Supervised classification and spatial validation | [Is the greenest composite a single day?](week07/CE776_W07a_ndvi.ipynb) · [What is the classification compared with?](week07/CE776_W07b_classification.ipynb) |
| 08 | Precipitation totals and distributions / Land-cover area and water indices | [How do daily images become an annual rainfall map?](week08/CE776_W08a_precipitation.ipynb) · [How is land-cover area calculated?](week08/CE776_W08b_landcover.ipynb) · [What changes when a water-index threshold changes?](week08/CE776_W08b_water.ipynb) |
| 09 | Hydrological data analysis / Essential Climate Variables | Lecture, diagrams, equations and hand calculations |
| 10 | Physical principles of remote sensing / Surface observations and data processing | Lecture, diagrams, equations and hand calculations |
| 11 | Systems and hydrological models / Calibration and uncertainty | [Monte Carlo](week11/CE776_W11b_MonteCarlo.xlsx) |
| 12 | Probability distributions and maximum likelihood / Hypothesis testing and ANOVA | [ANOVA](week12/CE776_W12b_ANOVA.xlsx) |
| 13 | Model performance and regression / Precipitation–temperature scaling | [Precipitation–temperature quantile regression](week13/CE776_W13b_Scaling.xlsx) · [Quantile regression: Solver alternative (optional)](week13/CE776_W13b_quantile.ipynb) |
| 14 | Triple Collocation / Error variance, MSE and data merging | [TC and data merging](week14/CE776_W14b_DataMerging.xlsx) |
| 15 | Research presentations and discussion / Research presentations and discussion | Research presentations and discussion |

Practice is provided only for the sessions listed above. Python basics are optional. The quantile-regression notebook is an alternative to Excel Solver; completing both is unnecessary.

## Earth Engine skills path (weeks 5–8)

The GEE notebooks form one sequence. Each introduces new tools and reuses earlier ones without explaining them again; the first cell of every notebook lists what is new and what is carried forward. Work through them in order.

| Notebook | New Earth Engine skills |
|---|---|
| W05a · DEM | project setup and initialization; images and metadata; geometries; a derived image (slope); `reduceRegion`; maps |
| W05b · Reflectance | image collections and filters; scale and offset; QA bit masks; `map`; median composites; display parameters |
| W06a · Zonal statistics | feature collections; `reduceRegions`; calculation scale and pixel counts; explicit aggregation; table export |
| W06b · Clusters | the course Sentinel-2 composite with SCL masking; sampling; k-means; grouped reducers |
| W07a · NDVI | per-image indices and date bands; `qualityMosaic`; time series at points |
| W07b · Classification | stratified sampling; random forest; confusion matrix; band importance |
| W08a · Precipitation | sums and valid counts over time; histograms; monthly aggregation on the server |
| W08b · Land cover | pixel area and area per class |
| W08b · Water | thresholds; areas of several masks; comparison with references; image export |

Start with the goals, principle and task in each activity. Each notebook ends with a check, a problem to solve yourself and a judgement question. Explain how the results relate to the concept and its assumptions.

Lecture PPTX files are maintained in the local common-materials folder. Class dates, times and deadlines are managed separately. Observation and publication years remain unchanged.
