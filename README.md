# CubeSat Telemetry Sentinel

An automated satellite health monitoring dashboard.

## What it does

CubeSat Telemetry Sentinel simulates real-time telemetry data for a CubeSat in 
low Earth orbit and automatically monitors it for problems so that no manual checking 
is required. The system continuously evaluates six telemetry metrics, detects when 
values drift outside safe ranges, classifies the severity of each issue, and calculates 
a live "Mission Health Score" that summarizes the satellite's overall condition from
the simulated mission.

## Automation aspect

The system evaluates data, classifies severity, updates 
health scoring, filters and logs real issues, and generates written summaries;
all without the user having to interpret raw numbers themselves. This demonstrates
how the features of this project reflect automated decision-making rather than
mere passive display.

## Real world value

This project was an idea for university CubeSat teams who need an accessible, free way to 
monitor simulated satellite health without expensive commercial telemetry software,
which can cost up to $25,000 sometimes according to the IFGICT website.

## Monitored metrics

- **Battery level** (0–100%)
- **Temperature** (-20°C to 70°C)
- **Signal strength** (0–100%)
- **Solar wind speed** (250–900 km/s)
- **Space debris distance** (0–100 km)
- **Radiation level** (0–50 mrad/h)

## Features

- **Automated anomaly detection** - with every scan, the system checks all six 
  metrics against safe thresholds and flags anything abnormal as WARNING or 
  CRITICAL.
- **Live Mission Health Score** - a single 0–100 number, automatically 
  recalculated each scan, that reflects overall satellite condition after
  the mission.
- **Manual anomaly triggers** - buttons let the user simulate specific failures 
  (battery drop, thermal spike, signal loss, solar wind surge, debris approach, 
  radiation spike) for testing and demonstration.
- **Exact value override** - a dropdown + input field lets the user set any 
  metric to a precise value for controlled testing.
- **Event log** - every anomaly is automatically timestamped and recorded, 
  filtered to show only real issues marked as WARNING or CRITICAL.
- **Auto-generated mission report** - at the end of a run, the system produces 
  a written summary of what happened, formatted like a real post-mission 
  debrief document.
- **Health score reference chart** - a quick lookup table explaining what 
  the labels EXCELLENT/MODERATE/POOR/CRITICAL mean numerically.

## How to run

1. Make sure Python 3.x is installed.
2. Install the required package: pip install pillow
3. Run the program: python 1sentinel.py
4. Click **Start Mission** on the home screen to begin monitoring.

## Controls

- **Pause / Resume** - freezes the simulation so you can review data or trigger 
  anomalies before moving on to the next cycles.
- **Trigger buttons** - force a specific anomaly on the next scan.
- **Set Value** - manually set an exact value for any metric.
- **Stop Mission** - ends the run early, opens the mission report, and returns
you to the home screen.

## Built with

- Python 3
- Tkinter (GUI)
- Pillow (image and animation handling)