
import pandas as pd


def evaluate_performance():

    base_path = "PS 16 - ADAS Highway Overtaking/Dataset/"

    decisions = pd.read_csv(
        base_path + "overtaking_decisions.csv"
    )

    detection = pd.read_csv(
        base_path + "detection_results.csv"
    )

    risk = pd.read_csv(
        base_path + "risk_estimation_results.csv"
    )

    print("ADAS PERFORMANCE EVALUATION")
    print("=" * 50)

    print("\n1. SCENARIO SUMMARY")
    print("Total Scenarios:", len(decisions))

    print("\n2. OVERTAKING DECISION DISTRIBUTION")
    print(decisions["Overtaking_Decision"].value_counts())

    print("\n3. COLLISION RISK DISTRIBUTION")
    print(risk["Collision_Risk"].value_counts())

    print("\n4. SENSOR DETECTION PERFORMANCE")
    print(detection["Detection_Status"].value_counts())

    print("\n5. SYSTEM RELIABILITY")
    print(decisions["System_Reliability"].value_counts())

    print("\n6. FINAL SAFETY SUMMARY")

    abort_count = (
        decisions["Overtaking_Decision"]
        == "ABORT / DO NOT OVERTAKE"
    ).sum()

    uncertainty_count = (
        decisions["Overtaking_Decision"]
        == "WAIT - SENSOR UNCERTAINTY"
    ).sum()

    conditional_count = (
        decisions["Overtaking_Decision"]
        == "OVERTAKE CONDITIONALLY"
    ).sum()

    print("Abort Decisions:", abort_count)
    print("Sensor Uncertainty Warnings:", uncertainty_count)
    print("Conditional Overtaking Decisions:", conditional_count)

    print("\nEvaluation completed successfully.")


if __name__ == "__main__":
    evaluate_performance()
