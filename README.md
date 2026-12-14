# Extreme Heat Index | METEO 473 Group 7

## Project Overview

This project presents an interactive extreme heat-threat index designed to communicate outdoor heat exposure across the Northeast and Mid-Atlantic United States.

The index combines temperature, dew point, wind speed, and solar radiation into a single score ranging from 0 to 100. Our website allows users to explore how outdoor heat threats change geographically and over time using three historical forecast cases.

This project was developed for METEO 473 at Penn State University.

**Group Members:** Samantha Hautzinger and Maddie Bancroft

**Public Website:** https://maddiebancroft.github.io/meteo473-group7-heat-index/

## Intended Audience

The intended audience includes:

- Outdoor workers
- Commuters
- School athletic programs
- Outdoor event organizers
- Members of the general public planning outdoor activities

The website helps users identify when and where weather conditions may contribute to increased outdoor heat exposure.

## Index Methodology

The extreme heat-threat index combines four meteorological variables into a weighted score.

| Variable | Maximum Contribution | Physical Reasoning |
|---|---:|---|
| Temperature | 35 | Higher temperatures increase heat exposure. |
| Dew point | 30 | Higher humidity reduces the effectiveness of evaporative cooling. |
| Solar radiation | 20 | Greater solar radiation increases radiant heat exposure. |
| Wind speed | 15 | Lower wind speeds reduce the potential for cooling. |
| Total | 100 | Combined outdoor heat threat. |

Each contribution is calculated using a linear relationship and clipped to its assigned range.

The individual contributions are calculated as follows:

- Temperature: 35 × clip((temperature in °F - 75) / 25, 0, 1)
- Dew point: 30 × clip((dew point in °F - 55) / 20, 0, 1)
- Solar radiation: 20 × clip(solar radiation in W/m² / 800, 0, 1)
- Wind speed: 15 × clip((6 - wind speed in m/s) / 6, 0, 1)

The four contributions are added together to calculate the final heat-threat score.

A score of 0 represents the lowest possible heat threat according to our algorithm, while a score of 100 represents the maximum combined contribution from all four meteorological variables.

### Heat-Threat Categories

| Category | Score Range | Relative Threat |
|---|---|---|
| Category 1 | 0 to less than 20 | Low |
| Category 2 | 20 to less than 40 | Moderate |
| Category 3 | 40 to less than 70 | High |
| Category 4 | 70 to 100 | Extreme |

These categories were developed specifically for this project and are not official National Weather Service warning thresholds.

## Historical Forecast Cases

The website includes three historical NOAA Global Forecast System (GFS) forecast cases.

| Case | Initialization Date and Time |
|---|---|
| Primary case | June 24, 2025, at 00 UTC |
| High-end case | July 29, 2025, at 00 UTC |
| Low-end case | August 1, 2025, at 00 UTC |

Each case contains 40 forecast lead times, ranging from F006 to F240 in six-hour increments.

A total of 120 forecast maps are available through the website.

These cases represent historical forecasts rather than current or live weather conditions.

## Results and Scientific Interpretation

The index demonstrates how multiple meteorological variables influence outdoor heat exposure.

Higher scores generally occur when high temperatures, elevated dew points, strong solar radiation, and relatively light winds occur together.

Lower scores generally occur when temperatures and humidity decrease, solar radiation weakens, or wind speeds increase.

The maximum calculated scores for the three historical cases were approximately:

| Case | Maximum Heat-Threat Score |
|---|---:|
| Primary case | 92.69 |
| High-end case | 87.33 |
| Low-end case | 74.81 |

The differences between these cases demonstrate how the index responds to varying meteorological conditions.

### Example Forecast Map

![Primary heat-threat forecast at forecast hour 18](threat_018.png)

The F018 forecast from the primary case is valid at 18 UTC, or 2 PM EDT, on June 24, 2025.

Elevated heat-threat scores across portions of the Mid-Atlantic are associated with warm temperatures, elevated dew points, relatively light winds, and strong solar radiation.

