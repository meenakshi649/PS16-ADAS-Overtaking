
import numpy as np
import pandas as pd


def simulate_occlusion_and_failure():

    input_path = (
        "PS 16 - ADAS Highway Overtaking/"
        "Dataset/driver_warning_results.csv"
    )

    output_path = (
        "PS 16 - ADAS Highway Overtaking/"
        "Dataset/occlusion_failure_results.csv"
    )

    df = pd.read_csv(input_path)

    np.random.seed(42)

    occlusion_status = []
    sensor_failure = []
    adjusted_camera = []
    adjusted_radar = []
    adjusted_fusion = []
    system_status = []

    for _, row in df.iterrows():

        # Simulate partial or complete occlusion
        occlusion = np.random.choice(
            ["None", "Partial", "Severe"],
            p=[0.60, 0.30, 0.10]
        )

        camera = row["Camera_Confidence"]
        radar = row["Radar_Confidence"]

        if occlusion == "Partial":
            camera *= 0.65

        elif occlusion == "Severe":
            camera *= 0.30

        # Simulate sensor failures
        failure = np.random.choice(
            ["None", "Camera Failure", "Radar Failure"],
            p=[0.85, 0.10, 0.05]
        )

        if failure == "Camera Failure":
            camera = 0.0

        elif failure == "Radar Failure":
            radar = 0.0

        # Calculate adjusted confidence
        if failure == "Camera Failure":
            fused = radar * 0.60

        elif failure == "Radar Failure":
            fused = camera * 0.40

        else:
            fused = (
                0.40 * camera
                + 0.60 * radar
            )

        # Determine system reliability
        if failure != "None":
            status = "SENSOR FAILURE - DEGRADED MODE"

        elif occlusion == "Severe" or fused < 0.50:
            status = "UNRELIABLE DETECTION"

        elif fused < 0.70:
            status = "UNCERTAIN DETECTION"

        else:
            status = "RELIABLE DETECTION"

        occlusion_status.append(occlusion)
        sensor_failure.append(failure)
        adjusted_camera.append(round(camera, 3))
        adjusted_radar.append(round(radar, 3))
        adjusted_fusion.append(round(fused, 3))
        system_status.append(status)

    df["Occlusion_Level"] = occlusion_status
    df["Sensor_Failure"] = sensor_failure
    df["Adjusted_Camera_Confidence"] = adjusted_camera
    df["Adjusted_Radar_Confidence"] = adjusted_radar
    df["Adjusted_Fused_Confidence"] = adjusted_fusion
    df["System_Reliability"] = system_status

    df.to_csv(output_path, index=False)

    print("ADAS OCCLUSION AND SENSOR FAILURE")
    print("-" * 45)

    print("\nOcclusion Distribution:")
    print(df["Occlusion_Level"].value_counts())

    print("\nSensor Failure Distribution:")
    print(df["Sensor_Failure"].value_counts())

    print("\nSystem Reliability:")
    print(df["System_Reliability"].value_counts())

    print("\nFirst 10 Results:")
    print(df[
        [
            "Scenario_ID",
            "Occlusion_Level",
            "Sensor_Failure",
            "Adjusted_Fused_Confidence",
            "System_Reliability"
        ]
    ].head(10).to_string(index=False))

    print("\nDataset saved to:", output_path)


if __name__ == "__main__":
    simulate_occlusion_and_failure()
