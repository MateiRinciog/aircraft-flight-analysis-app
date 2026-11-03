import base64
from io import BytesIO
import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt

def create_chart(x_values, y_values, title, x_label, y_label):
    fig, ax = plt.subplots(figsize=(8, 4))

    ax.plot(x_values, y_values, marker="o", linewidth=2)

    ax.set_title(title)
    ax.set_xlabel(x_label)
    ax.set_ylabel(y_label)

    ax.grid(True, alpha=0.3)

    fig.tight_layout()

    buffer = BytesIO()
    fig.savefig(buffer, format="png", dpi=120, bbox_inches="tight")
    buffer.seek(0)

    image = base64.b64encode(buffer.getvalue()).decode("utf-8")

    buffer.close()
    plt.close(fig)

    return image

def generate_analysis_charts(results):
    times = [result["time_s"] for result in results]
    altitudes = [result["altitude_m"] for result in results]
    velocities = [result["velocity_m_s"] for result in results]
    machs = [result["mach"] for result in results]
    dynamic_pressures = [result["dynamic_pressure"] for result in results]

    charts = {
        "altitude": create_chart(times, altitudes, "Altitude vs Time", "Time [s]", "Altitude [m]"),
        "velocity": create_chart(times, velocities, "Velocity vs Time", "Time [s]", "Velocity [m/s]"),
        "mach": create_chart(times, machs, "Mach Number vs Time", "Time [s]", "Mach Number"),
        "dynamic_pressure": create_chart(
            times,
            dynamic_pressures,
            "Dynamic Pressure vs Time",
            "Time [s]",
            "Dynamic Pressure [Pa]"
        )
    }

    roc_times = [result["time_s"] for result in results if result["roc"] is not None]
    rocs = [result["roc"] for result in results if result["roc"] is not None]

    if rocs:
        charts["roc"] = create_chart(roc_times, rocs, "Rate of Climb vs Time", "Time [s]", "ROC [m/s]")
    else:
        charts["roc"] = None

    return charts