By F024, or 8 PM EDT, heat-threat scores decrease in many locations as temperatures cool and average solar radiation decreases.

This comparison demonstrates the ability of the index to capture changes in outdoor heat exposure throughout the day.

## Scientific Evaluation

The index was evaluated using multiple forecast lead times, historical forecast cases, and surface observations from Philadelphia International Airport (PHL).

Forecast temperature and dew point values were compared with observed values. The observed temperature and dew point were then substituted into the index calculation while retaining the forecast wind speed and solar radiation.

| Comparison | Original Forecast Score | Adjusted Score |
|---|---:|---:|
| Example 1 | 72.4 | 80.8 |
| Example 2 | 14.0 | 14.6 |

These comparisons demonstrate that differences between forecast and observed meteorological conditions can affect the calculated heat-threat score.

The evaluation provides a limited assessment of index sensitivity rather than a comprehensive validation of heat-related health outcomes.

## Website Features

The interactive website includes:

- A dropdown menu for selecting one of the three historical forecast cases.
- A forecast-hour slider for navigating through all 40 forecast lead times.
- Forecast initialization and valid-time information.
- Geographically referenced heat-threat maps.
- State boundaries and coastlines for geographic context.
- Descriptions of the index methodology and categories.
- Scientific evaluation and limitations.
- Missing-image error handling.

The website uses HTML, CSS, and JavaScript. The JavaScript connects the selected forecast case and forecast lead time to the corresponding PNG image.

## Repository Contents

The repository contains the following project materials:

- `index.html` — Website structure and written content.
- `styles.css` — Website styling and layout.
- `script.js` — Interactive forecast viewer functionality.
- `threat_index.py` — Standalone Python script for calculating the index and generating forecast maps.
- `MS2 (1).ipynb` — Original index development and scientific evaluation notebook.
- `station_comparison.csv` — Station comparison data.
- `threat_*.png` — Primary-case forecast maps.
- `high/` — High-end forecast images.
- `low/` — Low-end forecast images.
- `README.md` — Project documentation.
- `LICENSE` — Project license.
- `.gitignore` — Files excluded from version control.

The corrected geographic maps for the high-end and low-end cases are located in `high/high/` and `low/low/`, respectively. The website references these corrected image directories.

## How to Reproduce

### Required Python Packages

- NumPy
- Xarray
- Matplotlib
- Cartopy
- netCDF4

Install the required packages if they are not already available:

```bash
pip install numpy xarray matplotlib cartopy netCDF4
```

### Input Data

This project uses historical NOAA GFS forecast data stored in NetCDF format.

Each dataset contains 40 forecast lead times, ranging from F006 to F240 in six-hour increments.

The three input datasets are:

- Primary case: `heat_case_20250624_f006_f240.nc`
- High-end case: `heat_high_20250729_f006_f240.nc`
- Low-end case: `heat_low_20250801_f006_f240.nc`

The required meteorological variables are:

| Variable | Description |
|---|---|
| `t2m` | 2-meter air temperature |
| `d2m` | 2-meter dew point temperature |
| `u10` | 10-meter zonal wind component |
| `v10` | 10-meter meridional wind component |
| `sdswrf` | Surface downward shortwave radiation flux |

The NetCDF datasets are not included in this repository due to their size.

The original datasets were stored in the METEO 473 group project directories on JupyterHub.

### Running the Processing Script

The standalone `threat_index.py` script accepts three command-line arguments:

- `--data`: Path to the input NetCDF forecast dataset.
- `--output`: Directory where the generated maps will be saved.
- `--case`: Descriptive name of the forecast case.

From the repository directory, run the following commands using a Python environment with the required packages installed.

Adjust the input paths to match the location of your datasets.

**Primary case:**

```bash
python threat_index.py --data "heat_case_20250624_f006_f240.nc" --output "output/primary" --case "Primary Heat Case"
```

**High-end case:**

