def validate_temperature(temperature_C):
    if temperature_C > -273.15:
        return True
    return False

def validate_pressure(pressure):
    if pressure > 0:
        return True
    return False

def validate_time(time_1, time_2):
    if time_1 < 0 or time_2 < 0:
        return False
    elif time_2 <= time_1:
        return False
    
    return True

def validate_velocity (velocity):
    if velocity < 0:
        return False
    return True
    
    