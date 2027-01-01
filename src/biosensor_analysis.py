"""
AI-Assisted Biosensing for Sustainable Agriculture

Initial computational prototype for exploring biosensor-related
measurements and identifying potential crop stress patterns.

Note: This prototype uses simulated data, not actual field
measurements or validated biosensor readings.
"""

import pandas as pd
import matplotlib.pyplot as plt


def create_sample_data():
    """Generate illustrative crop-monitoring measurements."""

    data = {
        "plant_id": ["P1", "P2", "P3", "P4", "P5", "P6"],
        "soil_moisture": [72, 28, 35, 80, 22, 65],
        "leaf_temperature": [25, 34, 32, 24, 36, 27],
        "chlorophyll_index": [48, 25, 30, 52, 20, 45]
    }

    return pd.DataFrame(data)


def assess_crop_stress(df):
    """Apply simple illustrative screening rules."""

    df["stress_indicator"] = (
        (df["soil_moisture"] < 30)
        | (df["leaf_temperature"] > 33)
        | (df["chlorophyll_index"] < 25)
    )

    df["screening_result"] = df["stress_indicator"].map(
        {True: "Potential stress", False: "No flagged indicators"}
    )

    return df


def main():
    measurements = create_sample_data()
    results = assess_crop_stress(measurements)

    print("CROP BIOSENSING DATA ANALYSIS")
    print("-" * 40)
    print(results.to_string(index=False))

    results.plot(
        x="plant_id",
        y=["soil_moisture", "leaf_temperature",
           "chlorophyll_index"],
        kind="bar",
        figsize=(10, 5)
    )

    plt.title("Illustrative Crop Monitoring Measurements")
    plt.xlabel("Plant ID")
    plt.ylabel("Measurement (different units)")
    plt.tight_layout()
    plt.savefig("crop_monitoring_results.png")
    plt.show()


if __name__ == "__main__":
    main()
