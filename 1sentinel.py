#The CubeSat Telemetry Dashboard
#vsHacks 2026
#By Shaymaa Mourchid

import tkinter as tk
from PIL import Image, ImageTk
from datetime import datetime
import random

#STYLE COLORS

BUTTON_BLUE = "#3AAFF0"
TEXT_WHITE = "#FFFFFF"
TEXT_GRAY = "#CCCCCC"

#TELEMETRY SIMULATOR

battery = 100.0
temperature = 20.0
signal = 95.0
solar_wind = 400.0
debris_distance = 50.0
radiation = 5.0

skip_drift = {"battery": False, "temperature": False, "signal": False,
              "solar_wind": False, "debris_distance": False, "radiation": False}

def update_telemetry():
    global battery, temperature, signal, solar_wind, debris_distance, radiation

    if skip_drift["battery"]:
        skip_drift["battery"] = False
    else:
        battery -= random.uniform(0.5, 2.0)

    if skip_drift["temperature"]:
        skip_drift["temperature"] = False
    else:
        temperature += random.uniform(-1.5, 1.5)

    if skip_drift["signal"]:
        skip_drift["signal"] = False
    else:
        signal += random.uniform(-3.0, 3.0)

    if skip_drift["solar_wind"]:
        skip_drift["solar_wind"] = False
    else:
        solar_wind += random.uniform(-15.0, 15.0)

    if skip_drift["debris_distance"]:
        skip_drift["debris_distance"] = False
    else:
        debris_distance += random.uniform(-2.0, 2.0)

    if skip_drift["radiation"]:
        skip_drift["radiation"] = False
    else:
        radiation += random.uniform(-0.5, 0.5)

    battery = max(0, min(100, battery))
    signal = max(0, min(100, signal))
    temperature = max(-20, min(70, temperature))
    solar_wind = max(250, min(900, solar_wind))
    debris_distance = max(0, min(100, debris_distance))
    radiation = max(0, min(50, radiation))


def set_value(metric, new_value):
    global battery, temperature, signal, solar_wind, debris_distance, radiation
    try:
        new_value = float(new_value)
    except ValueError:
        return
    if metric == "battery":
        battery = max(0, min(100, new_value))
        skip_drift["battery"] = True
    elif metric == "temperature":
        temperature = max(-20, min(70, new_value))
        skip_drift["temperature"] = True
    elif metric == "signal":
        signal = max(0, min(100, new_value))
        skip_drift["signal"] = True
    elif metric == "solarwind":
        solar_wind = max(250, min(900, new_value))
        skip_drift["solar_wind"] = True
    elif metric == "debris":
        debris_distance = max(0, min(100, new_value))
        skip_drift["debris_distance"] = True
    elif metric == "radiation":
        radiation = max(0, min(50, new_value))
        skip_drift["radiation"] = True


def force_anomaly(choice):
    global battery, temperature, signal, solar_wind, debris_distance, radiation
    if choice == "battery":
        battery = max(0, battery - random.uniform(15.0, 40.0))
    elif choice == "temperature+":
        temperature += random.uniform(10.0, 25.0)
    elif choice == "temperature-":
        temperature -= random.uniform(10.0, 25.0)
    elif choice == "signal":
        signal = max(0, signal - random.uniform(20.0, 50.0))
    elif choice == "solarwind":
        solar_wind = min(900, solar_wind + random.uniform(150.0, 350.0))
    elif choice == "debris":
        debris_distance = max(0, debris_distance - random.uniform(15.0, 40.0))
    elif choice == "radiation":
        radiation = min(50, radiation + random.uniform(10.0, 25.0))


#ANOMALY DETECTION

