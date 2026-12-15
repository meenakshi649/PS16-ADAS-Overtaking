
import pandas as pd
import matplotlib.pyplot as plt
import os


def create_performance_charts():

    base_path = "PS 16 - ADAS Highway Overtaking/Dataset/"
    output_path = "PS 16 - ADAS Highway Overtaking/Test_Results/"

    os.makedirs(output_path, exist_ok=True)

    decisions = pd.read_csv(
        base_path + "overtaking_decisions.csv"
    )

    risks = pd.read_csv(
        base_path + "risk_estimation_results.csv"
    )

    detections = pd.read_csv(
        base_path + "detection_results.csv"
    )

    occlusion = pd.read_csv(
        base_path + "occlusion_failure_results.csv"
    )

    # Chart 1: Overtaking Decisions
    decisions["Overtaking_Decision"].value_counts().plot(
        kind="bar",
        figsize=(10, 6),
        title="Overtaking Decision Distribution"
    )
    plt.xlabel("Decision")
    plt.ylabel("Number of Scenarios")
    plt.xticks(rotation=30, ha="right")
    plt.tight_layout()
    plt.savefig(output_path + "overtaking_decisions.png")
    plt.close()

    # Chart 2: Collision Risk
    risks["Collision_Risk"].value_counts().plot(
        kind="pie",
        autopct="%1.1f%%",
        figsize=(7, 7),
        title="Collision Risk Distribution"
    )
    plt.ylabel("")
    plt.tight_layout()
    plt.savefig(output_path + "collision_risk.png")
    plt.close()

    # Chart 3: Sensor Detection
    detections["Detection_Status"].value_counts().plot(
        kind="bar",
        figsize=(8, 5),
        title="Sensor Detection Performance"
    )
    plt.xlabel("Detection Status")
    plt.ylabel("Number of Scenarios")
    plt.xticks(rotation=0)
    plt.tight_layout()
    plt.savefig(output_path + "sensor_detection.png")
    plt.close()

    # Chart 4: System Reliability
    occlusion["System_Reliability"].value_counts().plot(
        kind="bar",
        figsize=(9, 5),
        title="System Reliability Under Occlusion and Sensor Failure"
    )
    plt.xlabel("System Reliability")
    plt.ylabel("Number of Scenarios")
    plt.xticks(rotation=25, ha="right")
    plt.tight_layout()
    plt.savefig(output_path + "system_reliability.png")
    plt.close()

    print("ADAS PERFORMANCE VISUALIZATION")
    print("-" * 45)
    print("4 performance charts generated successfully.")
    print("Saved in:", output_path)


if __name__ == "__main__":
    create_performance_charts()
