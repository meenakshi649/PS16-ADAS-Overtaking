# PS16 – Real-Time ADAS for Safe Highway Overtaking Under Restricted Visibility

## Project Overview

This project develops a simulation-based Advanced Driver Assistance System (ADAS) for analysing highway overtaking safety under restricted visibility, traffic conditions and sensor uncertainty.

The system simulates highway scenarios, vehicle detection, sensor reliability, collision risk estimation and intelligent overtaking decisions.

An interactive Streamlit dashboard presents the generated results and supports scenario-level analysis.

## Key Features

- Highway traffic scenario simulation
- Simulated camera and radar detection
- Sensor confidence fusion
- Collision risk estimation
- Time-to-Collision (TTC) calculation
- Driver warning generation
- Occlusion and sensor failure simulation
- Explainable overtaking decisions
- Performance evaluation
- Interactive Streamlit dashboard

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Plotly
- Streamlit

## Project Structure

```text
PS 16 - ADAS Highway Overtaking/
│
├── Source_Code/
│   ├── scenario_simulator.py
│   ├── vehicle_detection.py
│   ├── risk_estimation.py
│   ├── driver_warning.py
│   ├── occlusion_failure.py
│   ├── overtaking_decision.py
│   ├── performance_evaluation.py
│   ├── performance_visualization.py
│   └── adas_dashboard.py
│
├── Dataset/
│   ├── highway_scenarios.csv
│   ├── detection_results.csv
│   ├── risk_estimation_results.csv
│   ├── driver_warning_results.csv
│   ├── occlusion_failure_results.csv
│   └── overtaking_decisions.csv
│
├── Documentation/
│   └── technical_documentation.md
│
├── Screenshots/
├── Test_Results/
├── PPT/
├── PDF/
└── Demo_Video/
```

## Installation

### 1. Clone the Repository

```bash
git clone <your-github-repository-url>
```

### 2. Navigate to the Project Root

```bash
cd "PS 16 - ADAS Highway Overtaking"
```

### 3. Install Required Packages

```bash
pip install pandas numpy matplotlib plotly streamlit
```

## Execution Instructions

Run the following commands from the project root directory.

### Step 1: Generate Highway Scenarios

```bash
python Source_Code/scenario_simulator.py
```

### Step 2: Perform Vehicle Detection

```bash
python Source_Code/vehicle_detection.py
```

### Step 3: Estimate Collision Risk

