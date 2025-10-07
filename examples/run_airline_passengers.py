"""AutoTS experiment on the classic airline passenger dataset.

This script trains AutoTS on the monthly passengers series, saves a plot of the
best model forecast, and prints the top-performing models with their scores.
Execute with the project virtual environment python: `./.venv/bin/python examples/run_airline_passengers.py`.
"""

from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from statsmodels.datasets import get_rdataset

from autots import AutoTS


def load_airpassengers() -> pd.DataFrame:
    """Return the AirPassengers series indexed by month."""
    dataset = get_rdataset("AirPassengers").data
    index = pd.date_range(start="1949-01-01", periods=len(dataset), freq="MS")
    return pd.DataFrame({"passengers": dataset["value"].values}, index=index)


def main() -> None:
    data = load_airpassengers()

    model = AutoTS(
        forecast_length=12,
        frequency="MS",
        prediction_interval=0.9,
        model_list="superfast",
        transformer_list="superfast",
        ensemble=None,
        max_generations=10,
        num_validations=2,
        validation_method="backwards",
        n_jobs="auto",
        verbose=0,
        random_seed=42,
    )

    model = model.fit(data)
    prediction = model.predict()

    # Persist visualization of the best model forecast.
    ax = prediction.plot(data, series=data.columns[0])
    ax.set_title("AutoTS Forecast for Airline Passengers")
    fig_path = Path(__file__).resolve().parents[1] / "img" / "airline_passengers_best_model.png"
    ax.figure.tight_layout()
    ax.figure.savefig(fig_path, dpi=200)
    plt.close(ax.figure)
    print(f"Saved best model plot to {fig_path.relative_to(Path.cwd())}")

    # Display the ten best models by overall AutoTS score.
    top_models = model.results().sort_values("Score").head(10)
    display_cols = ["Model", "Score", "smape", "mae", "rmse"]
    print("Top 10 models by AutoTS score:\n")
    print(top_models[display_cols].to_string(index=False))


if __name__ == "__main__":
    main()
