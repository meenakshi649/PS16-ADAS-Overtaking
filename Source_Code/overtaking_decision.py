
import pandas as pd


def make_overtaking_decisions():

    input_path = (
        "PS 16 - ADAS Highway Overtaking/"
        "Dataset/occlusion_failure_results.csv"
    )

    output_path = (
        "PS 16 - ADAS Highway Overtaking/"
        "Dataset/overtaking_decisions.csv"
    )

    df = pd.read_csv(input_path)

    decisions = []
    explanations = []

    for _, row in df.iterrows():

        risk = row["Collision_Risk"]
        visibility = row["Visibility"]
        traffic = row["Traffic_Density"]
        reliability = row["System_Reliability"]
        confidence = row["Adjusted_Fused_Confidence"]
        distance = row["Obstacle_Distance_m"]

        
        # Critical risk always gets highest priority
        if risk == "CRITICAL":
            decision = "ABORT / DO NOT OVERTAKE"
            reason = "Critical collision risk detected"

        elif risk == "HIGH":
            decision = "ABORT / DO NOT OVERTAKE"
            reason = "High collision risk detected"

        # Sensor reliability check
        elif reliability != "RELIABLE DETECTION" or confidence < 0.70:
            decision = "WAIT - SENSOR UNCERTAINTY"
            reason = "Sensor information is not sufficiently reliable"

        # Restricted visibility
        elif visibility in ["Fog", "Rain", "Low Light"]:
            decision = "WAIT - RESTRICTED VISIBILITY"
            reason = "Visibility conditions are not suitable"

        # Traffic conditions
        elif traffic == "High":
            decision = "WAIT - HEAVY TRAFFIC"
            reason = "Traffic density is high"

        # Distance check
        elif distance < 60:
            decision = "REDUCE SPEED"
            reason = "Obstacle is too close"

        else:
            decision = "OVERTAKE CONDITIONALLY"
            reason = "Simulated conditions satisfy decision thresholds"


        decisions.append(decision)
        explanations.append(reason)

    df["Overtaking_Decision"] = decisions
    df["Decision_Explanation"] = explanations

    df.to_csv(output_path, index=False)

    print("ADAS OVERTAKING DECISION SYSTEM")
    print("-" * 45)

    print("\nDecision Distribution:")
    print(df["Overtaking_Decision"].value_counts())

    print("\nFirst 10 Decisions:")
    print(df[
        [
            "Scenario_ID",
            "Collision_Risk",
            "Visibility",
            "Traffic_Density",
            "System_Reliability",
            "Overtaking_Decision",
            "Decision_Explanation"
        ]
    ].head(10).to_string(index=False))

    print("\nTotal Decisions:", len(df))
    print("\nDataset saved to:", output_path)


if __name__ == "__main__":
    make_overtaking_decisions()
