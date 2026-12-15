# PS16 – Real-Time ADAS for Safe Highway Overtaking Under Restricted Visibility

## 1. Project Overview

The Advanced Driver Assistance System (ADAS) for Safe Highway Overtaking is a simulation-based project designed to improve highway overtaking safety under restricted visibility and uncertain sensor conditions.

The system simulates highway traffic scenarios, vehicle and obstacle detection, sensor reliability, collision risk estimation and intelligent overtaking decisions.

It uses Python, Pandas, NumPy, Matplotlib, Plotly and Streamlit to implement the simulation, evaluate results and display them through an interactive dashboard.

The primary objective is to provide explainable safety recommendations such as aborting overtaking, waiting, reducing speed or conditionally allowing overtaking.

## 2. Problem Statement

Highway overtaking becomes challenging under conditions such as fog, rain, low light, heavy traffic and sensor failures.

Drivers may have difficulty identifying obstacles, estimating relative distances and determining whether sufficient time is available to complete an overtaking manoeuvre.

This project develops a simulated ADAS decision-support framework that evaluates these conditions and generates safety-oriented overtaking recommendations.

## 3. Objectives

1. Simulate different highway traffic and visibility conditions.
2. Model vehicle and obstacle detection using camera and radar confidence values.
3. Estimate collision risk using obstacle distance, relative speed and time-to-collision.
4. Analyse sensor uncertainty, occlusion and sensor failure.
5. Generate explainable driver warnings.
6. Develop a rule-based overtaking decision system.
7. Evaluate system performance using simulated datasets.
8. Visualise results through an interactive dashboard.

## 4. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming |
| Pandas | Dataset processing |
| NumPy | Numerical operations |
| Matplotlib | Performance charts |
| Plotly | Interactive visualisations |
| Streamlit | Interactive dashboard |
| VS Code | Development environment |

## 5. System Architecture

The proposed system follows a sequential processing architecture.

1. Highway Scenario Simulation
2. Vehicle and Obstacle Detection
3. Sensor Confidence and Fusion
4. Collision Risk Estimation
5. Driver Warning Generation
6. Occlusion and Sensor Failure Analysis
7. Overtaking Decision Generation
8. Performance Evaluation
9. Dashboard Visualisation

Each module processes simulated information and generates datasets for subsequent stages.

## 6. Module Description

### 6.1 Highway Scenario Simulation

File: `scenario_simulator.py`

This module generates 100 simulated highway scenarios.

It considers:
- Ego vehicle speed
- Lead vehicle speed
- Obstacle distance
- Obstacle speed
- Relative speed
- Reaction time
- Traffic density
- Visibility conditions

Visibility conditions include Normal, Fog, Rain and Low Light.

Output: `highway_scenarios.csv`

### 6.2 Vehicle Detection and Sensor Fusion

File: `vehicle_detection.py`

This module simulates camera and radar detection using confidence values.

Camera and radar confidence values are combined to calculate a fused detection confidence.

Detection results are classified into reliable and uncertain detection categories.

Output: `detection_results.csv`

### 6.3 Collision Risk Estimation

File: `risk_estimation.py`

This module evaluates the potential collision risk using simulated obstacle and vehicle information.

It estimates:
- Time-to-Collision (TTC)
- Safe distance
- Collision risk level

Risk categories:
- LOW
- MODERATE
- HIGH
- CRITICAL

Output: `risk_estimation_results.csv`

### 6.4 Driver Warning Generation

File: `driver_warning.py`

This module generates explainable driver warnings based on collision risk, visibility and sensor confidence.

The warnings provide information about potentially unsafe conditions and the need