```bash
python threat_index.py --data "heat_high_20250729_f006_f240.nc" --output "output/high" --case "High-End Heat Case"
```

**Low-end case:**

```bash
python threat_index.py --data "heat_low_20250801_f006_f240.nc" --output "output/low" --case "Low-End Heat Case"
```

The script performs the following steps:

1. Loads the historical forecast dataset.
2. Converts temperature and dew point from Kelvin to Fahrenheit.
3. Calculates wind speed from the zonal and meridional wind components.
4. Calculates the four individual heat-threat contributions.
5. Combines the contributions into a final score ranging from 0 to 100.
6. Generates forecast maps using Cartopy and Matplotlib.
7. Saves each forecast map as a PNG image.

Each execution produces 40 forecast maps named `threat_006.png` through `threat_240.png`.

### Reproducibility Testing

All three historical cases were successfully tested using the standalone script in the METEO 473 JupyterHub Python environment.

| Forecast Case | Expected Maps | Generated Maps | Status |
|---|---:|---:|---|
| Primary | 40 | 40 | Passed |
| High-end | 40 | 40 | Passed |
| Low-end | 40 | 40 | Passed |
| Total | 120 | 120 | Passed |

All three executions completed with an exit code of 0.

Test maps were generated in separate output directories to avoid overwriting the published website images.

### Viewing the Website

The published website is available through GitHub Pages:

https://maddiebancroft.github.io/meteo473-group7-heat-index/

The website can also be viewed locally by downloading the repository and opening `index.html` in a web browser while preserving the repository's file structure.

## Limitations

The extreme heat-threat index has several important limitations:

- The weights and thresholds were selected for this project and have not been extensively validated against heat-related health outcomes.
- The index does not account for individual health conditions, clothing, hydration, physical activity, or heat acclimatization.
- Forecast errors in temperature, dew point, wind speed, or solar radiation can affect the calculated score.
- Model resolution may not capture localized conditions such as shade, urban heat islands, or small-scale wind variations.
- Solar radiation represents model-provided radiation rather than an individual's exact exposure.
- The website displays historical forecasts and does not provide real-time weather information.

The index is intended as an educational and weather communication tool. It should not replace official weather forecasts, heat advisories, or established heat-safety guidance.

## Group Contributions

### Samantha Hautzinger

- Collaborated on the development of the index methodology, weights, and thresholds.
- Implemented and tested the heat-threat index calculation.
- Evaluated the high-end and low-end forecast cases.
- Developed and refined the website's scientific explanations, audience description, methodology, and limitations.
- Updated and tested the standalone processing script.
- Corrected geographic map generation for the high-end and low-end cases.
- Troubleshot public website image paths and interactive functionality.
- Developed the README documentation and reproducibility instructions.

### Maddie Bancroft

- Collaborated on the development of the index methodology, weights, and thresholds.
- Generated and evaluated forecast comparison figures.
- Compared forecast conditions with Philadelphia International Airport observations.
- Generated and organized the original forecast map sequence.
- Set up and tested the original standalone processing script.
- Contributed to website development and interactive forecast visualization.
- Created the shared GitHub repository and configured GitHub Pages.

Both group members contributed to the development, evaluation, and communication of the extreme heat-threat index.

## AI Use

Generative AI was used to assist with coding, debugging, website development, and documentation.

Group members reviewed and tested the generated code, evaluated the meteorological reasoning, and verified the functionality of the processing script and website.

AI-assisted work was incorporated into the project through human review and testing.

## Data Sources and Acknowledgments

- NOAA Global Forecast System (GFS) historical forecast data.
- Philadelphia International Airport (PHL) surface weather observations.
- Penn State METEO 473 course materials and JupyterHub computing resources.
- NumPy, Xarray, Matplotlib, and Cartopy for scientific processing and visualization.
- GitHub Pages for public website hosting.

## License

This project is distributed under the MIT License.

See the `LICENSE` file for additional information.
