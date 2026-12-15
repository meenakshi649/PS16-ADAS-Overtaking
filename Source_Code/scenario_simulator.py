
import numpy as np
import pandas as pd


def generate_highway_scenarios():
    np.random.seed(42)

    scenario_count = 100

    visibility_conditions = np.random.choice(
        ["Normal", "Fog", "Rain", "Low Light"],
        scenario_count
    )

    data = []

    for i in range(scenario_count):
        visibility = visibility_conditions[i]

        ego_speed = np.random.uniform(50, 100)
        lead_speed = np.random.uniform(30, 80)
        obstacle_distance = np.random.uniform(15, 120)
        obstacle_speed = np.random.uniform(0, 40)

        traffic_density = np.random.choice(
            ["Low", "Medium", "High"]
        )

        if visibility == "Normal":
            visibility_range = 200
        elif visibility == "Fog":
            visibility_range = 40
        elif visibility == "Rain":
            visibility_range = 80
        else:
            visibility_range = 60

        relative_speed = ego_speed - obstacle_speed

        if relative_speed > 0:
            reaction_time = obstacle_distance / (
                relative_speed / 3.6
            )
        else:
            reaction_time = float("inf")

        overtaking_required = (
            ego_speed > lead_speed
            and traffic_density != "High"
        )

        data.append({
            "Scenario_ID": i + 1,
            "Visibility": visibility,
            "Visibility_Range_m": visibility_range,
            "Ego_Speed_kmph": round(ego_speed, 2),
            "Lead_Vehicle_Speed_kmph": round(lead_speed, 2),
            "Obstacle_Distance_m": round(obstacle_distance, 2),
            "Obstacle_Speed_kmph": round(obstacle_speed, 2),
            "Relative_Speed_kmph": round(relative_speed, 2),
            "Reaction_Time_sec": round(reaction_time, 2),
            "Traffic_Density": traffic_density,
            "Overtaking_Required": overtaking_required
        })

    df = pd.DataFrame(data)

    output_path = (
        "PS 16 - ADAS Highway Overtaking/"
        "Dataset/highway_scenarios.csv"
    )

    df.to_csv(output_path, index=False)

    print("HIGHWAY SCENARIO SIMULATOR")
    print("-" * 40)
    print("Total Scenarios:", len(df))
    print("\nVisibility Distribution:")
    print(df["Visibility"].value_counts())
    print("\nFirst 10 Scenarios:")
    print(df.head(10).to_string(index=False))
    print("\nDataset saved to:", output_path)


if __name__ == "__main__":
    generate_highway_scenarios()
