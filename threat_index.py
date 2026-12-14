
from pathlib import Path
import argparse

import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
import xarray as xr
import cartopy.crs as ccrs
import cartopy.feature as cfeature


def outdoor_heat_threat(temp_f, dewpoint_f, wind_ms, solar_wm2):
    """Calculate the custom heat-threat score from 0 to 100."""

    temp_points = np.clip((temp_f - 75) / 25, 0, 1) * 35
    dewpoint_points = np.clip((dewpoint_f - 55) / 20, 0, 1) * 30
    solar_points = np.clip(solar_wm2 / 800, 0, 1) * 20
    wind_points = np.clip((6 - wind_ms) / 6, 0, 1) * 15

    return temp_points + dewpoint_points + solar_points + wind_points


def generate_maps(data_file, image_dir, case_name):

    image_dir = Path(image_dir)
    image_dir.mkdir(parents=True, exist_ok=True)

    with xr.open_dataset(data_file) as ds:

        # Convert meteorological variables
        temp_f = (ds["t2m"] - 273.15) * 9 / 5 + 32
        dewpoint_f = (ds["d2m"] - 273.15) * 9 / 5 + 32
        wind_ms = np.hypot(ds["u10"], ds["v10"])

        # Calculate the heat-threat index
        heat_index = outdoor_heat_threat(
            temp_f,
            dewpoint_f,
            wind_ms,
            ds["sdswrf"]
        )

        # Generate a map for every forecast hour
        for step in ds["step"].values:

            hour = int(step / np.timedelta64(1, "h"))

            score = heat_index.sel(step=step)

            # Convert longitude to -180 to 180 degrees
            score = score.assign_coords(
                longitude=((score["longitude"] + 180) % 360) - 180
            ).sortby("longitude")

            valid_time = np.datetime_as_string(
                ds["valid_time"].sel(step=step).values,
                unit="m"
            ).replace("T", " ")

            # Create geographic map
            fig, ax = plt.subplots(
                figsize=(8, 5),
                subplot_kw={"projection": ccrs.PlateCarree()}
            )

            score.plot.pcolormesh(
                ax=ax,
                x="longitude",
                y="latitude",
                transform=ccrs.PlateCarree(),
                cmap="YlOrRd",
                vmin=0,
                vmax=100,
                cbar_kwargs={
                    "label": "Heat-threat score (0–100)"
                },
            )

            ax.set_extent(
                [-82, -69, 36, 45],
                crs=ccrs.PlateCarree()
            )

            # Add geographic boundaries
            ax.add_feature(
                cfeature.STATES,
                edgecolor="gray",
                linewidth=0.6
            )

            ax.coastlines(linewidth=0.7)

            ax.set_title(
                f"{case_name} | GFS Heat Threat | F{hour:03d}\n"
                f"Valid {valid_time} UTC"
            )

            # Save the forecast image
            fig.savefig(
                image_dir / f"threat_{hour:03d}.png",
                dpi=150,
                bbox_inches="tight"
            )

            plt.close(fig)

        print(f"Saved {ds.sizes['step']} maps to {image_dir}")


def main():

    parser = argparse.ArgumentParser(
        description="Generate historical GFS heat-threat forecast maps."
    )

    parser.add_argument(
        "--data",
        required=True,
        type=Path,
        help="Path to the input NetCDF forecast dataset."
    )

    parser.add_argument(
        "--output",
        required=True,
        type=Path,
        help="Directory where forecast maps will be saved."
    )

    parser.add_argument(
        "--case",
        required=True,
        help="Descriptive name of the forecast case."
    )

    args = parser.parse_args()

    generate_maps(
        args.data,
        args.output,
        args.case
    )


if __name__ == "__main__":
    main()
