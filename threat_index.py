from pathlib import Path

import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
import xarray as xr


DATA_FILE = Path(
    "/courses/meteo473/fa26/473_fa26_group7/data/"
    "heat_case_20250624_f006_f240.nc"
)
IMAGE_DIR = Path(__file__).resolve().parent / "images"


def outdoor_heat_threat(temp_f, dewpoint_f, wind_ms, solar_wm2):
    """Return a 0–100 score from temperatures in F, wind in m/s, and solar in W/m^2."""
    temp_points = np.clip((temp_f - 75) / 25, 0, 1) * 35
    dewpoint_points = np.clip((dewpoint_f - 55) / 20, 0, 1) * 30
    solar_points = np.clip(solar_wm2 / 800, 0, 1) * 20
    wind_points = np.clip((6 - wind_ms) / 6, 0, 1) * 15
    return temp_points + dewpoint_points + solar_points + wind_points


def main():
    IMAGE_DIR.mkdir(parents=True, exist_ok=True)

    with xr.open_dataset(DATA_FILE) as ds:
        temp_f = (ds["t2m"] - 273.15) * 9 / 5 + 32
        dewpoint_f = (ds["d2m"] - 273.15) * 9 / 5 + 32
        wind_ms = np.hypot(ds["u10"], ds["v10"])
        heat_index = outdoor_heat_threat(
            temp_f, dewpoint_f, wind_ms, ds["sdswrf"]
        )

        for step in ds["step"].values:
            hour = int(step / np.timedelta64(1, "h"))
            score = heat_index.sel(step=step)
            score = score.assign_coords(longitude=score["longitude"] - 360)
            valid_time = np.datetime_as_string(
                ds["valid_time"].sel(step=step).values, unit="m"
            ).replace("T", " ")

            fig, ax = plt.subplots(figsize=(8, 5))
            score.plot.pcolormesh(
                ax=ax,
                x="longitude",
                y="latitude",
                cmap="YlOrRd",
                vmin=0,
                vmax=100,
                cbar_kwargs={"label": "Heat-threat score (0–100)"},
            )
            ax.set_xlabel("Longitude")
            ax.set_ylabel("Latitude (N)")
            ax.set_title(f"GFS heat threat | F{hour:03d}\nValid {valid_time} UTC")
            fig.savefig(
                IMAGE_DIR / f"threat_{hour:03d}.png",
                dpi=150,
                bbox_inches="tight",
            )
            plt.close(fig)

        print(f"Saved {ds.sizes['step']} maps to {IMAGE_DIR}")


if __name__ == "__main__":
    main()