def check_anomalies():
    anomalies = []
    if battery <= 20:
        anomalies.append(("battery", "CRITICAL", f"Battery critically low: {battery:.1f}%"))
    elif battery <= 50:
        anomalies.append(("battery", "WARNING", f"Battery low: {battery:.1f}%"))
    else:
        anomalies.append(("battery", "SAFE", f"Battery safe: {battery:.1f}%"))

    if temperature > 35 or temperature < 0:
        anomalies.append(("temperature", "CRITICAL", f"Temperature out of range: {temperature:.1f}°C"))
    elif temperature > 28 or temperature < 5:
        anomalies.append(("temperature", "WARNING", f"Temperature nearing limits: {temperature:.1f}°C"))
    else:
        anomalies.append(("temperature", "SAFE", f"Temperature safe: {temperature:.1f}°C"))

    if signal <= 30:
        anomalies.append(("signal", "CRITICAL", f"Signal critically weak: {signal:.1f}%"))
    elif signal <= 60:
        anomalies.append(("signal", "WARNING", f"Signal weak: {signal:.1f}%"))
    else:
        anomalies.append(("signal", "SAFE", f"Signal safe: {signal:.1f}%"))

    if solar_wind >= 700:
        anomalies.append(("solar_wind", "CRITICAL", f"Solar wind dangerously high: {solar_wind:.1f} km/s"))
    elif solar_wind >= 500:
        anomalies.append(("solar_wind", "WARNING", f"Solar wind elevated: {solar_wind:.1f} km/s"))
    else:
        anomalies.append(("solar_wind", "SAFE", f"Solar wind normal: {solar_wind:.1f} km/s"))

    if debris_distance <= 5:
        anomalies.append(("debris", "CRITICAL", f"Debris critically close: {debris_distance:.1f} km"))
    elif debris_distance <= 15:
        anomalies.append(("debris", "WARNING", f"Debris approaching: {debris_distance:.1f} km"))
    else:
        anomalies.append(("debris", "SAFE", f"No nearby debris: {debris_distance:.1f} km"))

    if radiation >= 20:
        anomalies.append(("radiation", "CRITICAL", f"Radiation critically high: {radiation:.1f} mrad/h"))
    elif radiation >= 10:
        anomalies.append(("radiation", "WARNING", f"Radiation elevated: {radiation:.1f} mrad/h"))
    else:
        anomalies.append(("radiation", "SAFE", f"Radiation normal: {radiation:.1f} mrad/h"))

    return anomalies


def calculate_health_score(anomalies):
    score = 100
    for metric, severity, message in anomalies:
        if severity == "CRITICAL":
            score -= 25
        elif severity == "WARNING":
            score -= 10
    return max(0, score)


def health_status_label(score):
    if score >= 80:
        return "EXCELLENT"
    elif score >= 50:
        return "MODERATE"
    elif score >= 25:
        return "POOR"
    else:
        return "CRITICAL"


event_log = []

def log_anomalies(cycle, anomalies):
    for metric, severity, message in anomalies:
        if severity == "SAFE":
            continue
        event_log.append({
            "cycle": cycle,
            "time": datetime.now().strftime("%H:%M:%S"),
            "metric": metric,
            "severity": severity,
            "message": message
        })


#MAIN WINDOW 

root = tk.Tk()
root.title("CubeSat Telemetry Sentinel")
root.geometry("900x750")
root.resizable(False, False)
root.configure(bg="#0d1117")

cycle_count = 0
current_score = 100
current_status = "STABLE"
running = False

#BACKGROUND IMAGES

home_bg_raw = Image.open("home_bg.png").resize((900, 750))
home_bg_img = ImageTk.PhotoImage(home_bg_raw)

screens_bg_raw = Image.open("screens_bg.png").resize((400, 730))
screens_bg_img = ImageTk.PhotoImage(screens_bg_raw)

report_bg_raw = Image.open("screens_bg.png").resize((500, 500))
report_bg_img = ImageTk.PhotoImage(report_bg_raw)

#START SCREEN

start_frame = tk.Frame(root, bg="#0d1117")
start_frame.pack(fill="both", expand=True)

start_bg_label = tk.Label(start_frame, image=home_bg_img)
start_bg_label.place(x=0, y=0, relwidth=1, relheight=1)

tk.Label(start_frame, text="CubeSat Telemetry Dashboard", fg=TEXT_WHITE, bg="#000000",
         font=("Lucida Console", 22, "bold")).pack(pady=(120, 10))

tk.Label(start_frame, text="Automated nanosatellite system monitoring", fg=TEXT_WHITE, bg="#000000",
         font=("Lucida Console", 12)).pack(pady=(0, 30))

