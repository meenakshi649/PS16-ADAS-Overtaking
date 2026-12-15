
import pandas as pd


def generate_driver_warnings():

    input_path = (
        "PS 16 - ADAS Highway Overtaking/"
        "Dataset/risk_estimation_results.csv"
    )

    output_path = (
        "PS 16 - ADAS Highway Overtaking/"
        "Dataset/driver_warning_results.csv"
    )

    df = pd.read_csv(input_path)

    warnings = []
    recommendations = []

    for _, row in df.iterrows():

        risk = row["Collision_Risk"]
        visibility = row["Visibility"]
        confidence = row["Fused_Confidence"]
        distance = row["Obstacle_Distance_m"]

        if risk == "CRITICAL":
            warning = "DANGER: Collision Risk Detected"
            recommendation = "Brake Immediately"

        elif risk == "HIGH":
            warning = "HIGH RISK: Reduce Speed"
            recommendation = "Slow Down and Maintain Distance"

        elif risk == "MODERATE":
            warning = "CAUTION: Maintain Safe Distance"
            recommendation = "Avoid Sudden Overtaking"

        else:
            warning = "SAFE: Continue Monitoring"
            recommendation = "Maintain Safe Driving"

        # Visibility-related warnings
        if visibility == "Fog":
            warning += " | Fog Detected"
            recommendation += " | Reduce Speed in Fog"

        elif visibility == "Rain":
            warning += " | Rain Detected"
            recommendation += " | Maintain Extra Distance"

        elif visibility == "Low Light":
            warning += " | Low Light"
            recommendation += " | Use Appropriate Headlights"

        # Sensor uncertainty warning
        if confidence < 0.65:
            warning += " | Sensor Uncertainty"
            recommendation += " | Do Not Rely on ADAS Alone"

        warnings.append(warning)
        recommendations.append(recommendation)

    df["Driver_Warning"] = warnings
    df["Driver_Recommendation"] = recommendations

    df.to_csv(output_path, index=False)

    print("ADAS DRIVER WARNING SYSTEM")
    print("-" * 40)

    print("\nWarning Distribution:")
    print(df["Driver_Warning"].value_counts().head(10))

    print("\nSample Driver Alerts:")
    print(df[
        [
            "Scenario_ID",
            "Collision_Risk",
            "Visibility",
            "Fused_Confidence",
            "Driver_Warning",
            "Driver_Recommendation"
        ]
    ].head(10).to_string(index=False))

    print("\nTotal Driver Alerts Generated:", len(df))
    print("\nDataset saved to:", output_path)


if __name__ == "__main__":
    generate_driver_warnings()
