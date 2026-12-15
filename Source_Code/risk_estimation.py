
import pandas as pd


def estimate_risk():
    input_path = (
        "PS 16 - ADAS Highway Overtaking/"
        "Dataset/detection_results.csv"
    )

    output_path = (
        "PS 16 - ADAS Highway Overtaking/"
        "Dataset/risk_estimation_results.csv"
    )

    df = pd.read_csv(input_path)

    ttc_values = []
    safe_distances = []
    risk_levels = []
    reaction_times = []

    for _, row in df.iterrows():

        ego_speed = row["Ego_Speed_kmph"]
        obstacle_speed = row["Obstacle_Speed_kmph"]
        distance = row["Obstacle_Distance_m"]

        relative_speed = ego_speed - obstacle_speed

        # Time to Collision (TTC)
        if relative_speed > 0:
            ttc = distance / (relative_speed / 3.6)
        else:
            ttc = float("inf")

        # Simplified safe-distance estimate
        reaction_time = 1.5
        ego_speed_ms = ego_speed / 3.6

        safe_distance = (
            ego_speed_ms * reaction_time
            + (ego_speed_ms ** 2) / (2 * 7)
        )

        # Risk classification
        if ttc <= 2:
            risk = "CRITICAL"
        elif ttc <= 4:
            risk = "HIGH"
        elif distance < safe_distance:
            risk = "MODERATE"
        else:
            risk = "LOW"

        ttc_values.append(
            round(ttc, 2) if ttc != float("inf") else -1
        )

        safe_distances.append(round(safe_distance, 2))
        risk_levels.append(risk)
        reaction_times.append(reaction_time)

    df["Relative_Speed_kmph"] = (
        df["Ego_Speed_kmph"] - df["Obstacle_Speed_kmph"]
    ).round(2)

    df["Time_To_Collision_sec"] = ttc_values
    df["Safe_Distance_m"] = safe_distances
    df["Driver_Reaction_Time_sec"] = reaction_times
    df["Collision_Risk"] = risk_levels

    df.to_csv(output_path, index=False)

    print("ADAS RISK ESTIMATION")
    print("-" * 40)

    print("\nCollision Risk Distribution:")
    print(df["Collision_Risk"].value_counts())

    print("\nAverage TTC:",
          df[df["Time_To_Collision_sec"] > 0]
          ["Time_To_Collision_sec"].mean().round(2),
          "seconds")

    print("\nFirst 10 Risk Results:")
    print(df[
        [
            "Scenario_ID",
            "Relative_Speed_kmph",
            "Obstacle_Distance_m",
            "Time_To_Collision_sec",
            "Safe_Distance_m",
            "Collision_Risk"
        ]
    ].head(10).to_string(index=False))

    print("\nDataset saved to:", output_path)


if __name__ == "__main__":
    estimate_risk()