def start_mission():
    start_frame.pack_forget()
    main_frame.pack(fill="both", expand=True)
    global running
    running = True
    pause_button.config(text="Pause")
    tick()

tk.Button(start_frame, text="Start Mission", font=("Lucida Console", 14, "bold"), width=20,
          bg=BUTTON_BLUE, fg="black", command=start_mission).pack()

instructions_text = (
    "Here are some things to know before running the simulation:\n"
    "-> Battery level ranges: 0 to 100%\n"
    "-> Temperature ranges: -20°C to 70°C\n"
    "-> Signal strength ranges: 0 to 100%\n"
    "-> Solar wind speed ranges: 250 to 900 km/s\n"
    "-> Debris distance ranges: 0 to 100 km\n"
    "-> Radiation ranges: 0 to 50 mrad/h\n\n"
    "When setting a value, use these exact names:\n"
    "battery, temperature, signal, solarwind, debris, radiation"
)

tk.Label(start_frame, text=instructions_text, fg=TEXT_WHITE, bg="#000000",
         font=("Consolas", 10), justify="left").pack(pady=30)

#DASHBOARD SCREEN

main_frame = tk.Frame(root, bg="#0d1117")

dashboard_frame = tk.Frame(main_frame, bg="#0d1117", width=400, height=730)
dashboard_frame.pack(side="left", fill="y", padx=10, pady=10)
dashboard_frame.pack_propagate(False)

dashboard_bg_label = tk.Label(dashboard_frame, image=screens_bg_img)
dashboard_bg_label.place(x=0, y=0, relwidth=1, relheight=1)

orbit_frame = tk.Frame(main_frame, bg="#000000", width=480, height=730)
orbit_frame.pack(side="right", fill="both", expand=True, padx=10, pady=10)
orbit_frame.pack_propagate(False)

orbit_gif_label = tk.Label(orbit_frame, bg="#000000")
orbit_gif_label.pack(fill="both", expand=True)

#GIF

def load_gif_frames(path):
    try:
        with Image.open(path) as gif:
            frames = []
            frame_count = getattr(gif, "n_frames", 1)
            for index in range(frame_count):
                frame = gif.copy().convert("RGBA").resize((480, 730))
                frames.append(ImageTk.PhotoImage(frame))
                if index < frame_count - 1:
                    gif.seek(index + 1)
            return frames
    except Exception as exc:
        print(f"Could not load animation {path}: {exc}")
        return []

orbit_gif_frames = load_gif_frames("orbit_animation.webp")
orbit_gif_index = 0

def animate_orbit_gif():
    global orbit_gif_index
    if not orbit_gif_frames:
        return
    orbit_gif_label.config(image=orbit_gif_frames[orbit_gif_index])
    orbit_gif_index = (orbit_gif_index + 1) % len(orbit_gif_frames)
    root.after(80, animate_orbit_gif)

animate_orbit_gif()

readout_label = tk.Label(dashboard_frame, text="", fg=TEXT_WHITE, bg="#0d1117",
                          font=("Consolas", 11), justify="left")
readout_label.pack(pady=10)

score_label = tk.Label(dashboard_frame, text="", fg="lime", bg="#0d1117",
                        font=("Consolas", 13, "bold"))
score_label.pack(pady=5)

safe_ranges_text = (
    "Safe Ranges:\n"
    "Battery: above 50%\n"
    "Temperature: 5°C to 28°C\n"
    "Signal: above 60%\n"
    "Solar Wind: below 500 km/s\n"
    "Debris Distance: above 15 km\n"
    "Radiation: below 10 mrad/h"
)

safe_ranges_label = tk.Label(dashboard_frame, text=safe_ranges_text, fg=TEXT_WHITE, bg="#0d1117",
                              font=("Consolas", 9), justify="left")
safe_ranges_label.pack(pady=5)

#PAUSE & STOP

control_frame = tk.Frame(dashboard_frame, bg="#0d1117")
control_frame.pack(pady=10)

def toggle_pause():
    global running
    running = not running
    pause_button.config(text="Resume" if not running else "Pause")
    if running:
        tick()

pause_button = tk.Button(control_frame, text="Pause", width=15,
                          bg=BUTTON_BLUE, fg="black", command=toggle_pause)
