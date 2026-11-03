from app.services.calculations import (
    hpa_to_pa,
    celsius_to_kelvin,
    calculate_density,
    speed_of_sound,
    mach_number,
    dynamic_pressure,
    rate_of_climb
)

def classify_flight_phase(altitude_m, velocity_m_s, roc_m_s):
    if altitude_m <= 10 and velocity_m_s <= 1:
        return "PARKED"
    elif altitude_m <= 10 and velocity_m_s > 1:
        return "GROUND"
    elif roc_m_s is None:
        return "N/A"
    elif roc_m_s > 1.5:
        return "CLIMB"
    elif roc_m_s < -1.5:
        return "DESCENT"
    else:
        return "CRUISE"
    
def maximum_altitude(list_of_altitudes):
    return max(list_of_altitudes)

def maximum_velocity(list_of_velocities):
    return max(list_of_velocities)

def maximum_mach(list_of_machs):
    return max(list_of_machs)

def flight_duration(list_of_times):
    return list_of_times[-1] - list_of_times[0]

def max_roc(list_of_rocs):
    return max(list_of_rocs)

def min_roc(list_of_rocs):
    return min(list_of_rocs)

def prepare_analysis_results(measurements):
    results = []
    for i, measurement in enumerate(measurements):
        temperature = celsius_to_kelvin(measurement.temperature_c)
        pressure = hpa_to_pa(measurement.pressure_hpa)
        density = calculate_density(pressure, temperature)
        sound_speed = speed_of_sound(temperature)
        mach = mach_number(measurement.velocity_m_s, sound_speed)
        q = dynamic_pressure(density, measurement.velocity_m_s)
        if i == 0:
            roc = None
        else:
            roc = rate_of_climb(
                measurements[i - 1].altitude_m,
                measurement.altitude_m,
                measurements[i - 1].time_s,
                measurement.time_s
            )
        phase = classify_flight_phase(measurement.altitude_m, measurement.velocity_m_s, roc)
        
        results.append({
            "time_s": measurement.time_s,
            "altitude_m": measurement.altitude_m,
            "velocity_m_s": measurement.velocity_m_s,
            "temperature_c": measurement.temperature_c,
            "pressure_hpa": measurement.pressure_hpa,
            "density": density,
            "speed_of_sound": sound_speed,
            "mach": mach,
            "dynamic_pressure": q,
            "roc": roc,
            "phase": phase
            })
        
    list_of_altitudes = [result["altitude_m"] for result in results]
    list_of_velocities = [result["velocity_m_s"] for result in results]
    list_of_machs = [result["mach"] for result in results]
    list_of_times = [result["time_s"] for result in results]
    list_of_rocs = [result["roc"] for result in results if result["roc"] is not None]
    
    if list_of_rocs:
        maximum_roc = max_roc(list_of_rocs)
        minimum_roc = min_roc(list_of_rocs)
    else:
        maximum_roc = None
        minimum_roc = None
    
    statistics = {
        "duration": flight_duration(list_of_times),
        "max_altitude": maximum_altitude(list_of_altitudes),
        "max_velocity": maximum_velocity(list_of_velocities),
        "max_mach": maximum_mach(list_of_machs),
        "max_roc": maximum_roc,
        "min_roc": minimum_roc
        }
    
    return results, statistics
    



        
            
        