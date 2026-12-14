# Extreme Heat Index | METEO 473 Group 7

**Group members:** Samantha Hautzinger and Maddie Bancroft

## Project Overview

The Extreme Heat Index is a custom weather index designed to communicate outdoor heat threats across the northeastern and Mid-Atlantic United States. It combines four meteorological variables to produce a heat-threat score ranging from 0 to 100.

**Public website:** https://maddiebancroft.github.io/meteo473-group7-heat-index/

## Intended Audience

This index is intended for outdoor workers, commuters, school athletic programs, outdoor event organizers, and members of the general public who may be exposed to extreme heat.

The interactive website allows users to identify where and when elevated heat threats are forecast and compare conditions across different historical weather events.

## Index Methodology

The index uses four variables from the Global Forecast System (GFS).

| Variable | Maximum contribution |
|---|---:|
| Air temperature | 35 points |
| Dew point temperature | 30 points |
| Solar radiation | 20 points |
| Wind speed | 15 points |
| Total | 100 points |

Temperature and dew point are converted from Kelvin to Fahrenheit. Wind speed is calculated using the magnitude of the 10-meter wind components.

The individual contributions are calculated as follows:

- Temperature: 35 × clip((temperature − 75) / 25, 0, 1)
- Dew point: 30 × clip((dew point − 55) / 20, 0, 1)
- Solar radiation: 20 × clip(solar radiation / 800, 0, 1)
- Wind speed: 15 × clip((6 − wind speed) / 6, 0, 1)

Temperature and dew point are expressed in degrees Fahrenheit, solar radiation in W/m², and wind speed in m/s.

The four contributions are added together to produce the final heat-threat score. Higher temperatures, higher dew points, stronger solar radiation, and lighter winds increase the score.

## Heat-Threat Categories

| Category | Score | Threat level |
|---|---|---|
| 1 | 0 to less than 20 | Low |
| 2 | 20 to less than 40 | Moderate |
| 3 | 40 to less than 70 | High |