pause_button.pack(side="left", padx=5)

def stop_mission():
    global running
    running = False
    show_report_window()

tk.Button(control_frame, text="Stop Mission", width=15,
          bg=BUTTON_BLUE, fg="black", command=stop_mission).pack(side="left", padx=5)

#SIMULATION LOOP

def tick():
    global cycle_count, current_score, current_status

    if not running:
        return

    cycle_count += 1

    update_telemetry()
    anomalies = check_anomalies()
    current_score = calculate_health_score(anomalies)
    current_status = health_status_label(current_score)
    log_anomalies(cycle_count, anomalies)

    readout_label.config(text=(
        f"Cycle: {cycle_count}\n"
        f"Battery: {battery:.1f}%\n"
        f"Temperature: {temperature:.1f}°C\n"
        f"Signal: {signal:.1f}%\n"
        f"Solar Wind: {solar_wind:.1f} km/s\n"
        f"Debris Distance: {debris_distance:.1f} km\n"
        f"Radiation: {radiation:.1f} mrad/h"
    ))
    score_label.config(text=f"Health Score: {current_score}/100 ({current_status})")

    root.after(1500, tick)


#COMMAND BUTTONS

button_frame = tk.Frame(dashboard_frame, bg="#0d1117")
button_frame.pack(pady=10)

action_status_label = tk.Label(dashboard_frame, text="", fg=TEXT_WHITE, bg="#0d1117",
                                font=("Lucida Console", 10, "italic"))
action_status_label.pack(pady=5)

def make_trigger_button(label, choice, confirm_message):
    btn = tk.Button(button_frame, text=label, width=22, bg=BUTTON_BLUE, fg="black")

    def on_click():
        force_anomaly(choice)
        btn.config(bg="green")
        action_status_label.config(text=confirm_message)
        root.after(600, lambda: btn.config(bg=BUTTON_BLUE))
        root.after(2000, lambda: action_status_label.config(text=""))

    btn.config(command=on_click)
    btn.pack(pady=2)

make_trigger_button("Battery Drop", "battery", "Battery dropped for next cycle")
make_trigger_button("Temperature Spike +", "temperature+", "Temperature spiking up for next cycle")
make_trigger_button("Temperature Drop -", "temperature-", "Temperature dropping for next cycle")
make_trigger_button("Signal Loss", "signal", "Signal weakened for next cycle")
make_trigger_button("Solar Wind Surge", "solarwind", "Solar wind surging for next cycle")
make_trigger_button("Debris Approaching", "debris", "Debris approaching for next cycle")
make_trigger_button("Radiation Spike", "radiation", "Radiation spiking for next cycle")

set_frame = tk.Frame(dashboard_frame, bg="#0d1117")
set_frame.pack(pady=5)

tk.Label(set_frame, text="Set a value:", fg=TEXT_WHITE, bg="#0d1117").pack()

metric_ranges = {
    "battery": "Range: 0 to 100",
    "temperature": "Range: -20 to 70",
    "signal": "Range: 0 to 100",
    "solarwind": "Range: 250 to 900",
    "debris": "Range: 0 to 100",
    "radiation": "Range: 0 to 50"
}

metric_var = tk.StringVar(value="battery")

value_entry = tk.Entry(set_frame, width=15, fg="gray")
value_entry.pack(pady=2)

def update_placeholder(*args):
    value_entry.delete(0, tk.END)
    value_entry.insert(0, metric_ranges.get(metric_var.get(), ""))
    value_entry.config(fg="gray")

def on_value_focus_in(event):
    if value_entry.get() == metric_ranges.get(metric_var.get(), ""):
        value_entry.delete(0, tk.END)
        value_entry.config(fg="black")

def on_value_key(event):
    value_entry.config(fg="black")

def on_value_key_release(event):
    if value_entry.get().strip() == "":
        update_placeholder()

metric_dropdown = tk.OptionMenu(set_frame, metric_var, *metric_ranges.keys(), command=lambda _: update_placeholder())
metric_dropdown.config(width=13, bg=BUTTON_BLUE, fg="black")
metric_dropdown.pack(pady=2)

value_entry.bind("<FocusIn>", on_value_focus_in)
value_entry.bind("<Key>", on_value_key)
value_entry.bind("<KeyRelease>", on_value_key_release)
update_placeholder()

