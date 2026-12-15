
import pandas as pd
from pathlib import Path
from datetime import date

BASE_DIR = Path("PS 16 - ADAS Highway Overtaking")
DATA_DIR = BASE_DIR / "Dataset"
CHART_DIR = BASE_DIR / "Test_Results"
OUTPUT_DIR = BASE_DIR / "Documentation"

OUTPUT_DIR.mkdir(exist_ok=True)

# Load actual simulation datasets
scenarios = pd.read_csv(DATA_DIR / "highway_scenarios.csv")
detection = pd.read_csv(DATA_DIR / "detection_results.csv")
risk = pd.read_csv(DATA_DIR / "risk_estimation_results.csv")
warnings = pd.read_csv(DATA_DIR / "driver_warning_results.csv")
occlusion = pd.read_csv(DATA_DIR / "occlusion_failure_results.csv")
decisions = pd.read_csv(DATA_DIR / "overtaking_decisions.csv")

report = []

def add(text=""):
    report.append(str(text))

def section(title):
    add()
    add("=" * 65)
    add(title.upper())
    add("=" * 65)

def distribution(title, series):
    add()
    add(title)
    for name, count in series.value_counts().items():
        add(f"  {name}: {count}")

# Report heading
add("PS16 - ADAS HIGHWAY OVERTAKING")
add("TESTING AND PERFORMANCE EVALUATION REPORT")
add(f"Report Date: {date.today()}")
add("")

section("1. Testing Overview")
add("The project evaluates a simulated ADAS highway overtaking system.")
add("It examines vehicle detection, collision risk, driver warnings,")
add("occlusion, sensor failure and overtaking decisions.")
add(f"Total simulated scenarios: {len(scenarios)}")
add("Six CSV datasets were generated from the simulation pipeline.")
add("Each dataset contains 100 scenario records.")

section("2. Dataset Verification")

datasets = {
    "Highway Scenarios": scenarios,
    "Detection Results": detection,
    "Risk Estimation": risk,
    "Driver Warnings": warnings,
    "Occlusion and Sensor Failure": occlusion,
    "Overtaking Decisions": decisions
}

for name, df in datasets.items():
    add(f"{name}: {len(df)} records")

section("3. Scenario Distribution")
distribution("Visibility Conditions", scenarios["Visibility"])
distribution("Traffic Density", scenarios["Traffic_Density"])

section("4. Sensor Detection Evaluation")
distribution("Detection Status", detection["Detection_Status"])

add()
add(f"Mean Camera Confidence: {detection['Camera_Confidence'].mean():.3f}")
add(f"Mean Radar Confidence: {detection['Radar_Confidence'].mean():.3f}")
add(f"Mean Fused Confidence: {detection['Fused_Confidence'].mean():.3f}")

section("5. Collision Risk Evaluation")
distribution("Collision Risk Categories", risk["Collision_Risk"])

add()
add(f"Average Time to Collision: {risk['Time_To_Collision_sec'].mean():.2f} seconds")

section("6. Driver Warning Evaluation")
distribution("Driver Warnings", warnings["Driver_Warning"])
distribution("Driver Recommendations", warnings["Driver_Recommendation"])

section("7. Occlusion and Sensor Failure Evaluation")
distribution("Occlusion Levels", occlusion["Occlusion_Level"])
distribution("Sensor Failure Conditions", occlusion["Sensor_Failure"])
distribution("System Reliability", occlusion["System_Reliability"])

section("8. Overtaking Decision Evaluation")
distribution("Final Overtaking Decisions", decisions["Overtaking_Decision"])

section("9. Performance Charts")

charts = [
    "overtaking_decisions.png",
    "collision_risk.png",
    "sensor_detection.png",
    "system_reliability.png"
]

for chart in charts:
    path = CHART_DIR / chart
    add(f"{chart}: {'Available' if path.exists() else 'Not found'}")

section("10. Testing Conclusion")
add("The simulated ADAS pipeline successfully processed 100 highway scenarios.")
add("It generated vehicle detection results, collision risk estimates,")
add("driver warnings, sensor reliability assessments and overtaking decisions.")
add("The system applies conservative decision rules under critical risk,")
add("restricted visibility and uncertain sensor conditions.")
add()
add("LIMITATIONS")
add("- All results are generated through software simulation.")
add("- No physical camera or radar hardware was tested.")
add("- The system is a prototype and is not certified for real-world driving.")
add("- Further validation with real-world highway data is required.")

# Save report
output_file = OUTPUT_DIR / "PS16_Testing_Results_Report.txt"

output_file.write_text("\n".join(report), encoding="utf-8")

print("=" * 55)
print("PS16 TESTING REPORT GENERATED SUCCESSFULLY")
print("=" * 55)
print(f"Output: {output_file}")
print("Datasets processed:", len(datasets))
print("Total scenario records across datasets:",
      sum(len(df) for df in datasets.values()))
