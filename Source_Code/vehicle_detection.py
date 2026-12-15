
import pandas as pd


def detect_vehicles():
    input_path = (
        "PS 16 - ADAS Highway Overtaking/"
        "Dataset/highway_scenarios.csv"
    )

    output_path = (
        "PS 16 - ADAS Highway Overtaking/"
        "Dataset/detection_results.csv"
    )

    df = pd.read_csv(input_path)

    camera_confidence = []
    radar_confidence = []
    detected_objects = []
    detection_status = []

    for _, row in df.iterrows():

        visibility = row["Visibility"]
        distance = row["Obstacle_Distance_m"]

        # Simulated camera confidence
        if visibility == "Normal":
            camera = 0.95
        elif visibility == "Rain":
            camera = 0.75
        elif visibility == "Fog":
            camera = 0.45
        else:
            camera = 0.60

        # Confidence decreases with distance
        camera = max(
            0.1,
            camera - (distance / 500)
        )

        # Radar is less affected by visibility
        radar = max(
            0.65,
            0.92 - (distance / 1000)
        )

        # Simulated sensor fusion
        fused_confidence = (
            0.4 * camera + 0.6 * radar
        )

        if fused_confidence >= 0.70:
            status = "Reliable Detection"
        elif fused_confidence >= 0.50:
            status = "Uncertain Detection"
        else:
            status = "Poor Detection"

        camera_confidence.append(round(camera, 3))
        radar_confidence.append(round(radar, 3))
        detected_objects.append("Vehicle/Obstacle")
        detection_status.append(status)

    df["Camera_Confidence"] = camera_confidence
    df["Radar_Confidence"] = radar_confidence
    df["Fused_Confidence"] = (
        0.4 * df["Camera_Confidence"]
        + 0.6 * df["Radar_Confidence"]
    ).round(3)
    df["Detected_Object"] = detected_objects
    df["Detection_Status"] = detection_status

    df.to_csv(output_path, index=False)

    print("VEHICLE AND OBSTACLE DETECTION")
    print("-" * 40)
    print("Total Objects Processed:", len(df))

    print("\nDetection Status:")
    print(df["Detection_Status"].value_counts())

    print("\nSensor Confidence Summary:")
    print(df[
        [
            "Camera_Confidence",
            "Radar_Confidence",
            "Fused_Confidence"
        ]
    ].describe().round(3))

    print("\nFirst 10 Detection Results:")
    print(df[
        [
            "Scenario_ID",
            "Visibility",
            "Camera_Confidence",
            "Radar_Confidence",
            "Fused_Confidence",
            "Detection_Status"
        ]
    ].head(10).to_string(index=False))

    print("\nDataset saved to:", output_path)


if __name__ == "__main__":
    detect_vehicles()