def handle_set_button():
    metric = metric_var.get().strip().lower()
    value = value_entry.get().strip()
    if value == "" or value == metric_ranges.get(metric, ""):
        return
    set_value(metric, value)
    set_value_button.config(bg="green")
    action_status_label.config(text="Setting for next cycle")
    root.after(600, lambda: set_value_button.config(bg=BUTTON_BLUE))
    root.after(2000, lambda: action_status_label.config(text=""))

set_value_button = tk.Button(set_frame, text="Set Value", font=("Lucida Console", 11, "bold"), width=15, height=2,
          bg=BUTTON_BLUE, fg="black", command=handle_set_button)
set_value_button.pack(pady=8)


#EVENT LOG & MISSION REPORT

def reset_mission():
    global battery, temperature, signal, solar_wind, debris_distance, radiation
    global cycle_count, current_score, current_status, running

    battery = 100.0
    temperature = 20.0
    signal = 95.0
    solar_wind = 400.0
    debris_distance = 50.0
    radiation = 5.0

    cycle_count = 0
    current_score = 100
    current_status = "STABLE"
    running = False

    event_log.clear()

    main_frame.pack_forget()
    start_frame.pack(fill="both", expand=True)


def show_score_reference():
    ref_win = tk.Toplevel(root)
    ref_win.title("Health Score Reference")
    ref_win.geometry("350x250")
    ref_win.configure(bg="#0d1117")

    ref_text = (
        "MISSION HEALTH SCORE REFERENCE\n\n"
        "EXCELLENT   80 - 100\n"
        "MODERATE    50 - 79\n"
        "POOR        25 - 49\n"
        "CRITICAL    0 - 24"
    )

    tk.Label(ref_win, text=ref_text, fg=TEXT_WHITE, bg="#0d1117",
             font=("Consolas", 12), justify="left").pack(pady=20, padx=20)

    tk.Button(ref_win, text="Close", bg=BUTTON_BLUE, fg="black",
              command=ref_win.destroy).pack(pady=10)


def show_report_window():
    global running
    running = False

    report_win = tk.Toplevel(root)
    report_win.title("Mission Report")
    report_win.geometry("500x500")

    report_bg_label = tk.Label(report_win, image=report_bg_img)
    report_bg_label.place(x=0, y=0, relwidth=1, relheight=1)

    text_area = tk.Text(report_win, bg="#0d1117", fg=TEXT_WHITE, wrap="word",
                         font=("Consolas", 10))
    text_area.pack(fill="both", expand=True, padx=10, pady=10)

    lines = []
    lines.append("=== MISSION SUMMARY ===\n")
    lines.append(f"Final Health Score: {current_score}/100 ({current_status})\n")
    lines.append(f"Total anomalies logged: {len(event_log)}\n")

    if not event_log:
        lines.append("\nNo anomalies were detected during this mission.\n")
    else:
        critical_count = sum(1 for e in event_log if e["severity"] == "CRITICAL")
        warning_count = sum(1 for e in event_log if e["severity"] == "WARNING")
        lines.append(f"Critical events: {critical_count}\n")
        lines.append(f"Warning events: {warning_count}\n")

        first = event_log[0]
        last = event_log[-1]
        lines.append(f"\nFirst anomaly — Cycle {first['cycle']} ({first['time']}): {first['message']}\n")
        lines.append(f"Most recent — Cycle {last['cycle']} ({last['time']}): {last['message']}\n")

        lines.append("\n=== EVENT LOG ===\n")
        for entry in event_log:
            lines.append(f"[{entry['time']}] Cycle {entry['cycle']} - {entry['severity']} - {entry['message']}\n")

    text_area.insert("1.0", "".join(lines))
    text_area.config(state="disabled")

    def close_and_reset():
        report_win.destroy()
        reset_mission()

    tk.Button(report_win, text="View Score Reference", bg=BUTTON_BLUE, fg="black",
              command=show_score_reference).pack(pady=5)

    tk.Button(report_win, text="Close", bg=BUTTON_BLUE, fg="black",
              command=close_and_reset).pack(pady=5)

root.mainloop()
